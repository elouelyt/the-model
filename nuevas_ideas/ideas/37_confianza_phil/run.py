"""Idea 37 - Exceso de confianza y recorte al mercado, copiado de bennyjo/phil (solo papel; no cambia filtros ni pick).

Phil (agente de Polymarket) pierde casi todo por las veces que su probabilidad se aleja mucho del precio, y lo detecta con
dos números que aquí se aplican a nuestras predicciones ya liquidadas (solo lectura):
  - z de confianza: aciertos reales frente a los esperados según la prob. del modelo (sum p, var = sum p(1-p)).
    z muy negativo = el modelo se cree mejor de lo que es.
  - Brier del modelo frente al del mercado, por tamaño de la desviación |modelo - mercado|, y el contrafactual de
    recortar la prob. del modelo a mercado ± 5 pp (y ± 2 pp).
  - ROI a 1 u plana por tamaño del edge: ¿los picks con edge enorme rinden peor que los moderados?

Mercado: tenis = media de casas (raw_implied); NBA/NFL = 1/cuota de Stake (con margen, así que el mercado sale algo
pesimista y la comparación favorece un poco al modelo).

  python run.py
"""

import importlib.util
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BANDS = (0.03, 0.05, 0.10)


def tennis() -> list[dict]:
    spec = importlib.util.spec_from_file_location("idea32", HERE.parent / "32_edge_cuota_stake" / "run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [{"date": r["date"], "p": r["model_prob"], "m": r["raw_implied"], "won": r["won"], "odds": r["stake"]}
            for r in mod.load()]


def props(path: Path) -> list[dict]:
    if not path.exists():
        return []
    legs = json.loads(path.read_text(encoding="utf-8"))["legs"]
    return [{"date": x["date"], "p": x["win"], "m": 1 / x["odds"], "won": bool(x["ok"]), "odds": x["odds"]}
            for x in legs if x.get("ok") is not None and x.get("odds", 0) > 1 and x.get("win") is not None]


def z_score(rows: list[dict], key: str) -> tuple[float, int, float]:
    exp = sum(r[key] for r in rows)
    var = sum(r[key] * (1 - r[key]) for r in rows)
    act = sum(r["won"] for r in rows)
    return exp, act, (act - exp) / math.sqrt(var) if var else 0.0


def brier(rows: list[dict], f) -> float:
    return sum((f(r) - r["won"]) ** 2 for r in rows) / len(rows)


def clip(r: dict, w: float) -> float:
    return min(max(r["p"], r["m"] - w), r["m"] + w)


def diff_ci(rows: list[dict], f, g, n: int = 1000) -> tuple[float, float, float]:
    """Brier(f) - Brier(g) with a bootstrap 95 % interval (negative = f better)."""
    d = [(f(r) - r["won"]) ** 2 - (g(r) - r["won"]) ** 2 for r in rows]
    rng = random.Random(42)
    sims = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(n))
    return sum(d) / len(d), sims[int(0.025 * n)], sims[int(0.975 * n)]


def roi(rows: list[dict]) -> float | None:
    return sum((r["odds"] - 1) if r["won"] else -1 for r in rows) / len(rows) if rows else None


def roi_ci(rows: list[dict], n: int = 1000) -> tuple[float, float] | None:
    if len(rows) < 10:
        return None
    rng = random.Random(42)
    sims = sorted(roi(rng.choices(rows, k=len(rows))) for _ in range(n))
    return sims[int(0.025 * n)], sims[int(0.975 * n)]


def band(x: float) -> tuple[int, str]:
    lo = 0.0
    for i, b in enumerate(BANDS):
        if x < b:
            return i, f"{lo * 100:.0f}-{b * 100:.0f} pp"
        lo = b
    return len(BANDS), f">={BANDS[-1] * 100:.0f} pp"


def pct(x: float | None) -> str:
    return "—" if x is None else f"{x * 100:+.1f} %".replace(".", ",")


def section(name: str, rows: list[dict], bet_rule) -> list[str]:
    if not rows:
        return [f"## {name}\n", "Sin datos.\n"]
    ds = sorted({r["date"] for r in rows})
    out = [f"## {name}\n", f"{len(rows)} predicciones liquidadas, {ds[0]} a {ds[-1]}.\n"]
    em, act, zm = z_score(rows, "p")
    ek, _, zk = z_score(rows, "m")
    out += ["| Probabilidad | Aciertos esperados | Reales | z |", "|---|---|---|---|",
            f"| Modelo | {em:.1f} | {act} | {zm:+.2f} |", f"| Mercado | {ek:.1f} | {act} | {zk:+.2f} |", ""]
    bm, bk = brier(rows, lambda r: r["p"]), brier(rows, lambda r: r["m"])
    out += ["| Brier (más bajo = mejor) | Valor | Diferencia con el modelo (IC 95 %) |", "|---|---|---|",
            f"| Modelo | {bm:.4f} | — |", f"| Mercado | {bk:.4f} | {bk - bm:+.4f} |"]
    for w in (0.05, 0.02):
        d, lo, hi = diff_ci(rows, lambda r, w=w: clip(r, w), lambda r: r["p"])
        out.append(f"| Modelo recortado a mercado ± {w * 100:.0f} pp | {bm + d:.4f} | {d:+.4f} [{lo:+.4f}, {hi:+.4f}] |")
    out += ["", "Por tamaño de la desviación |modelo − mercado|:", "",
            "| Desviación | n | Parte del déficit de Brier | Brier modelo − mercado | Apostables | Aciertos | ROI | IC 95 % ROI |",
            "|---|---|---|---|---|---|---|---|"]
    total = sum((r["p"] - r["won"]) ** 2 - (r["m"] - r["won"]) ** 2 for r in rows)
    groups: dict[tuple[int, str], list[dict]] = {}
    for r in rows:
        groups.setdefault(band(abs(r["p"] - r["m"])), []).append(r)
    for k in sorted(groups):
        g = groups[k]
        s = sum((r["p"] - r["won"]) ** 2 - (r["m"] - r["won"]) ** 2 for r in g)
        bets = [r for r in g if bet_rule(r)]
        ci = roi_ci(bets)
        hits = sum(r["won"] for r in bets)
        share = f"{s / total * 100:.0f} %" if total > 0 else "— (el modelo gana al mercado)"
        out.append(f"| {k[1]} | {len(g)} | {share} | {s / len(g):+.4f} | "
                   f"{len(bets)} | {f'{hits / len(bets):.0%}' if bets else '—'} | {pct(roi(bets))} | "
                   f"{'—' if not ci else pct(ci[0]) + ' a ' + pct(ci[1])} |")
    mid = ds[len(ds) // 2]
    halves = []
    for h, part in (("1.ª mitad", [r for r in rows if r["date"] < mid]), ("2.ª mitad", [r for r in rows if r["date"] >= mid])):
        if len(part) >= 10:
            d, lo, hi = diff_ci(part, lambda r: clip(r, 0.05), lambda r: r["p"])
            halves.append(f"{h} (n={len(part)}): recorte ± 5 pp {d:+.4f} [{lo:+.4f}, {hi:+.4f}]")
    out += ["", "Estabilidad: " + " · ".join(halves) + "\n"]
    return out


def main() -> None:
    sets = [("Tenis (pick individual, mercado = media de casas)", tennis(), lambda r: True),
            ("NBA props (mercado = 1/cuota de Stake)", props(ROOT / "data" / "nba_analysis.json"), lambda r: r["p"] * r["odds"] > 1),
            ("NFL props (mercado = 1/cuota de Stake)", props(ROOT / "nfl" / "data" / "nfl_analysis.json"), lambda r: r["p"] * r["odds"] > 1)]
    lines = ["# Idea 37 — Exceso de confianza y recorte al mercado (de bennyjo/phil)\n",
             "Solo papel, se regenera en cada tanda. z negativo = el modelo espera más aciertos de los que llegan. "
             "En tenis todos los picks cuentan como apostables; en NBA/NFL, las piernas con EV > 0 a la cuota de Stake.\n",
             "Criterio de adopción fijado antes de mirar: el recorte ± 5 pp se propone para producción solo si mejora el Brier "
             "con el IC 95 % entero por debajo de 0 **y** en las dos mitades; la regla «no apostar con desviación ≥ 10 pp» "
             "solo si ese tramo tiene ≥ 30 apuestas y el IC 95 % de su ROI queda entero por debajo del ROI del resto.\n"]
    for name, rows, rule in sets:
        lines += section(name, rows, rule)
        if rows:
            _, _, z = z_score(rows, "p")
            print(f"[37] {name.split(' (')[0]}: n={len(rows)} z modelo {z:+.2f}")
    (HERE / "RESULTADO.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()

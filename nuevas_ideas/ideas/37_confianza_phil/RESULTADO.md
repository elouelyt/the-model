# Idea 37 — Exceso de confianza y recorte al mercado (de bennyjo/phil)

Solo papel, se regenera en cada tanda. z negativo = el modelo espera más aciertos de los que llegan. En tenis todos los picks cuentan como apostables; en NBA/NFL, las piernas con EV > 0 a la cuota de Stake.

Criterio de adopción fijado antes de mirar: el recorte ± 5 pp se propone para producción solo si mejora el Brier con el IC 95 % entero por debajo de 0 **y** en las dos mitades; la regla «no apostar con desviación ≥ 10 pp» solo si ese tramo tiene ≥ 30 apuestas y el IC 95 % de su ROI queda entero por debajo del ROI del resto.

## Tenis (pick individual, mercado = media de casas)

42 predicciones liquidadas, 2026-08-26 a 2026-11-04.

| Probabilidad | Aciertos esperados | Reales | z |
|---|---|---|---|
| Modelo | 28.7 | 27 | -0.57 |
| Mercado | 22.8 | 27 | +1.32 |

| Brier (más bajo = mejor) | Valor | Diferencia con el modelo (IC 95 %) |
|---|---|---|
| Modelo | 0.2364 | — |
| Mercado | 0.2341 | -0.0023 |
| Modelo recortado a mercado ± 5 pp | 0.2265 | -0.0099 [-0.0468, +0.0215] |
| Modelo recortado a mercado ± 2 pp | 0.2305 | -0.0059 [-0.0492, +0.0335] |

Por tamaño de la desviación |modelo − mercado|:

| Desviación | n | Parte del déficit de Brier | Brier modelo − mercado | Apostables | Aciertos | ROI | IC 95 % ROI |
|---|---|---|---|---|---|---|---|
| 3-5 pp | 5 | 46 % | +0.0090 | 5 | 60% | -12,0 % | — |
| 5-10 pp | 8 | -172 % | -0.0210 | 8 | 75% | +32,1 % | — |
| >=10 pp | 29 | 226 % | +0.0076 | 29 | 62% | +16,6 % | -16,4 % a +48,5 % |

Estabilidad: 1.ª mitad (n=21): recorte ± 5 pp -0.0273 [-0.0889, +0.0326] · 2.ª mitad (n=21): recorte ± 5 pp +0.0075 [-0.0280, +0.0378]

## NBA props (mercado = 1/cuota de Stake)

8339 predicciones liquidadas, 2026-10-23 a 2026-12-15.

| Probabilidad | Aciertos esperados | Reales | z |
|---|---|---|---|
| Modelo | 4522.2 | 4289 | -5.15 |
| Mercado | 4625.6 | 4289 | -7.53 |

| Brier (más bajo = mejor) | Valor | Diferencia con el modelo (IC 95 %) |
|---|---|---|
| Modelo | 0.2448 | — |
| Mercado | 0.2444 | -0.0004 |
| Modelo recortado a mercado ± 5 pp | 0.2444 | -0.0005 [-0.0009, -0.0000] |
| Modelo recortado a mercado ± 2 pp | 0.2445 | -0.0004 [-0.0011, +0.0004] |

Por tamaño de la desviación |modelo − mercado|:

| Desviación | n | Parte del déficit de Brier | Brier modelo − mercado | Apostables | Aciertos | ROI | IC 95 % ROI |
|---|---|---|---|---|---|---|---|
| 0-3 pp | 4973 | 140 % | +0.0010 | 4323 | 45% | -9,3 % | -12,3 % a -6,2 % |
| 3-5 pp | 1215 | -19 % | -0.0006 | 558 | 49% | +1,7 % | -7,0 % a +10,1 % |
| 5-10 pp | 1727 | -76 % | -0.0016 | 203 | 41% | -10,1 % | -24,9 % a +5,5 % |
| >=10 pp | 424 | 55 % | +0.0048 | 36 | 31% | -25,1 % | -64,0 % a +17,2 % |

Estabilidad: 1.ª mitad (n=4522): recorte ± 5 pp -0.0002 [-0.0008, +0.0003] · 2.ª mitad (n=3817): recorte ± 5 pp -0.0007 [-0.0014, -0.0000]

## NFL props (mercado = 1/cuota de Stake)

6840 predicciones liquidadas, 2026-10-25 a 2026-12-14.

| Probabilidad | Aciertos esperados | Reales | z |
|---|---|---|---|
| Modelo | 3633.7 | 3548 | -2.09 |
| Mercado | 3656.5 | 3548 | -2.68 |

| Brier (más bajo = mejor) | Valor | Diferencia con el modelo (IC 95 %) |
|---|---|---|
| Modelo | 0.2435 | — |
| Mercado | 0.2433 | -0.0002 |
| Modelo recortado a mercado ± 5 pp | 0.2431 | -0.0004 [-0.0008, +0.0001] |
| Modelo recortado a mercado ± 2 pp | 0.2431 | -0.0005 [-0.0012, +0.0003] |

Por tamaño de la desviación |modelo − mercado|:

| Desviación | n | Parte del déficit de Brier | Brier modelo − mercado | Apostables | Aciertos | ROI | IC 95 % ROI |
|---|---|---|---|---|---|---|---|
| 0-3 pp | 3824 | 99 % | +0.0004 | 3290 | 47% | -4,0 % | -7,6 % a -0,8 % |
| 3-5 pp | 1282 | -124 % | -0.0014 | 768 | 48% | +2,9 % | -5,1 % a +10,2 % |
| 5-10 pp | 1381 | 236 % | +0.0025 | 479 | 47% | +7,3 % | -3,3 % a +18,1 % |
| >=10 pp | 353 | -111 % | -0.0047 | 48 | 44% | +9,7 % | -23,7 % a +46,0 % |

Estabilidad: 1.ª mitad (n=2836): recorte ± 5 pp -0.0004 [-0.0011, +0.0003] · 2.ª mitad (n=4004): recorte ± 5 pp -0.0004 [-0.0010, +0.0002]

## Prueba fuera de muestra: ventaja >= 3 pp (solo desde 2026-12-17)

La hipótesis salió de mirar los datos hasta el 16/12, así que solo cuentan los días posteriores. Apuestas = piernas con EV > 0 a la cuota de Stake; ventaja = prob. justa − 1/cuota de Stake. Criterio fijado el 16/12: con >= 200 apuestas en cada grupo, (1) el IC 95 % del ROI de < 3 pp entero por debajo de 0, (2) ROI de >= 3 pp >= 0 y (3) el IC 95 % de la diferencia de ROI entero por encima de 0. Tenis no entra: sus picks ya exigen >= 3 pp.

### NBA props

0 apuestas en 0 días.

| Ventaja | Apuestas | Aciertos | ROI | IC 95 % ROI |
|---|---|---|---|---|
| < 3 pp | 0 | — | — | — |
| >= 3 pp | 0 | — | — | — |

Veredicto: **Esperando datos** (hacen falta 200 apuestas en cada grupo).

### NFL props

0 apuestas en 0 días.

| Ventaja | Apuestas | Aciertos | ROI | IC 95 % ROI |
|---|---|---|---|---|
| < 3 pp | 0 | — | — | — |
| >= 3 pp | 0 | — | — | — |

Veredicto: **Esperando datos** (hacen falta 200 apuestas en cada grupo).

# Big-Move-Modell · 2026-12-20 09:05 UTC

618 Aktien, 374,052 Aktien-Tage (jeder 2. Tag), Horizont 30 Handelstage, Stop 2 × ATR (5–10 %). Training bis 30.09.2025, Test ab 05.11.2025 (77,967 Aktien-Tage).

## Basisquoten (alle Aktien-Tage)

| Ziel vor Stop | Long | Short |
|---|---|---|
| 10 % | 30.2 % | 24.1 % |
| 15 % | 16.0 % | 11.7 % |
| 20 % | 8.6 % | 5.6 % |

## Modell außerhalb der Trainingszeit

Top 10 = die 10 Aktien mit der höchsten vorhergesagten Wahrscheinlichkeit je Tag.

| Richtung · Ziel | AUC | Top 10 je Tag | Top 3 je Tag | Basis | Faktor |
|---|---|---|---|---|---|
| long · 10 % | 0.610 | 48.2 % | 47.9 % | 34.9 % | 1.4× |

### long · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0412, 0.156] |          0.129 |         0.215 | 7797 |
| (0.156, 0.191]  |          0.174 |         0.259 | 7797 |
| (0.191, 0.221]  |          0.207 |         0.284 | 7796 |
| (0.221, 0.25]   |          0.235 |         0.303 | 7797 |
| (0.25, 0.28]    |          0.265 |         0.338 | 7797 |
| (0.28, 0.316]   |          0.298 |         0.344 | 7796 |
| (0.316, 0.357]  |          0.336 |         0.374 | 7797 |
| (0.357, 0.406]  |          0.381 |         0.403 | 7796 |
| (0.406, 0.474]  |          0.438 |         0.452 | 7797 |
| (0.474, 0.905]  |          0.548 |         0.521 | 7797 |

### long · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     5.02 |   2.74 |
| ret5           |    -0.08 |   0.27 |
| ret20          |    -0.87 |   0.75 |
| ret60          |    -4.61 |   1.81 |
| ret126         |     8.22 |   5.38 |
| ret252         |    39.68 |  10.5  |
| rs20           |    -1.26 |  -0.24 |
| rs60           |    -6.86 |  -1.45 |
| rs126          |     1.23 |  -3.12 |
| d_hi252        |   -32.49 | -13.1  |
| d_lo252        |    85.96 |  30.55 |
| stack          |     0    |   0    |
| slope200       |     0.81 |   0.72 |
| slope50        |    -0.9  |   0.25 |
| d200_atr       |     0.4  |   1.27 |
| d50_atr        |    -0.4  |   0.25 |
| d20_atr        |    -0.1  |   0.11 |
| x5_13          |     0    |   0    |
| x20_50         |   -11    |   4    |
| x50_200        |    83    |  56    |
| rsi            |    48.71 |  51.13 |
| rsi2           |    48.16 |  53.24 |
| vol5_50        |     0.95 |   0.95 |
| vol1_50        |     0.9  |   0.9  |
| gap_up20       |     4.06 |   1.76 |
| gap_dn20       |     3.82 |   1.58 |
| range20_atr    |     4.84 |   4.58 |
| range60_atr    |     9.22 |   7.98 |
| close_pos      |     0.46 |   0.49 |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.66 |   0.67 |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.46 |   0.3  |

| short · 10 % | 0.638 | 45.9 % | 50.2 % | 25.4 % | 1.8× |

### short · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0248, 0.125] |          0.097 |         0.114 | 7797 |
| (0.125, 0.163]  |          0.145 |         0.157 | 7797 |
| (0.163, 0.197]  |          0.181 |         0.177 | 7796 |
| (0.197, 0.229]  |          0.213 |         0.216 | 7797 |
| (0.229, 0.261]  |          0.245 |         0.238 | 7797 |
| (0.261, 0.298]  |          0.279 |         0.251 | 7796 |
| (0.298, 0.341]  |          0.318 |         0.284 | 7797 |
| (0.341, 0.395]  |          0.367 |         0.311 | 7796 |
| (0.395, 0.464]  |          0.428 |         0.356 | 7797 |
| (0.464, 0.765]  |          0.523 |         0.437 | 7797 |

### short · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.77 |   2.74 |
| ret5           |    -0.69 |   0.27 |
| ret20          |    -1.43 |   0.75 |
| ret60          |     2.15 |   1.81 |
| ret126         |    11.6  |   5.38 |
| ret252         |    20.59 |  10.5  |
| rs20           |    -1.89 |  -0.24 |
| rs60           |    -0.55 |  -1.45 |
| rs126          |     3.4  |  -3.12 |
| d_hi252        |   -23.23 | -13.1  |
| d_lo252        |    52.4  |  30.55 |
| stack          |     0    |   0    |
| slope200       |     1.17 |   0.72 |
| slope50        |     0.14 |   0.25 |
| d200_atr       |     0.83 |   1.27 |
| d50_atr        |    -0.14 |   0.25 |
| d20_atr        |    -0.18 |   0.11 |
| x5_13          |    -1    |   0    |
| x20_50         |     5    |   4    |
| x50_200        |    86    |  56    |
| rsi            |    48.69 |  51.13 |
| rsi2           |    48.23 |  53.24 |
| vol5_50        |     0.94 |   0.95 |
| vol1_50        |     0.88 |   0.9  |
| gap_up20       |     3    |   1.76 |
| gap_dn20       |     2.99 |   1.58 |
| range20_atr    |     4.57 |   4.58 |
| range60_atr    |     7.7  |   7.98 |
| close_pos      |     0.5  |   0.49 |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.63 |   0.67 |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.77 |   0.3  |

## Weitere Ziele mit demselben Ranking (Test, Top 10 je Tag)

| | Top 10 | Basis |
|---|---|---|
| long +15 % | 34.0 % | 20.1 % |
| long +20 % | 25.0 % | 11.2 % |
| short −15 % | 30.9 % | 12.6 % |
| short −20 % | 19.0 % | 6.0 % |

## Richtung: Ranking-Varianten (Test)

| Ranking | Top k | Ziel ±10 % zuerst | Gegenrichtung zuerst | Ø Ergebnis je Trade |
|---|---|---|---|---|
| Long nach p(+10) − p(−10) | 3 | 43.2 % | 28.8 % | +1.28 % |
| Long nach p(+10) − p(−10) | 10 | 41.4 % | 27.6 % | +1.31 % |
| Short nach p(−10) − p(+10) | 3 | 34.9 % | 34.7 % | -0.00 % |
| Short nach p(−10) − p(+10) | 10 | 33.0 % | 34.1 % | -0.08 % |
| long nach geschätztem Ergebnis | 3 | 42.6 % | 31.9 % | +1.14 % |
| long nach geschätztem Ergebnis | 10 | 40.2 % | 30.1 % | +1.10 % |
| short nach geschätztem Ergebnis | 3 | 39.1 % | 34.4 % | +0.42 % |
| short nach geschätztem Ergebnis | 10 | 35.3 % | 34.4 % | +0.15 % |

## Ergebnis pro Trade (Test): Ausstieg bei ±10 %-Ziel, Stop oder nach 30 Tagen

| | Ø Ergebnis Top 3 | Ø Ergebnis Top 10 | Ø alle | Ø Stop | Gegenrichtung −10 % zuerst (Top 10) |
|---|---|---|---|---|---|
| long | +0.45 % | +0.69 % | +0.83 % | 8.9 % | 39.5 % |
| short | +0.79 % | +0.41 % | -0.71 % | 8.8 % | 42.5 % |

Hinweis: heutiges Index-Universum (Survivorship Bias), keine Kosten. Ziel und Stop am selben Tag zählen als Stop.

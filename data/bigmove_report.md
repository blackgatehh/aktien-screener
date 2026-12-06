# Big-Move-Modell · 2026-12-06 09:21 UTC

616 Aktien, 373,100 Aktien-Tage (jeder 2. Tag), Horizont 30 Handelstage, Stop 2 × ATR (5–10 %). Training bis 16.09.2025, Test ab 22.10.2025 (77,709 Aktien-Tage).

## Basisquoten (alle Aktien-Tage)

| Ziel vor Stop | Long | Short |
|---|---|---|
| 10 % | 30.1 % | 24.1 % |
| 15 % | 15.9 % | 11.7 % |
| 20 % | 8.5 % | 5.6 % |

## Modell außerhalb der Trainingszeit

Top 10 = die 10 Aktien mit der höchsten vorhergesagten Wahrscheinlichkeit je Tag.

| Richtung · Ziel | AUC | Top 10 je Tag | Top 3 je Tag | Basis | Faktor |
|---|---|---|---|---|---|
| long · 10 % | 0.613 | 48.0 % | 45.6 % | 34.7 % | 1.4× |

### long · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0426, 0.158] |          0.13  |         0.208 | 7771 |
| (0.158, 0.194]  |          0.176 |         0.26  | 7771 |
| (0.194, 0.224]  |          0.209 |         0.278 | 7771 |
| (0.224, 0.253]  |          0.239 |         0.295 | 7771 |
| (0.253, 0.283]  |          0.268 |         0.324 | 7771 |
| (0.283, 0.315]  |          0.299 |         0.355 | 7770 |
| (0.315, 0.355]  |          0.335 |         0.376 | 7771 |
| (0.355, 0.405]  |          0.379 |         0.404 | 7771 |
| (0.405, 0.474]  |          0.437 |         0.451 | 7771 |
| (0.474, 0.904]  |          0.546 |         0.522 | 7771 |

### long · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.99 |   2.72 |
| ret5           |    -0.34 |   0.19 |
| ret20          |    -0.58 |   0.54 |
| ret60          |    -4.03 |   1.92 |
| ret126         |     9    |   5.53 |
| ret252         |    38.96 |  10.17 |
| rs20           |    -1.3  |  -0.51 |
| rs60           |    -6.58 |  -1.64 |
| rs126          |     2.16 |  -3.48 |
| d_hi252        |   -30.17 | -13.03 |
| d_lo252        |    86.72 |  30.46 |
| stack          |     0    |   0    |
| slope200       |     1.15 |   0.74 |
| slope50        |    -0.69 |   0.23 |
| d200_atr       |     0.7  |   1.25 |
| d50_atr        |    -0.28 |   0.21 |
| d20_atr        |    -0.08 |   0.08 |
| x5_13          |     0    |   0    |
| x20_50         |    -9    |   5    |
| x50_200        |    93    |  57    |
| rsi            |    48.92 |  50.86 |
| rsi2           |    47.34 |  52.19 |
| vol5_50        |     0.96 |   0.95 |
| vol1_50        |     0.9  |   0.89 |
| gap_up20       |     4.05 |   1.74 |
| gap_dn20       |     3.82 |   1.57 |
| range20_atr    |     4.85 |   4.56 |
| range60_atr    |     9.21 |   7.97 |
| close_pos      |     0.46 |   0.48 |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.74 |   0.84 |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.39 |   0.21 |

| short · 10 % | 0.641 | 43.5 % | 48.0 % | 25.2 % | 1.7× |

### short · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0226, 0.124] |          0.096 |         0.106 | 7771 |
| (0.124, 0.162]  |          0.144 |         0.158 | 7771 |
| (0.162, 0.196]  |          0.179 |         0.176 | 7771 |
| (0.196, 0.227]  |          0.211 |         0.212 | 7771 |
| (0.227, 0.26]   |          0.244 |         0.229 | 7771 |
| (0.26, 0.295]   |          0.277 |         0.255 | 7770 |
| (0.295, 0.338]  |          0.316 |         0.279 | 7771 |
| (0.338, 0.392]  |          0.364 |         0.318 | 7771 |
| (0.392, 0.461]  |          0.425 |         0.344 | 7771 |
| (0.461, 0.786]  |          0.519 |         0.439 | 7771 |

### short · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.75 |   2.72 |
| ret5           |    -0.34 |   0.19 |
| ret20          |    -0.61 |   0.54 |
| ret60          |     3.3  |   1.92 |
| ret126         |    15.53 |   5.53 |
| ret252         |    23.3  |  10.17 |
| rs20           |    -1.34 |  -0.51 |
| rs60           |     0.32 |  -1.64 |
| rs126          |     7.3  |  -3.48 |
| d_hi252        |   -21.5  | -13.03 |
| d_lo252        |    60.2  |  30.46 |
| stack          |     0    |   0    |
| slope200       |     1.72 |   0.74 |
| slope50        |     0.45 |   0.23 |
| d200_atr       |     1.24 |   1.25 |
| d50_atr        |     0.01 |   0.21 |
| d20_atr        |    -0.13 |   0.08 |
| x5_13          |    -1    |   0    |
| x20_50         |    11    |   5    |
| x50_200        |   100    |  57    |
| rsi            |    49.11 |  50.86 |
| rsi2           |    50.32 |  52.19 |
| vol5_50        |     0.95 |   0.95 |
| vol1_50        |     0.88 |   0.89 |
| gap_up20       |     3.01 |   1.74 |
| gap_dn20       |     2.95 |   1.57 |
| range20_atr    |     4.47 |   4.56 |
| range60_atr    |     7.6  |   7.97 |
| close_pos      |     0.5  |   0.48 |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.74 |   0.84 |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.59 |   0.21 |

## Weitere Ziele mit demselben Ranking (Test, Top 10 je Tag)

| | Top 10 | Basis |
|---|---|---|
| long +15 % | 33.7 % | 20.0 % |
| long +20 % | 24.1 % | 11.2 % |
| short −15 % | 28.7 % | 12.3 % |
| short −20 % | 17.1 % | 5.8 % |

## Richtung: Ranking-Varianten (Test)

| Ranking | Top k | Ziel ±10 % zuerst | Gegenrichtung zuerst | Ø Ergebnis je Trade |
|---|---|---|---|---|
| Long nach p(+10) − p(−10) | 3 | 40.8 % | 32.6 % | +0.90 % |
| Long nach p(+10) − p(−10) | 10 | 40.2 % | 29.3 % | +1.12 % |
| Short nach p(−10) − p(+10) | 3 | 32.3 % | 33.5 % | +0.02 % |
| Short nach p(−10) − p(+10) | 10 | 32.0 % | 33.8 % | -0.09 % |
| long nach geschätztem Ergebnis | 3 | 41.2 % | 32.2 % | +1.08 % |
| long nach geschätztem Ergebnis | 10 | 38.6 % | 29.9 % | +0.93 % |
| short nach geschätztem Ergebnis | 3 | 35.3 % | 38.9 % | -0.24 % |
| short nach geschätztem Ergebnis | 10 | 33.5 % | 36.9 % | -0.26 % |

## Ergebnis pro Trade (Test): Ausstieg bei ±10 %-Ziel, Stop oder nach 30 Tagen

| | Ø Ergebnis Top 3 | Ø Ergebnis Top 10 | Ø alle | Ø Stop | Gegenrichtung −10 % zuerst (Top 10) |
|---|---|---|---|---|---|
| long | -0.13 % | +0.68 % | +0.83 % | 8.9 % | 40.1 % |
| short | +0.57 % | -0.05 % | -0.71 % | 8.8 % | 44.4 % |

Hinweis: heutiges Index-Universum (Survivorship Bias), keine Kosten. Ziel und Stop am selben Tag zählen als Stop.

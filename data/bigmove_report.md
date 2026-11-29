# Big-Move-Modell · 2026-11-29 09:21 UTC

618 Aktien, 374,278 Aktien-Tage (jeder 2. Tag), Horizont 30 Handelstage, Stop 2 × ATR (5–10 %). Training bis 09.09.2025, Test ab 15.10.2025 (77,954 Aktien-Tage).

## Basisquoten (alle Aktien-Tage)

| Ziel vor Stop | Long | Short |
|---|---|---|
| 10 % | 30.0 % | 24.1 % |
| 15 % | 15.8 % | 11.7 % |
| 20 % | 8.4 % | 5.4 % |

## Modell außerhalb der Trainingszeit

Top 10 = die 10 Aktien mit der höchsten vorhergesagten Wahrscheinlichkeit je Tag.

| Richtung · Ziel | AUC | Top 10 je Tag | Top 3 je Tag | Basis | Faktor |
|---|---|---|---|---|---|
| long · 10 % | 0.620 | 46.6 % | 47.4 % | 34.2 % | 1.4× |

### long · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0524, 0.156] |          0.129 |         0.192 | 7796 |
| (0.156, 0.192]  |          0.175 |         0.254 | 7795 |
| (0.192, 0.222]  |          0.207 |         0.27  | 7795 |
| (0.222, 0.252]  |          0.237 |         0.294 | 7796 |
| (0.252, 0.282]  |          0.267 |         0.318 | 7795 |
| (0.282, 0.316]  |          0.299 |         0.337 | 7795 |
| (0.316, 0.354]  |          0.334 |         0.373 | 7796 |
| (0.354, 0.404]  |          0.378 |         0.403 | 7795 |
| (0.404, 0.475]  |          0.437 |         0.45  | 7795 |
| (0.475, 0.882]  |          0.548 |         0.532 | 7796 |

### long · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.82 |   2.72 |
| ret5           |    -0.34 |   0.14 |
| ret20          |    -1.84 |   0.52 |
| ret60          |    -5.77 |   2.03 |
| ret126         |     5.66 |   5.67 |
| ret252         |    34.81 |  10.02 |
| rs20           |    -2.44 |  -0.55 |
| rs60           |    -8.5  |  -1.59 |
| rs126          |    -3.1  |  -3.45 |
| d_hi252        |   -31.86 | -12.98 |
| d_lo252        |    78.14 |  30.51 |
| stack          |    -2    |   0    |
| slope200       |     0.54 |   0.77 |
| slope50        |    -1.19 |   0.25 |
| d200_atr       |     0.15 |   1.29 |
| d50_atr        |    -0.6  |   0.21 |
| d20_atr        |    -0.2  |   0.07 |
| x5_13          |    -1    |   0    |
| x20_50         |   -17    |   6    |
| x50_200        |    81    |  58    |
| rsi            |    47.64 |  50.73 |
| rsi2           |    47.06 |  51.4  |
| vol5_50        |     0.94 |   0.95 |
| vol1_50        |     0.88 |   0.91 |
| gap_up20       |     3.66 |   1.73 |
| gap_dn20       |     3.55 |   1.56 |
| range20_atr    |     4.69 |   4.55 |
| range60_atr    |     9.06 |   7.95 |
| close_pos      |     0.51 |   0.5  |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.83 |   0.81 |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.87 |   0.18 |

| short · 10 % | 0.638 | 42.0 % | 45.0 % | 25.3 % | 1.7× |

### short · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0228, 0.121] |          0.093 |         0.108 | 7796 |
| (0.121, 0.159]  |          0.14  |         0.16  | 7795 |
| (0.159, 0.193]  |          0.176 |         0.184 | 7795 |
| (0.193, 0.226]  |          0.21  |         0.209 | 7796 |
| (0.226, 0.261]  |          0.243 |         0.23  | 7795 |
| (0.261, 0.298]  |          0.279 |         0.26  | 7795 |
| (0.298, 0.343]  |          0.32  |         0.285 | 7796 |
| (0.343, 0.398]  |          0.369 |         0.318 | 7795 |
| (0.398, 0.469]  |          0.431 |         0.36  | 7795 |
| (0.469, 0.763]  |          0.531 |         0.42  | 7796 |

### short · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.69 |   2.72 |
| ret5           |    -0.49 |   0.14 |
| ret20          |    -0.57 |   0.52 |
| ret60          |     3.17 |   2.03 |
| ret126         |    15.86 |   5.67 |
| ret252         |    27.77 |  10.02 |
| rs20           |    -1.42 |  -0.55 |
| rs60           |    -0.42 |  -1.59 |
| rs126          |     7.72 |  -3.45 |
| d_hi252        |   -20.72 | -12.98 |
| d_lo252        |    60.33 |  30.51 |
| stack          |     0    |   0    |
| slope200       |     1.86 |   0.77 |
| slope50        |     0.44 |   0.25 |
| d200_atr       |     1.31 |   1.29 |
| d50_atr        |     0.01 |   0.21 |
| d20_atr        |    -0.14 |   0.07 |
| x5_13          |     0    |   0    |
| x20_50         |    10    |   6    |
| x50_200        |   106.5  |  58    |
| rsi            |    49    |  50.73 |
| rsi2           |    46.07 |  51.4  |
| vol5_50        |     0.93 |   0.95 |
| vol1_50        |     0.88 |   0.91 |
| gap_up20       |     3.05 |   1.73 |
| gap_dn20       |     2.73 |   1.56 |
| range20_atr    |     4.51 |   4.55 |
| range60_atr    |     7.8  |   7.95 |
| close_pos      |     0.47 |   0.5  |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.73 |   0.81 |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.64 |   0.18 |

## Weitere Ziele mit demselben Ranking (Test, Top 10 je Tag)

| | Top 10 | Basis |
|---|---|---|
| long +15 % | 32.7 % | 19.6 % |
| long +20 % | 24.0 % | 11.0 % |
| short −15 % | 26.6 % | 12.3 % |
| short −20 % | 15.6 % | 5.7 % |

## Richtung: Ranking-Varianten (Test)

| Ranking | Top k | Ziel ±10 % zuerst | Gegenrichtung zuerst | Ø Ergebnis je Trade |
|---|---|---|---|---|
| Long nach p(+10) − p(−10) | 3 | 40.2 % | 31.0 % | +1.02 % |
| Long nach p(+10) − p(−10) | 10 | 38.2 % | 30.4 % | +0.91 % |
| Short nach p(−10) − p(+10) | 3 | 30.9 % | 38.5 % | -0.54 % |
| Short nach p(−10) − p(+10) | 10 | 32.1 % | 35.4 % | -0.21 % |
| long nach geschätztem Ergebnis | 3 | 39.8 % | 31.4 % | +1.06 % |
| long nach geschätztem Ergebnis | 10 | 38.3 % | 29.0 % | +1.10 % |
| short nach geschätztem Ergebnis | 3 | 38.6 % | 34.6 % | +0.44 % |
| short nach geschätztem Ergebnis | 10 | 33.5 % | 35.8 % | -0.12 % |

## Ergebnis pro Trade (Test): Ausstieg bei ±10 %-Ziel, Stop oder nach 30 Tagen

| | Ø Ergebnis Top 3 | Ø Ergebnis Top 10 | Ø alle | Ø Stop | Gegenrichtung −10 % zuerst (Top 10) |
|---|---|---|---|---|---|
| long | +0.33 % | +0.56 % | +0.77 % | 8.7 % | 40.2 % |
| short | -0.16 % | -0.19 % | -0.65 % | 8.7 % | 44.9 % |

Hinweis: heutiges Index-Universum (Survivorship Bias), keine Kosten. Ziel und Stop am selben Tag zählen als Stop.

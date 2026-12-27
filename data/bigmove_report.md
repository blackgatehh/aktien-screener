# Big-Move-Modell · 2026-12-27 15:33 UTC

752 Aktien, 454,492 Aktien-Tage (jeder 2. Tag), Horizont 30 Handelstage, Stop 2 × ATR (5–10 %). Training bis 06.10.2025, Test ab 11.11.2025 (94,885 Aktien-Tage).

## Basisquoten (alle Aktien-Tage)

| Ziel vor Stop | Long | Short |
|---|---|---|
| 10 % | 29.5 % | 23.5 % |
| 15 % | 15.3 % | 11.2 % |
| 20 % | 8.1 % | 5.3 % |

## Modell außerhalb der Trainingszeit

Top 10 = die 10 Aktien mit der höchsten vorhergesagten Wahrscheinlichkeit je Tag.

| Richtung · Ziel | AUC | Top 10 je Tag | Top 3 je Tag | Basis | Faktor |
|---|---|---|---|---|---|
| long · 10 % | 0.609 | 51.2 % | 52.0 % | 34.2 % | 1.5× |

### long · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0458, 0.156] |          0.128 |         0.207 | 9489 |
| (0.156, 0.189]  |          0.173 |         0.263 | 9488 |
| (0.189, 0.217]  |          0.203 |         0.274 | 9489 |
| (0.217, 0.243]  |          0.23  |         0.301 | 9488 |
| (0.243, 0.27]   |          0.257 |         0.317 | 9489 |
| (0.27, 0.302]   |          0.286 |         0.344 | 9488 |
| (0.302, 0.341]  |          0.32  |         0.367 | 9488 |
| (0.341, 0.39]   |          0.364 |         0.4   | 9489 |
| (0.39, 0.46]    |          0.422 |         0.444 | 9488 |
| (0.46, 0.856]   |          0.539 |         0.508 | 9489 |

### long · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     5.22 |   2.69 |
| ret5           |     0.1  |   0.31 |
| ret20          |     1.37 |   0.89 |
| ret60          |    -0.75 |   2.12 |
| ret126         |    16.79 |   5.93 |
| ret252         |    67.03 |  11.54 |
| rs20           |     0.53 |  -0.08 |
| rs60           |    -3.41 |  -1.07 |
| rs126          |     9.44 |  -2.31 |
| d_hi252        |   -27.73 | -12.57 |
| d_lo252        |   106.89 |  31.24 |
| stack          |     0    |   0    |
| slope200       |     1.78 |   0.79 |
| slope50        |    -0.02 |   0.32 |
| d200_atr       |     1.25 |   1.42 |
| d50_atr        |     0.06 |   0.32 |
| d20_atr        |     0.08 |   0.15 |
| x5_13          |     0    |   1    |
| x20_50         |    -1    |   6    |
| x50_200        |   154    |  64    |
| rsi            |    50.68 |  51.43 |
| rsi2           |    47.9  |  53.44 |
| vol5_50        |     0.94 |   0.95 |
| vol1_50        |     0.87 |   0.89 |
| gap_up20       |     4.27 |   1.73 |
| gap_dn20       |     3.99 |   1.58 |
| range20_atr    |     4.93 |   4.61 |
| range60_atr    |     9.07 |   8.01 |
| close_pos      |     0.46 |   0.5  |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.7  |   0.7  |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |     0.37 |   0.37 |

| short · 10 % | 0.640 | 43.0 % | 46.8 % | 24.8 % | 1.7× |

### short · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin             |   vorhergesagt |   eingetreten |    n |
|:----------------|---------------:|--------------:|-----:|
| (0.0231, 0.129] |          0.098 |         0.105 | 9489 |
| (0.129, 0.165]  |          0.148 |         0.155 | 9488 |
| (0.165, 0.197]  |          0.181 |         0.174 | 9489 |
| (0.197, 0.227]  |          0.212 |         0.205 | 9488 |
| (0.227, 0.256]  |          0.241 |         0.232 | 9489 |
| (0.256, 0.291]  |          0.273 |         0.253 | 9488 |
| (0.291, 0.333]  |          0.311 |         0.275 | 9488 |
| (0.333, 0.386]  |          0.358 |         0.305 | 9489 |
| (0.386, 0.451]  |          0.417 |         0.351 | 9488 |
| (0.451, 0.726]  |          0.504 |         0.427 | 9489 |

### short · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.77 |   2.69 |
| ret5           |    -0.45 |   0.31 |
| ret20          |    -2.27 |   0.89 |
| ret60          |    -0.96 |   2.12 |
| ret126         |     6.4  |   5.93 |
| ret252         |    20.73 |  11.54 |
| rs20           |    -2.65 |  -0.08 |
| rs60           |    -3.53 |  -1.07 |
| rs126          |    -0.99 |  -2.31 |
| d_hi252        |   -23.66 | -12.57 |
| d_lo252        |    49.7  |  31.24 |
| stack          |     0    |   0    |
| slope200       |     0.83 |   0.79 |
| slope50        |    -0.46 |   0.32 |
| d200_atr       |     0.39 |   1.42 |
| d50_atr        |    -0.36 |   0.32 |
| d20_atr        |    -0.27 |   0.15 |
| x5_13          |    -1    |   1    |
| x20_50         |    -2    |   6    |
| x50_200        |   124    |  64    |
| rsi            |    47.63 |  51.43 |
| rsi2           |    46.91 |  53.44 |
| vol5_50        |     0.96 |   0.95 |
| vol1_50        |     0.88 |   0.89 |
| gap_up20       |     2.89 |   1.73 |
| gap_dn20       |     2.7  |   1.58 |
| range20_atr    |     4.68 |   4.61 |
| range60_atr    |     7.6  |   8.01 |
| close_pos      |     0.49 |   0.5  |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.67 |   0.7  |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -1.26 |   0.37 |

## Weitere Ziele mit demselben Ranking (Test, Top 10 je Tag)

| | Top 10 | Basis |
|---|---|---|
| long +15 % | 37.6 % | 19.2 % |
| long +20 % | 27.6 % | 10.6 % |
| short −15 % | 29.8 % | 12.2 % |
| short −20 % | 18.3 % | 5.7 % |

## Richtung: Ranking-Varianten (Test)

| Ranking | Top k | Ziel ±10 % zuerst | Gegenrichtung zuerst | Ø Ergebnis je Trade |
|---|---|---|---|---|
| Long nach p(+10) − p(−10) | 3 | 43.5 % | 30.4 % | +1.28 % |
| Long nach p(+10) − p(−10) | 10 | 42.3 % | 28.9 % | +1.25 % |
| Short nach p(−10) − p(+10) | 3 | 31.4 % | 34.4 % | -0.33 % |
| Short nach p(−10) − p(+10) | 10 | 31.2 % | 34.4 % | -0.31 % |
| long nach geschätztem Ergebnis | 3 | 42.7 % | 29.3 % | +0.99 % |
| long nach geschätztem Ergebnis | 10 | 40.4 % | 26.9 % | +1.10 % |
| short nach geschätztem Ergebnis | 3 | 36.6 % | 39.4 % | -0.26 % |
| short nach geschätztem Ergebnis | 10 | 34.8 % | 35.8 % | -0.02 % |

## Ergebnis pro Trade (Test): Ausstieg bei ±10 %-Ziel, Stop oder nach 30 Tagen

| | Ø Ergebnis Top 3 | Ø Ergebnis Top 10 | Ø alle | Ø Stop | Gegenrichtung −10 % zuerst (Top 10) |
|---|---|---|---|---|---|
| long | +0.81 % | +0.99 % | +0.84 % | 9.2 % | 40.4 % |
| short | +0.26 % | -0.11 % | -0.71 % | 8.9 % | 44.2 % |

Hinweis: heutiges Index-Universum (Survivorship Bias), keine Kosten. Ziel und Stop am selben Tag zählen als Stop.

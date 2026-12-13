# Big-Move-Modell · 2026-12-13 10:01 UTC

617 Aktien, 373,411 Aktien-Tage (jeder 2. Tag), Horizont 30 Handelstage, Stop 2 × ATR (5–10 %). Training bis 23.09.2025, Test ab 29.10.2025 (77,836 Aktien-Tage).

## Basisquoten (alle Aktien-Tage)

| Ziel vor Stop | Long | Short |
|---|---|---|
| 10 % | 30.1 % | 24.1 % |
| 15 % | 15.8 % | 11.7 % |
| 20 % | 8.4 % | 5.5 % |

## Modell außerhalb der Trainingszeit

Top 10 = die 10 Aktien mit der höchsten vorhergesagten Wahrscheinlichkeit je Tag.

| Richtung · Ziel | AUC | Top 10 je Tag | Top 3 je Tag | Basis | Faktor |
|---|---|---|---|---|---|
| long · 10 % | 0.619 | 47.6 % | 46.6 % | 35.0 % | 1.4× |

### long · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin                           |   vorhergesagt |   eingetreten |    n |
|:------------------------------|---------------:|--------------:|-----:|
| (0.040799999999999996, 0.156] |          0.13  |         0.205 | 7784 |
| (0.156, 0.192]                |          0.175 |         0.251 | 7784 |
| (0.192, 0.223]                |          0.208 |         0.276 | 7783 |
| (0.223, 0.253]                |          0.237 |         0.3   | 7784 |
| (0.253, 0.285]                |          0.269 |         0.332 | 7783 |
| (0.285, 0.32]                 |          0.302 |         0.351 | 7784 |
| (0.32, 0.359]                 |          0.339 |         0.371 | 7783 |
| (0.359, 0.408]                |          0.383 |         0.416 | 7784 |
| (0.408, 0.479]                |          0.44  |         0.462 | 7783 |
| (0.479, 0.839]                |          0.551 |         0.532 | 7784 |

### long · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.8  |   2.73 |
| ret5           |     0.15 |   0.16 |
| ret20          |    -0.92 |   0.6  |
| ret60          |    -5.41 |   1.85 |
| ret126         |     6.09 |   5.31 |
| ret252         |    33.15 |  10.11 |
| rs20           |    -1.37 |  -0.38 |
| rs60           |    -7.97 |  -1.59 |
| rs126          |    -2.53 |  -3.33 |
| d_hi252        |   -32    | -13.14 |
| d_lo252        |    79.3  |  30.41 |
| stack          |     0    |   0    |
| slope200       |     0.5  |   0.72 |
| slope50        |    -1.08 |   0.23 |
| d200_atr       |     0.06 |   1.25 |
| d50_atr        |    -0.45 |   0.22 |
| d20_atr        |    -0.09 |   0.09 |
| x5_13          |     0    |   0    |
| x20_50         |   -15    |   4    |
| x50_200        |    84    |  57    |
| rsi            |    48.57 |  50.85 |
| rsi2           |    48.23 |  51.51 |
| vol5_50        |     0.95 |   0.96 |
| vol1_50        |     0.89 |   0.92 |
| gap_up20       |     3.63 |   1.75 |
| gap_dn20       |     3.59 |   1.57 |
| range20_atr    |     4.74 |   4.57 |
| range60_atr    |     9.08 |   7.97 |
| close_pos      |     0.51 |   0.5  |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.68 |   0.7  |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.38 |   0.23 |

| short · 10 % | 0.647 | 43.0 % | 44.4 % | 25.2 % | 1.7× |

### short · Kalibrierung (Test, Zehntel nach Vorhersage)

| bin                           |   vorhergesagt |   eingetreten |    n |
|:------------------------------|---------------:|--------------:|-----:|
| (0.026799999999999997, 0.122] |          0.094 |         0.097 | 7784 |
| (0.122, 0.159]                |          0.141 |         0.154 | 7784 |
| (0.159, 0.192]                |          0.175 |         0.183 | 7783 |
| (0.192, 0.225]                |          0.208 |         0.2   | 7784 |
| (0.225, 0.26]                 |          0.242 |         0.228 | 7783 |
| (0.26, 0.298]                 |          0.279 |         0.259 | 7784 |
| (0.298, 0.343]                |          0.32  |         0.281 | 7783 |
| (0.343, 0.4]                  |          0.37  |         0.318 | 7784 |
| (0.4, 0.473]                  |          0.435 |         0.363 | 7783 |
| (0.473, 0.763]                |          0.536 |         0.437 | 7784 |

### short · typisches Profil der Top 10 (Median)

|                |   Top 10 |   alle |
|:---------------|---------:|-------:|
| atr_pct        |     4.62 |   2.73 |
| ret5           |    -0.82 |   0.16 |
| ret20          |    -1.02 |   0.6  |
| ret60          |     2.73 |   1.85 |
| ret126         |    12.88 |   5.31 |
| ret252         |    25.63 |  10.11 |
| rs20           |    -1.72 |  -0.38 |
| rs60           |    -0.37 |  -1.59 |
| rs126          |     4.06 |  -3.33 |
| d_hi252        |   -20.75 | -13.14 |
| d_lo252        |    57.13 |  30.41 |
| stack          |     0    |   0    |
| slope200       |     1.61 |   0.72 |
| slope50        |     0.35 |   0.23 |
| d200_atr       |     1.03 |   1.25 |
| d50_atr        |    -0.04 |   0.22 |
| d20_atr        |    -0.19 |   0.09 |
| x5_13          |     0    |   0    |
| x20_50         |     7    |   4    |
| x50_200        |   116    |  57    |
| rsi            |    48.62 |  50.85 |
| rsi2           |    43.69 |  51.51 |
| vol5_50        |     0.93 |   0.96 |
| vol1_50        |     0.88 |   0.92 |
| gap_up20       |     2.83 |   1.75 |
| gap_dn20       |     2.77 |   1.57 |
| range20_atr    |     4.42 |   4.57 |
| range60_atr    |     7.72 |   7.97 |
| close_pos      |     0.46 |   0.5  |
| updays10       |     5    |   5    |
| bench_side     |     1    |   1    |
| bench_ret20    |     0.64 |   0.7  |
| hi_new20       |     0    |   0    |
| lo_new20       |     0    |   0    |
| dist_ema20_pct |    -0.8  |   0.23 |

## Weitere Ziele mit demselben Ranking (Test, Top 10 je Tag)

| | Top 10 | Basis |
|---|---|---|
| long +15 % | 33.2 % | 19.9 % |
| long +20 % | 24.2 % | 11.1 % |
| short −15 % | 27.3 % | 12.4 % |
| short −20 % | 15.7 % | 5.9 % |

## Richtung: Ranking-Varianten (Test)

| Ranking | Top k | Ziel ±10 % zuerst | Gegenrichtung zuerst | Ø Ergebnis je Trade |
|---|---|---|---|---|
| Long nach p(+10) − p(−10) | 3 | 39.9 % | 28.6 % | +1.17 % |
| Long nach p(+10) − p(−10) | 10 | 39.2 % | 28.1 % | +1.12 % |
| Short nach p(−10) − p(+10) | 3 | 30.9 % | 35.9 % | -0.39 % |
| Short nach p(−10) − p(+10) | 10 | 30.8 % | 35.2 % | -0.41 % |
| long nach geschätztem Ergebnis | 3 | 38.6 % | 30.5 % | +0.97 % |
| long nach geschätztem Ergebnis | 10 | 37.3 % | 28.6 % | +1.00 % |
| short nach geschätztem Ergebnis | 3 | 35.3 % | 37.6 % | -0.21 % |
| short nach geschätztem Ergebnis | 10 | 32.5 % | 36.7 % | -0.26 % |

## Ergebnis pro Trade (Test): Ausstieg bei ±10 %-Ziel, Stop oder nach 30 Tagen

| | Ø Ergebnis Top 3 | Ø Ergebnis Top 10 | Ø alle | Ø Stop | Gegenrichtung −10 % zuerst (Top 10) |
|---|---|---|---|---|---|
| long | +0.25 % | +0.77 % | +0.86 % | 8.7 % | 39.4 % |
| short | -0.18 % | +0.02 % | -0.74 % | 8.6 % | 43.8 % |

Hinweis: heutiges Index-Universum (Survivorship Bias), keine Kosten. Ziel und Stop am selben Tag zählen als Stop.

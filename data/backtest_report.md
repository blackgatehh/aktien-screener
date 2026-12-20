# Backtest Fibonacci-Setups · 2026-12-20 08:15 UTC

Zeitraum 6y, 623 Titel, 161,804 Signaltage aus 16,439 Setups. Limit-Ausführungsquote 62 %. Gewinn = Ziel 1 (= 1 R, Abstand wie der Stop) vor dem Stop innerhalb von 60 Handelstagen. Altes Ziel (Swing-Extrem) erreichen nur 21.7 %.

**Basisquote:** 49.7 % aller ausgeführten Setups erreichen Ziel 1 vor dem Stop.

**Modellgüte außerhalb der Trainingszeit** (ab 2025-12-17, 31,274 Signale): AUC 0.533 (0,5 = Zufall), Brier 0.249.
**Schwellen:** Aufnahme in die Top 10 ab 55%, Verbleib bis 51%.

## Trefferquote nach übergeordnetem Trend (EMA 50/200)
Long im Aufwärtstrend bzw. Short im Abwärtstrend = mit dem Trend.

| rt                  |     n |   setups |   trefferquote |   avg_R |
|:--------------------|------:|---------:|---------------:|--------:|
| gegen Trend · long  | 16200 |     2256 |           51.5 |    0.02 |
| gegen Trend · short | 33853 |     4230 |           47.7 |   -0.05 |
| mit Trend · long    | 41797 |     5055 |           53.9 |    0.08 |
| mit Trend · short   | 35449 |     4024 |           47   |   -0.06 |
| seitwärts · long    | 15431 |     2783 |           52.7 |    0.05 |
| seitwärts · short   | 19074 |     3099 |           44.9 |   -0.11 |

## Trefferquote nach EMA-Fächer (5>13>20>50>200, in Tradingrichtung, −1 … +1)

| stack        |     n |   setups |   trefferquote |   avg_R |
|:-------------|------:|---------:|---------------:|--------:|
| klar dagegen | 68829 |    10129 |           49.3 |   -0.02 |
| eher dagegen | 48817 |    10103 |           48.6 |   -0.03 |
| eher dafür   | 28340 |     7844 |           49.9 |   -0.01 |
| klar dafür   | 15818 |     4361 |           54   |    0.08 |

## Umkehrkerze am Signaltag

|   trigger |      n |   setups |   trefferquote |   avg_R |
|----------:|-------:|---------:|---------------:|--------:|
|         0 | 149160 |    16253 |           49.6 |   -0.01 |
|         1 |  12644 |     7390 |           50.3 |   -0    |

## Kalibrierung außerhalb der Trainingszeit (vorhergesagt vs. eingetreten)

| p             |     n |   setups |   trefferquote |   avg_R |
|:--------------|------:|---------:|---------------:|--------:|
| (-0.001, 0.4] |    68 |       31 |           42.6 |   -0.19 |
| (0.4, 0.45]   |  3004 |      896 |           46.4 |   -0.09 |
| (0.45, 0.5]   | 13032 |     2036 |           47.2 |   -0.07 |
| (0.5, 0.55]   | 12061 |     1989 |           52.3 |    0.04 |
| (0.55, 0.6]   |  2999 |      830 |           54   |    0.08 |
| (0.6, 0.65]   |   110 |       64 |           52.7 |    0.04 |

## Modellgewichte (standardisiert, + = erhöht die Wahrscheinlichkeit)

|                    |   Gewicht |
|:-------------------|----------:|
| is_short           |    -0.142 |
| retrace            |    -0.114 |
| x20_50_aligned     |    -0.061 |
| ext_atr            |    -0.061 |
| bench_aligned      |    -0.058 |
| x50_200_aligned    |    -0.041 |
| t1_atr             |    -0.034 |
| rsi_side           |    -0.032 |
| rs126              |    -0.031 |
| rsi2_side          |    -0.02  |
| x5_13_turn         |    -0.018 |
| conf_ema           |    -0.015 |
| zone_dist_abs      |    -0.01  |
| d200_atr           |    -0.009 |
| atr_pct            |    -0.005 |
| rsi_turn           |     0.003 |
| trigger            |     0.009 |
| slope200           |     0.022 |
| crv                |     0.035 |
| trend_aligned      |     0.036 |
| trend_against      |     0.04  |
| zone_in            |     0.044 |
| bars_since_extreme |     0.057 |
| stack              |     0.071 |

Hinweis: heutiges Index-Universum (Survivorship Bias), Gebühren und Spreads nicht berücksichtigt.

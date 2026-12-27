# Backtest Fibonacci-Setups · 2026-12-27 14:51 UTC

Zeitraum 6y, 760 Titel, 198,546 Signaltage aus 19,946 Setups. Limit-Ausführungsquote 62 %. Gewinn = Ziel 1 (= 1 R, Abstand wie der Stop) vor dem Stop innerhalb von 60 Handelstagen. Altes Ziel (Swing-Extrem) erreichen nur 21.6 %.

**Basisquote:** 49.8 % aller ausgeführten Setups erreichen Ziel 1 vor dem Stop.

**Modellgüte außerhalb der Trainingszeit** (ab 2025-12-22, 38,381 Signale): AUC 0.535 (0,5 = Zufall), Brier 0.249.
**Schwellen:** Aufnahme in die Top 10 ab 57%, Verbleib bis 53%.

## Trefferquote nach übergeordnetem Trend (EMA 50/200)
Long im Aufwärtstrend bzw. Short im Abwärtstrend = mit dem Trend.

| rt                  |     n |   setups |   trefferquote |   avg_R |
|:--------------------|------:|---------:|---------------:|--------:|
| gegen Trend · long  | 20084 |     2756 |           51.9 |    0.03 |
| gegen Trend · short | 41269 |     5112 |           47.6 |   -0.06 |
| mit Trend · long    | 51334 |     6169 |           54.4 |    0.08 |
| mit Trend · short   | 43433 |     4883 |           46.7 |   -0.07 |
| seitwärts · long    | 18914 |     3347 |           52.7 |    0.05 |
| seitwärts · short   | 23512 |     3791 |           45.4 |   -0.1  |

## Trefferquote nach EMA-Fächer (5>13>20>50>200, in Tradingrichtung, −1 … +1)

| stack        |     n |   setups |   trefferquote |   avg_R |
|:-------------|------:|---------:|---------------:|--------:|
| klar dagegen | 83777 |    12218 |           49.5 |   -0.02 |
| eher dagegen | 59633 |    12233 |           48.9 |   -0.03 |
| eher dafür   | 35344 |     9566 |           50   |   -0    |
| klar dafür   | 19792 |     5354 |           53.4 |    0.07 |

## Umkehrkerze am Signaltag

|   trigger |      n |   setups |   trefferquote |   avg_R |
|----------:|-------:|---------:|---------------:|--------:|
|         0 | 182995 |    19734 |           49.8 |   -0.01 |
|         1 |  15551 |     9032 |           50.2 |   -0    |

## Kalibrierung außerhalb der Trainingszeit (vorhergesagt vs. eingetreten)

| p             |     n |   setups |   trefferquote |   avg_R |
|:--------------|------:|---------:|---------------:|--------:|
| (-0.001, 0.4] |   145 |       50 |           34.5 |   -0.34 |
| (0.4, 0.45]   |  3884 |     1068 |           46.9 |   -0.07 |
| (0.45, 0.5]   | 15677 |     2392 |           46.6 |   -0.08 |
| (0.5, 0.55]   | 14272 |     2382 |           52.5 |    0.04 |
| (0.55, 0.6]   |  4201 |     1003 |           53.9 |    0.08 |
| (0.6, 0.65]   |   201 |       88 |           54.7 |    0.08 |
| (0.65, 1.0]   |     1 |        1 |          100   |    1    |

## Modellgewichte (standardisiert, + = erhöht die Wahrscheinlichkeit)

|                    |   Gewicht |
|:-------------------|----------:|
| is_short           |    -0.155 |
| retrace            |    -0.109 |
| bench_aligned      |    -0.068 |
| x50_200_aligned    |    -0.064 |
| x20_50_aligned     |    -0.058 |
| ext_atr            |    -0.055 |
| rsi_side           |    -0.053 |
| t1_atr             |    -0.051 |
| rs126              |    -0.034 |
| x5_13_turn         |    -0.017 |
| conf_ema           |    -0.016 |
| rsi2_side          |    -0.009 |
| zone_dist_abs      |    -0.008 |
| atr_pct            |    -0.007 |
| rsi_turn           |     0.001 |
| trigger            |     0.005 |
| slope200           |     0.012 |
| d200_atr           |     0.023 |
| trend_against      |     0.025 |
| trend_aligned      |     0.034 |
| zone_in            |     0.037 |
| crv                |     0.04  |
| stack              |     0.068 |
| bars_since_extreme |     0.072 |

Hinweis: heutiges Index-Universum (Survivorship Bias), Gebühren und Spreads nicht berücksichtigt.

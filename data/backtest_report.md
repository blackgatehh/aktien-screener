# Backtest Fibonacci-Setups · 2026-12-13 09:24 UTC

Zeitraum 6y, 623 Titel, 161,654 Signaltage aus 16,400 Setups. Limit-Ausführungsquote 62 %. Gewinn = Ziel 1 (= 1 R, Abstand wie der Stop) vor dem Stop innerhalb von 60 Handelstagen. Altes Ziel (Swing-Extrem) erreichen nur 21.7 %.

**Basisquote:** 49.6 % aller ausgeführten Setups erreichen Ziel 1 vor dem Stop.

**Modellgüte außerhalb der Trainingszeit** (ab 2025-12-10, 30,956 Signale): AUC 0.539 (0,5 = Zufall), Brier 0.249.
**Schwellen:** Aufnahme in die Top 10 ab 55%, Verbleib bis 50%.

## Trefferquote nach übergeordnetem Trend (EMA 50/200)
Long im Aufwärtstrend bzw. Short im Abwärtstrend = mit dem Trend.

| rt                  |     n |   setups |   trefferquote |   avg_R |
|:--------------------|------:|---------:|---------------:|--------:|
| gegen Trend · long  | 16109 |     2248 |           51.6 |    0.03 |
| gegen Trend · short | 33954 |     4238 |           47.5 |   -0.06 |
| mit Trend · long    | 41704 |     5039 |           53.9 |    0.08 |
| mit Trend · short   | 35485 |     4010 |           47   |   -0.07 |
| seitwärts · long    | 15327 |     2766 |           52.7 |    0.05 |
| seitwärts · short   | 19075 |     3101 |           44.7 |   -0.12 |

## Trefferquote nach EMA-Fächer (5>13>20>50>200, in Tradingrichtung, −1 … +1)

| stack        |     n |   setups |   trefferquote |   avg_R |
|:-------------|------:|---------:|---------------:|--------:|
| klar dagegen | 68765 |    10127 |           49.3 |   -0.02 |
| eher dagegen | 48829 |    10100 |           48.6 |   -0.03 |
| eher dafür   | 28285 |     7821 |           49.9 |   -0    |
| klar dafür   | 15775 |     4348 |           54   |    0.08 |

## Umkehrkerze am Signaltag

|   trigger |      n |   setups |   trefferquote |   avg_R |
|----------:|-------:|---------:|---------------:|--------:|
|         0 | 149046 |    16221 |           49.6 |   -0.01 |
|         1 |  12608 |     7364 |           50.3 |    0    |

## Kalibrierung außerhalb der Trainingszeit (vorhergesagt vs. eingetreten)

| p             |     n |   setups |   trefferquote |   avg_R |
|:--------------|------:|---------:|---------------:|--------:|
| (-0.001, 0.4] |    56 |       26 |           46.4 |   -0.12 |
| (0.4, 0.45]   |  3055 |      905 |           46   |   -0.1  |
| (0.45, 0.5]   | 13001 |     2028 |           47   |   -0.07 |
| (0.5, 0.55]   | 11982 |     1949 |           52.8 |    0.05 |
| (0.55, 0.6]   |  2773 |      786 |           55.4 |    0.11 |
| (0.6, 0.65]   |    89 |       50 |           48.3 |   -0.05 |

## Modellgewichte (standardisiert, + = erhöht die Wahrscheinlichkeit)

|                    |   Gewicht |
|:-------------------|----------:|
| is_short           |    -0.147 |
| retrace            |    -0.117 |
| ext_atr            |    -0.062 |
| bench_aligned      |    -0.058 |
| x20_50_aligned     |    -0.056 |
| x50_200_aligned    |    -0.041 |
| t1_atr             |    -0.034 |
| rsi_side           |    -0.03  |
| rs126              |    -0.026 |
| rsi2_side          |    -0.02  |
| x5_13_turn         |    -0.017 |
| conf_ema           |    -0.014 |
| d200_atr           |    -0.013 |
| zone_dist_abs      |    -0.012 |
| atr_pct            |    -0.002 |
| rsi_turn           |     0.002 |
| trigger            |     0.01  |
| slope200           |     0.019 |
| crv                |     0.035 |
| trend_aligned      |     0.039 |
| trend_against      |     0.04  |
| zone_in            |     0.045 |
| bars_since_extreme |     0.058 |
| stack              |     0.068 |

Hinweis: heutiges Index-Universum (Survivorship Bias), Gebühren und Spreads nicht berücksichtigt.

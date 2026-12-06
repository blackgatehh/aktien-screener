# Backtest Fibonacci-Setups · 2026-12-06 08:33 UTC

Zeitraum 6y, 623 Titel, 161,384 Signaltage aus 16,403 Setups. Limit-Ausführungsquote 62 %. Gewinn = Ziel 1 (= 1 R, Abstand wie der Stop) vor dem Stop innerhalb von 60 Handelstagen. Altes Ziel (Swing-Extrem) erreichen nur 21.7 %.

**Basisquote:** 49.6 % aller ausgeführten Setups erreichen Ziel 1 vor dem Stop.

**Modellgüte außerhalb der Trainingszeit** (ab 2025-12-03, 30,792 Signale): AUC 0.543 (0,5 = Zufall), Brier 0.249.
**Schwellen:** Aufnahme in die Top 10 ab 55%, Verbleib bis 50%.

## Trefferquote nach übergeordnetem Trend (EMA 50/200)
Long im Aufwärtstrend bzw. Short im Abwärtstrend = mit dem Trend.

| rt                  |     n |   setups |   trefferquote |   avg_R |
|:--------------------|------:|---------:|---------------:|--------:|
| gegen Trend · long  | 16038 |     2243 |           51.7 |    0.03 |
| gegen Trend · short | 33901 |     4241 |           47.4 |   -0.06 |
| mit Trend · long    | 41531 |     5039 |           54.1 |    0.08 |
| mit Trend · short   | 35637 |     4014 |           46.9 |   -0.07 |
| seitwärts · long    | 15201 |     2766 |           52.5 |    0.05 |
| seitwärts · short   | 19076 |     3097 |           44.4 |   -0.12 |

## Trefferquote nach EMA-Fächer (5>13>20>50>200, in Tradingrichtung, −1 … +1)

| stack        |     n |   setups |   trefferquote |   avg_R |
|:-------------|------:|---------:|---------------:|--------:|
| klar dagegen | 68490 |    10114 |           49.2 |   -0.03 |
| eher dagegen | 48751 |    10092 |           48.6 |   -0.03 |
| eher dafür   | 28322 |     7825 |           49.8 |   -0.01 |
| klar dafür   | 15821 |     4358 |           53.9 |    0.08 |

## Umkehrkerze am Signaltag

|   trigger |      n |   setups |   trefferquote |   avg_R |
|----------:|-------:|---------:|---------------:|--------:|
|         0 | 148803 |    16221 |           49.5 |   -0.02 |
|         1 |  12581 |     7367 |           50.4 |    0    |

## Kalibrierung außerhalb der Trainingszeit (vorhergesagt vs. eingetreten)

| p             |     n |   setups |   trefferquote |   avg_R |
|:--------------|------:|---------:|---------------:|--------:|
| (-0.001, 0.4] |    69 |       32 |           47.8 |   -0.09 |
| (0.4, 0.45]   |  3253 |      921 |           45.2 |   -0.11 |
| (0.45, 0.5]   | 12963 |     2010 |           46.7 |   -0.08 |
| (0.5, 0.55]   | 11612 |     1892 |           53   |    0.05 |
| (0.55, 0.6]   |  2808 |      766 |           55.6 |    0.12 |
| (0.6, 0.65]   |    87 |       48 |           50.6 |    0    |

## Modellgewichte (standardisiert, + = erhöht die Wahrscheinlichkeit)

|                    |   Gewicht |
|:-------------------|----------:|
| is_short           |    -0.151 |
| retrace            |    -0.114 |
| x20_50_aligned     |    -0.058 |
| ext_atr            |    -0.057 |
| bench_aligned      |    -0.057 |
| t1_atr             |    -0.037 |
| x50_200_aligned    |    -0.032 |
| rs126              |    -0.025 |
| rsi_side           |    -0.024 |
| rsi2_side          |    -0.022 |
| x5_13_turn         |    -0.016 |
| d200_atr           |    -0.015 |
| conf_ema           |    -0.014 |
| zone_dist_abs      |    -0.01  |
| atr_pct            |    -0.002 |
| rsi_turn           |    -0.001 |
| trigger            |     0.011 |
| slope200           |     0.019 |
| crv                |     0.035 |
| zone_in            |     0.044 |
| trend_aligned      |     0.044 |
| trend_against      |     0.045 |
| bars_since_extreme |     0.06  |
| stack              |     0.066 |

Hinweis: heutiges Index-Universum (Survivorship Bias), Gebühren und Spreads nicht berücksichtigt.

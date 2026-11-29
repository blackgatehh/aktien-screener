# Backtest Fibonacci-Setups · 2026-11-29 08:32 UTC

Zeitraum 6y, 623 Titel, 161,841 Signaltage aus 16,440 Setups. Limit-Ausführungsquote 62 %. Gewinn = Ziel 1 (= 1 R, Abstand wie der Stop) vor dem Stop innerhalb von 60 Handelstagen. Altes Ziel (Swing-Extrem) erreichen nur 21.7 %.

**Basisquote:** 49.6 % aller ausgeführten Setups erreichen Ziel 1 vor dem Stop.

**Modellgüte außerhalb der Trainingszeit** (ab 2025-11-25, 30,910 Signale): AUC 0.543 (0,5 = Zufall), Brier 0.249.
**Schwellen:** Aufnahme in die Top 10 ab 55%, Verbleib bis 51%.

## Trefferquote nach übergeordnetem Trend (EMA 50/200)
Long im Aufwärtstrend bzw. Short im Abwärtstrend = mit dem Trend.

| rt                  |     n |   setups |   trefferquote |   avg_R |
|:--------------------|------:|---------:|---------------:|--------:|
| gegen Trend · long  | 16033 |     2242 |           51.7 |    0.03 |
| gegen Trend · short | 33880 |     4254 |           47.4 |   -0.06 |
| mit Trend · long    | 41811 |     5059 |           54.2 |    0.08 |
| mit Trend · short   | 35741 |     4018 |           46.9 |   -0.07 |
| seitwärts · long    | 15250 |     2772 |           52.5 |    0.05 |
| seitwärts · short   | 19126 |     3098 |           44.3 |   -0.12 |

## Trefferquote nach EMA-Fächer (5>13>20>50>200, in Tradingrichtung, −1 … +1)

| stack        |     n |   setups |   trefferquote |   avg_R |
|:-------------|------:|---------:|---------------:|--------:|
| klar dagegen | 68528 |    10145 |           49.2 |   -0.03 |
| eher dagegen | 48954 |    10143 |           48.6 |   -0.03 |
| eher dafür   | 28466 |     7852 |           49.8 |   -0.01 |
| klar dafür   | 15893 |     4368 |           54   |    0.08 |

## Umkehrkerze am Signaltag

|   trigger |      n |   setups |   trefferquote |   avg_R |
|----------:|-------:|---------:|---------------:|--------:|
|         0 | 149221 |    16258 |           49.5 |   -0.02 |
|         1 |  12620 |     7386 |           50.2 |   -0    |

## Kalibrierung außerhalb der Trainingszeit (vorhergesagt vs. eingetreten)

| p             |     n |   setups |   trefferquote |   avg_R |
|:--------------|------:|---------:|---------------:|--------:|
| (-0.001, 0.4] |    59 |       27 |           50.8 |   -0.02 |
| (0.4, 0.45]   |  3239 |      921 |           45.2 |   -0.11 |
| (0.45, 0.5]   | 12871 |     2006 |           46.4 |   -0.08 |
| (0.5, 0.55]   | 11615 |     1878 |           53.2 |    0.06 |
| (0.55, 0.6]   |  3017 |      773 |           55   |    0.11 |
| (0.6, 0.65]   |   109 |       56 |           52.3 |    0.04 |

## Modellgewichte (standardisiert, + = erhöht die Wahrscheinlichkeit)

|                    |   Gewicht |
|:-------------------|----------:|
| is_short           |    -0.151 |
| retrace            |    -0.111 |
| ext_atr            |    -0.06  |
| x20_50_aligned     |    -0.058 |
| bench_aligned      |    -0.053 |
| t1_atr             |    -0.034 |
| x50_200_aligned    |    -0.026 |
| rs126              |    -0.023 |
| rsi2_side          |    -0.023 |
| d200_atr           |    -0.02  |
| rsi_side           |    -0.018 |
| conf_ema           |    -0.015 |
| x5_13_turn         |    -0.014 |
| zone_dist_abs      |    -0.011 |
| atr_pct            |    -0.002 |
| rsi_turn           |    -0.002 |
| trigger            |     0.009 |
| slope200           |     0.016 |
| crv                |     0.033 |
| zone_in            |     0.042 |
| trend_aligned      |     0.046 |
| trend_against      |     0.047 |
| bars_since_extreme |     0.059 |
| stack              |     0.063 |

Hinweis: heutiges Index-Universum (Survivorship Bias), Gebühren und Spreads nicht berücksichtigt.

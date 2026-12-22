"""Gap-Forschung (22.12.2026): Wie zuverlässig schließen Kurslücken – je Aktie, über 20 Jahre?

Frage von Felipe: Gibt es Aktien, die (fast) 100 % ihrer Gaps geschlossen haben, und lohnt es sich,
deren aktuell offene Gaps zu handeln?

Definition
- Gap nach oben: Tief heute > Hoch gestern × (1 + MIN_GAP). Geschlossen, sobald ein späteres Tief das
  Vortageshoch (Gap-Unterkante) erreicht. Gap nach unten spiegelbildlich.
- Kurse dividendenbereinigt (auto_adjust), damit Dividendenabschläge keine Schein-Gaps erzeugen.

Ausgewertet
1. Schließquoten gesamt: in 5 / 20 / 60 / 250 Handelstagen, je Richtung, Größe, Volumen, Trend.
2. Bedingte Quote: Gap nach k Tagen noch offen → schließt es in den nächsten 20 Tagen?
3. Trade-Sicht: Einstieg am Schluss von Tag k, Ziel = Gap-Kante, Stop 2 ATR in Gegenrichtung,
   15 Handelstage: Ziel vor Stop? Dazu das Chance-Risiko (Abstand Ziel / 2 ATR).
4. Je Aktie: Quoten im Lernzeitraum (erste 15 Jahre) und im Testzeitraum (letzte 5 Jahre).
   Hält eine hohe Quote in der Vergangenheit, was sie verspricht? (Rangkorrelation, Top-Gruppen,
   „Fast-100-%-Aktien“)
5. Aktuell offene Gaps mit den Werten der jeweiligen Aktie → data/gaps_current.csv, data/gaps_watch.json

Ausgabe: data/gap_research.md, data/gaps_current.csv, data/gaps_watch.json, data/gaps_all.csv.gz
Aufruf:  python gap_research.py
"""
from __future__ import annotations

import json
import os
import time

import numpy as np
import pandas as pd

from backtest import download
from universe import load_universe

DATA = os.path.join(os.path.dirname(__file__), "data")
MIN_GAP = 0.01          # mindestens 1 % Lücke
YEARS = 20
TEST_YEARS = 5
AGES = (1, 5, 20, 60)   # Gap nach k Tagen noch offen
TRADE_H = 15            # Haltedauer Trade-Sicht
STOP_ATR = 2.0


def gaps_of(t: str, df: pd.DataFrame) -> list[dict]:
    o, h, l, c = (df[k].values.astype(float) for k in ("Open", "High", "Low", "Close"))
    v = df["Volume"].values.astype(float)
    n = len(c)
    prev = np.r_[c[0], c[:-1]]
    tr = np.maximum.reduce([h - l, np.abs(h - prev), np.abs(l - prev)])
    atr = pd.Series(tr).ewm(alpha=1 / 14, adjust=False).mean().values
    ema200 = pd.Series(c).ewm(span=200, adjust=False).mean().values
    vavg = pd.Series(v).rolling(50).mean().shift(1).values
    dates = df.index
    out = []
    for i in range(201, n):
        if l[i] > h[i - 1] * (1 + MIN_GAP):
            d, level = 1, h[i - 1]
            hit = l[i + 1:] <= level
        elif h[i] < l[i - 1] * (1 - MIN_GAP):
            d, level = -1, l[i - 1]
            hit = h[i + 1:] >= level
        else:
            continue
        fill = int(np.argmax(hit)) + 1 if hit.any() else None   # Tage bis zur Schließung
        open_days = n - 1 - i
        size = (l[i] / h[i - 1] - 1) if d > 0 else (1 - h[i] / l[i - 1])
        row = {"ticker": t, "date": dates[i].strftime("%Y-%m-%d"), "dir": "oben" if d > 0 else "unten",
               "level": level, "size_pct": size * 100, "size_atr": abs(c[i] - level) / atr[i],
               "vol_ratio": v[i] / vavg[i] if np.isfinite(vavg[i]) and vavg[i] > 0 else np.nan,
               "trend": "mit Trend" if (c[i] > ema200[i]) == (d > 0) else "gegen Trend",
               "days_fill": fill, "open_days": open_days}
        for H in (5, 20, 60, 250):
            row[f"fill{H}"] = (fill is not None and fill <= H) if open_days >= H or fill is not None else np.nan
        # Trade-Sicht ab Alter k
        for k in AGES:
            j = i + k
            if j + 1 >= n or (fill is not None and fill <= k):
                row[f"tr{k}"] = np.nan
                continue
            entry, a = c[j], atr[j]
            if (d > 0 and entry <= level) or (d < 0 and entry >= level):
                row[f"tr{k}"] = np.nan
                continue
            stop = entry + STOP_ATR * a if d > 0 else entry - STOP_ATR * a   # Trade Richtung Gap: oben → Short
            end = min(n, j + 1 + TRADE_H)
            if end - (j + 1) < TRADE_H and (fill is None or fill > k + TRADE_H):
                row[f"tr{k}"] = np.nan
                continue
            res = 0.0
            for m in range(j + 1, end):
                if (d > 0 and h[m] >= stop) or (d < 0 and l[m] <= stop):
                    res = 0.0
                    break
                if (d > 0 and l[m] <= level) or (d < 0 and h[m] >= level):
                    res = 1.0
                    break
            row[f"tr{k}"] = res
            row[f"crv{k}"] = abs(entry - level) / (STOP_ATR * a)
            row[f"open{k}_fill20"] = (fill is not None and fill <= k + 20) if (open_days >= k + 20 or fill is not None) else np.nan
        out.append(row)
    return out


def rate(s: pd.Series) -> float:
    s = s.dropna().astype(float)
    return round(s.mean() * 100, 1) if len(s) else np.nan


def summary(g: pd.DataFrame, by: str | None = None) -> pd.DataFrame:
    rows = []
    groups = [("alle", g)] if by is None else g.groupby(by, observed=True)
    for k, x in groups:
        r = {by or "": k, "n": len(x)}
        for H in (5, 20, 60, 250):
            r[f"zu in {H}T %"] = rate(x[f"fill{H}"])
        r["nie zu %"] = round((x["days_fill"].isna() & (x["open_days"] >= 250)).sum() / max(1, (x["open_days"] >= 250).sum()) * 100, 1)
        r["Median Tage"] = x["days_fill"].median()
        rows.append(r)
    return pd.DataFrame(rows).set_index(by or "")


def trade_table(g: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for k in AGES:
        x = g[g[f"tr{k}"].notna()]
        if not len(x):
            continue
        r = {"offen seit (Tage)": k, "n": len(x), "zu in 20T %": rate(x[f"open{k}_fill20"]),
             "Ziel vor Stop %": rate(x[f"tr{k}"]), "CRV Median": round(x[f"crv{k}"].median(), 2)}
        # Erwartungswert in R: Treffer × CRV − Fehlschläge × 1 (Zeitablauf ≈ 0, konservativ als −0,5)
        win = x[f"tr{k}"] == 1
        r["Erwartung R"] = round((win * x[f"crv{k}"]).mean() - (~win).mean() * 0.75, 2)
        for lo, hi in ((0, 0.5), (0.5, 1), (1, 2), (2, 99)):
            y = x[(x[f"crv{k}"] >= lo) & (x[f"crv{k}"] < hi)]
            r[f"Ziel vor Stop, CRV {lo}–{hi} %"] = rate(y[f"tr{k}"]) if len(y) >= 50 else np.nan
        rows.append(r)
    return pd.DataFrame(rows).set_index("offen seit (Tage)")


def per_stock(g: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for t, x in g.groupby("ticker"):
        r = {"ticker": t, "n": len(x)}
        for p in ("lern", "test"):
            y = x[x["period"] == p]
            r[f"n_{p}"] = len(y)
            r[f"zu20_{p}"] = rate(y["fill20"])
            r[f"zu250_{p}"] = rate(y["fill250"])
            r[f"trade5_{p}"] = rate(y["tr5"])
        r["zu20_alle"] = rate(x["fill20"])
        r["zu250_alle"] = rate(x["fill250"])
        rows.append(r)
    return pd.DataFrame(rows).set_index("ticker")


if __name__ == "__main__":
    uni = load_universe()
    prices = download(uni["ticker"].tolist(), "max")
    start = pd.Timestamp.today() - pd.DateOffset(years=YEARS)
    test_from = (pd.Timestamp.today() - pd.DateOffset(years=TEST_YEARS)).strftime("%Y-%m-%d")
    rows, t0 = [], time.time()
    for k, t in enumerate(uni["ticker"]):
        df = prices.get(t)
        if df is None:
            continue
        df = df[df.index >= start - pd.Timedelta(days=400)]   # Vorlauf für EMA 200
        try:
            rows += [r for r in gaps_of(t, df) if r["date"] >= start.strftime("%Y-%m-%d")]
        except Exception as exc:  # noqa: BLE001
            print(f"[{t}] {exc}")
        if k % 100 == 99:
            print(f"{k + 1}/{len(uni)} · {len(rows)} Gaps · {time.time() - t0:.0f}s")
    g = pd.DataFrame(rows)
    g["period"] = np.where(g["date"] >= test_from, "test", "lern")
    g["jahr"] = g["date"].str[:4]
    g["groesse"] = pd.cut(g["size_pct"], [0, 2, 4, 8, 999], labels=["1–2 %", "2–4 %", "4–8 %", "> 8 %"])
    g["volumen"] = pd.cut(g["vol_ratio"], [0, 1.5, 3, 999], labels=["normal", "erhöht (1,5–3x)", "hoch (> 3x, oft Zahlen)"])
    g.to_csv(os.path.join(DATA, "gaps_all.csv.gz"), index=False, compression="gzip")

    # ---------- je Aktie, Stabilität Lern → Test
    ps = per_stock(g)
    ok = ps[(ps["n_lern"] >= 20) & (ps["n_test"] >= 8)].dropna(subset=["zu20_lern", "zu20_test"])
    corr20 = ok["zu20_lern"].corr(ok["zu20_test"], method="spearman")
    corr250 = ok["zu250_lern"].corr(ok["zu250_test"], method="spearman")
    ok = ok.assign(q=pd.qcut(ok["zu20_lern"].rank(method="first"), 5, labels=["Q1 (niedrigste)", "Q2", "Q3", "Q4", "Q5 (höchste)"]))
    quint = ok.groupby("q", observed=True).agg(Aktien=("n", "size"), zu20_lern=("zu20_lern", "mean"),
                                               zu20_test=("zu20_test", "mean"), zu250_lern=("zu250_lern", "mean"),
                                               zu250_test=("zu250_test", "mean"), trade5_test=("trade5_test", "mean")).round(1)
    near100 = ps[(ps["n_lern"] >= 20) & (ps["zu250_lern"] >= 95)]

    # Test-Gaps der „Top-Aktien“ als Trade (echter Out-of-Sample-Test)
    top_q = set(ok[ok["q"] == "Q5 (höchste)"].index)
    gt = g[g["period"] == "test"]
    tt_all, tt_top = trade_table(gt), trade_table(gt[gt["ticker"].isin(top_q)])
    tt_n100 = trade_table(gt[gt["ticker"].isin(set(near100.index))]) if len(near100) else pd.DataFrame()

    # ---------- aktuell offene Gaps
    names = {}
    latest = os.path.join(DATA, "screener_latest.csv")
    if os.path.exists(latest):
        sl = pd.read_csv(latest)
        names = sl.set_index("ticker")[["name", "isin", "wkn", "close"]].to_dict("index")
    cur = g[g["days_fill"].isna() & (g["open_days"] <= 250)].copy()
    cur_rows = []
    for _, r in cur.iterrows():
        df = prices[r["ticker"]]
        c_last = float(df["Close"].iloc[-1])
        a = float((df["High"] - df["Low"]).tail(14).mean())
        st = ps.loc[r["ticker"]]
        age = int(r["open_days"])
        k = max([x for x in AGES if x <= max(age, 1)])
        ref = g[(g[f"tr{k}"].notna())]
        cur_rows.append({
            "ticker": r["ticker"], "name": names.get(r["ticker"], {}).get("name", r["ticker"]),
            "isin": names.get(r["ticker"], {}).get("isin"), "wkn": names.get(r["ticker"], {}).get("wkn"),
            "gap_datum": r["date"], "richtung_gap": r["dir"],
            "trade": "Short (Gap darunter)" if r["dir"] == "oben" else "Long (Gap darüber)",
            "gap_kante": round(r["level"], 4), "kurs": round(c_last, 4), "offen_tage": age,
            "abstand_pct": round((r["level"] / c_last - 1) * 100, 2), "abstand_atr": round(abs(c_last - r["level"]) / a, 2),
            "aktie_n_gaps": int(st["n"]), "aktie_zu20_pct": st["zu20_alle"], "aktie_zu250_pct": st["zu250_alle"],
            "aktie_zu20_lern": st["zu20_lern"], "aktie_zu20_test": st["zu20_test"],
            "alle_zu20_wenn_offen_seit_k_pct": rate(ref[f"open{k}_fill20"]),
            "volumen_gap_tag": round(r["vol_ratio"], 2) if np.isfinite(r["vol_ratio"]) else None,
            # Einzige Nische mit positiver Erwartung in Lern UND Test (22.12.2026): Gap darüber, normales Volumen,
            # ≥ 20 Tage offen, 1–2 ATR entfernt → 69 % / 68 % Treffer, +0,21 R. Papier-Phase.
            "nische_long": bool(r["dir"] == "unten" and np.isfinite(r["vol_ratio"]) and r["vol_ratio"] < 1.5
                                and age >= 20 and 1 <= abs(c_last - r["level"]) / a <= 2),
        })
    cg = pd.DataFrame(cur_rows)
    if len(cg):
        cg = cg.sort_values(["aktie_zu20_pct", "abstand_atr"], ascending=[False, True])
        cg.to_csv(os.path.join(DATA, "gaps_current.csv"), index=False)
        watch = pd.concat([cg[cg["nische_long"]], cg[~cg["nische_long"] & (cg["aktie_n_gaps"] >= 20) & (cg["abstand_atr"] <= 3)]]).head(30)
        with open(os.path.join(DATA, "gaps_watch.json"), "w", encoding="utf-8") as fh:
            json.dump({"generated": pd.Timestamp.today().strftime("%Y-%m-%d"),
                       "hinweis": "Forschungsliste, noch kein Signal. Siehe data/gap_research.md.",
                       "gaps": json.loads(watch.to_json(orient="records", double_precision=4))}, fh, ensure_ascii=False, indent=1)

    # ---------- Bericht
    L = [f"# Gap-Forschung · {len(g):,} Gaps ≥ {MIN_GAP*100:.0f} % · {g['ticker'].nunique()} Aktien · {YEARS} Jahre", "",
         f"Lernzeitraum bis {test_from}, Test danach. Kurse dividendenbereinigt. Trade-Sicht: Einstieg Schluss Tag k, "
         f"Ziel Gap-Kante, Stop {STOP_ATR:.0f} ATR, {TRADE_H} Tage. „Erwartung R“: Treffer × CRV − Rest × 0,75 (grobe Näherung).", "",
         "## 1. Schließquoten gesamt", "", summary(g).to_markdown(), "",
         "Nach Richtung:", "", summary(g, "dir").to_markdown(), "",
         "Nach Größe:", "", summary(g, "groesse").to_markdown(), "",
         "Nach Volumen am Gap-Tag:", "", summary(g, "volumen").to_markdown(), "",
         "Mit/gegen den Trend (EMA 200):", "", summary(g, "trend").to_markdown(), "",
         "Nach Jahr:", "", summary(g, "jahr").to_markdown(), "",
         "## 2./3. Offene Gaps als Trade (alle, Testzeitraum)", "", tt_all.to_markdown(), "",
         "## 4. Je Aktie: hält die Vergangenheit?", "",
         f"Aktien mit ≥ 20 Gaps im Lern- und ≥ 8 im Testzeitraum: {len(ok)}. "
         f"Rangkorrelation Lern→Test: Schließquote 20 T {corr20:.2f}, 250 T {corr250:.2f} (0 = kein Zusammenhang, 1 = perfekt).", "",
         "Fünftel nach Schließquote 20 T im Lernzeitraum:", "", quint.to_markdown(), "",
         "Trade-Sicht im Testzeitraum, nur Aktien aus dem obersten Fünftel:", "", tt_top.to_markdown(), "",
         f"„Fast-100-%-Aktien“ (≥ 20 Gaps, ≥ 95 % in 250 T geschlossen, Lernzeitraum): {len(near100)}", ""]
    if len(near100):
        L += [near100.sort_values("zu250_lern", ascending=False)
              [["n_lern", "zu20_lern", "zu250_lern", "n_test", "zu20_test", "zu250_test", "trade5_test"]].head(40).to_markdown(), "",
              "Deren Test-Gaps als Trade:", "", tt_n100.to_markdown() if len(tt_n100) else "–", ""]
    # ---------- 6. Nischen: Richtung × Volumen × Abstand, Lern vs. Test (Erwartung mit Verlust = 1 R)
    def ev(x, k):
        x = x[x[f"tr{k}"].notna()]
        if len(x) < 80:
            return None
        w = x[f"tr{k}"] == 1
        return len(x), round(w.mean() * 100, 1), round(x[f"crv{k}"].median(), 2), round((w * x[f"crv{k}"]).mean() - (~w).mean(), 2)
    nrows = []
    for k in (1, 5, 20):
        for d in ("oben", "unten"):
            for vb in g["volumen"].cat.categories:
                for lo, hi in ((0, 0.5), (0.5, 1), (1, 2)):
                    sub = g[(g["dir"] == d) & (g["volumen"] == vb) & (g[f"crv{k}"] >= lo) & (g[f"crv{k}"] < hi)]
                    a, b = ev(sub[sub["period"] == "lern"], k), ev(sub[sub["period"] == "test"], k)
                    if a and b:
                        nrows.append((k, "Short" if d == "oben" else "Long", vb, f"{lo}–{hi}", *a, *b))
    nich = pd.DataFrame(nrows, columns=["offen seit", "Trade", "Volumen Gap-Tag", "CRV", "n Lern", "Treffer Lern %",
                                        "CRV Lern", "Erwartung R Lern", "n Test", "Treffer Test %", "CRV Test", "Erwartung R Test"])
    L += ["## 6. Nischen (Treffer = Gap zu vor Stop 2 ATR in 15 T; Erwartung = Treffer × CRV − Fehlschläge × 1 R)", "",
          nich.sort_values("Erwartung R Lern", ascending=False).to_markdown(index=False), ""]
    L += ["Höchste Schließquoten 20 T gesamt (≥ 40 Gaps):", "",
          ps[ps["n"] >= 40].sort_values("zu20_alle", ascending=False).head(30).to_markdown(), "",
          "## 5. Aktuell offene Gaps (nächste zuerst, Aktien mit hoher Quote oben)", "",
          cg.head(40).to_markdown(index=False) if len(cg) else "keine", "",
          "Davon in der Long-Nische (Gap darüber, normales Volumen, ≥ 20 T offen, 1–2 ATR):", "",
          cg[cg["nische_long"]].to_markdown(index=False) if len(cg) and cg["nische_long"].any() else "keine", ""]
    with open(os.path.join(DATA, "gap_research.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L[:60]))

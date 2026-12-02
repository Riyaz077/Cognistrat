"""CogniStrat decision-intelligence engine: ingestion, modelling, simulation, advisor."""
import json
import re
import warnings

import numpy as np
import pandas as pd


# ------------------------------------------------------------------ ingestion
def _to_numeric(s: pd.Series) -> pd.Series:
    if s.dtype == object:
        t = s.astype(str).str.replace(r"[\$€£₹,\s]", "", regex=True).str.rstrip("%")
        n = pd.to_numeric(t, errors="coerce")
        if s.notna().sum() and n.notna().sum() / s.notna().sum() > 0.8:
            return n
    return s


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(how="all").dropna(axis=1, how="all").copy()
    df.columns = [str(c).strip() for c in df.columns]
    for c in df.columns:
        df[c] = _to_numeric(df[c])
        if df[c].dtype == object and df[c].astype(str).str.contains(r"\d").mean() > 0.8:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                p = pd.to_datetime(df[c], errors="coerce")
            if p.notna().mean() > 0.8:
                df[c] = p
    return df.reset_index(drop=True)


def load_file(f) -> pd.DataFrame:
    name = f.name.lower()
    if name.endswith((".xlsx", ".xls", ".xlsm", ".ods")):
        df = pd.read_excel(f)
    elif name.endswith(".json"):
        raw = json.load(f)
        if isinstance(raw, dict):
            raw = next((v for v in raw.values() if isinstance(v, list)), [raw])
        df = pd.json_normalize(raw)
    elif name.endswith(".parquet"):
        df = pd.read_parquet(f)
    else:  # csv / tsv / txt: auto-detect delimiter
        df = pd.read_csv(f, sep=None, engine="python")
    return clean(df)


def sample_data() -> pd.DataFrame:
    rng = np.random.default_rng(7)
    rows = []
    for ri, reg in enumerate(["North America", "Europe", "APAC"]):
        for m in range(24):
            mk = 40 + ri * 8 + rng.random() * 30 + m * 0.8
            pr = 95 + rng.random() * 14 - ri * 3
            nm = 1 + m // 8
            hc = 30 + ri * 6 + m * 0.5 + rng.random() * 4
            sp = 8 + rng.random() * 5
            ds = rng.random() * 12
            rev = (250 + mk * 5.2 - pr * 1.4 + nm * 38 + hc * 2.1 - ds * 3.2
                   + ri * 40 + m * 2.2 + (rng.random() - 0.5) * 40)
            cost = mk * 2 + hc * 3.1 + sp * 4
            rows.append(dict(Month=pd.Timestamp(2023, 1, 1) + pd.DateOffset(months=m), Region=reg,
                             Marketing_Spend=round(mk, 1), Avg_Price=round(pr, 1),
                             Discount_Pct=round(ds, 1), Markets_Active=nm, Headcount=round(hc),
                             Support_Cost=round(sp, 1), Revenue=round(rev, 1), Profit=round(rev - cost, 1)))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ profiling
def numeric_cols(df):
    return [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c]) and not pd.api.types.is_bool_dtype(df[c])]


def date_col(df):
    return next((c for c in df.columns if pd.api.types.is_datetime64_any_dtype(df[c])), None)


def cat_cols(df):
    return [c for c in df.columns if c not in numeric_cols(df) and c != date_col(df) and 1 < df[c].nunique() <= 30]


def profile(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for c in df.columns:
        t = "Numeric" if c in numeric_cols(df) else "Date" if pd.api.types.is_datetime64_any_dtype(df[c]) else "Category"
        s = df[c]
        rows.append({"Column": c, "Type": t, "Unique": s.nunique(), "Missing": int(s.isna().sum()),
                     "Min": s.min() if t == "Numeric" else None, "Mean": s.mean() if t == "Numeric" else None,
                     "Max": s.max() if t == "Numeric" else None})
    return pd.DataFrame(rows)


def trend(df, target):
    dc = date_col(df)
    if not dc:
        return None
    t = df[[dc, target]].dropna().set_index(dc)[target].resample("MS").mean().dropna()
    return t if len(t) > 2 else None


def segments(df, target, col=None):
    out = []
    for c in ([col] if col else cat_cols(df)):
        g = df.groupby(c)[target].mean()
        out += [{"col": c, "key": str(k), "value": float(v)} for k, v in g.items()]
    return sorted(out, key=lambda x: -x["value"])


def top_correlations(df, k=8):
    n = numeric_cols(df)
    if len(n) < 2:
        return pd.DataFrame()
    c = df[n].corr()
    pairs = [(a, b, c.loc[a, b]) for i, a in enumerate(n) for b in n[i + 1:] if pd.notna(c.loc[a, b])]
    pairs.sort(key=lambda x: -abs(x[2]))
    return pd.DataFrame([{"Pair": f"{a} ↔ {b}", "Correlation": round(r, 3),
                          "Strength": "Strong" if abs(r) > .7 else "Moderate" if abs(r) > .4 else "Weak"}
                         for a, b, r in pairs[:k]])


# ------------------------------------------------------------------ model
def fit(df: pd.DataFrame, target: str):
    y = df[target]
    cs = []
    for c in numeric_cols(df):
        if c == target or df[c].std() == 0:
            continue
        r = df[c].corr(y)
        if pd.notna(r) and abs(r) < 0.98:
            cs.append((c, r))
    cs = sorted(cs, key=lambda x: -abs(x[1]))[:6]
    if not cs:
        return None
    names = [c for c, _ in cs]
    d = df[[target] + names].dropna()
    if len(d) < 10:
        return None
    X = d[names]
    mu, sg = X.mean(), X.std(ddof=0)
    Z = ((X - mu) / sg).values
    ym, ys = d[target].mean(), d[target].std(ddof=0) or 1.0
    yz = ((d[target] - ym) / ys).values
    n = len(d)
    b = np.linalg.solve(Z.T @ Z / n + 0.05 * np.eye(Z.shape[1]), Z.T @ yz / n)  # ridge
    resid = d[target].values - (ym + ys * (Z @ b))
    r2 = max(0.0, 1 - (resid ** 2).sum() / ((d[target] - ym) ** 2).sum())
    drivers = [dict(name=c, r=float(r), mean=float(mu[c]), beta=float(b[i] * ys / sg[c])) for i, (c, r) in enumerate(cs)]
    return dict(target=target, ym=float(ym), n=n, r2=float(r2), rmse=float(np.sqrt((resid ** 2).mean())), drivers=drivers)


def impact(d, pct):  # effect on KPI of a pct change in one driver
    return d["beta"] * d["mean"] * pct / 100


def default_scenarios(m):
    out = []
    for name, k, nd in [("A · Conservative", .35, 1), ("B · Balanced", .7, 3), ("C · Aggressive", 1.3, 3)]:
        c = {d["name"]: 0 for d in m["drivers"]}
        for d in m["drivers"][:nd]:
            c[d["name"]] = int(np.sign(d["beta"]) * (round(12 * k / 5) * 5 or 5))
        out.append({"name": name, "c": c})
    return out


def evaluate(m, scens, w):
    res = []
    for s in scens:
        delta = sum(impact(d, s["c"].get(d["name"], 0)) for d in m["drivers"])
        eff = sum(abs(v) for v in s["c"].values())
        risk = min(100.0, (1 - m["r2"]) * 50 + eff * .55)
        band = m["rmse"] / np.sqrt(m["n"]) * 1.96 * (1 + eff / 100)
        res.append(dict(name=s["name"], c=s["c"], delta=delta, pred=m["ym"] + delta,
                        pct=delta / abs(m["ym"]) * 100, eff=eff, risk=risk, band=band))
    mx = max(abs(r["delta"]) for r in res) or 1
    for r in res:
        r["score"] = w[0] * r["delta"] / mx - w[1] * r["risk"] / 100 - w[2] * min(r["eff"] / 150, 1)
    order = sorted(res, key=lambda r: -r["score"])
    for r in res:
        r["rank"] = order.index(r) + 1
    return res


def plan_text(c):
    return ", ".join(f"{k.replace('_', ' ')} {v:+d}%" for k, v in c.items() if v) or "No change"


# ------------------------------------------------------------------ narrative
def analysis(df, m, target):
    L, R = [], []
    if m:
        top = max(m["drivers"], key=lambda d: abs(d["beta"] * d["mean"]))
        e = impact(top, 10)
        L.append(f"**{top['name']}** is the most influential lever: a 10% change shifts {target} by about {e:,.1f} ({e / m['ym'] * 100:.1f}%).")
        L.append(f"The driver model explains **{m['r2'] * 100:.0f}%** of variation in {target}, so forecasts carry {'strong' if m['r2'] > .7 else 'moderate'} confidence.")
        for d in m["drivers"]:
            if d["r"] < -.3:
                R.append(f"⚠️ **{d['name']}** is negatively linked to {target} (r={d['r']:.2f}). Review before scaling it.")
        for d in [x for x in m["drivers"] if x["r"] > .5][:2]:
            R.append(f"✅ Opportunity: raising **{d['name']}** correlates with higher {target} (r={d['r']:.2f}).")
    t = trend(df, target)
    if t is not None:
        h = len(t) // 2
        g = (t.iloc[h:].mean() - t.iloc[:h].mean()) / abs(t.iloc[:h].mean()) * 100
        L.append(f"{target} {'grew' if g >= 0 else 'declined'} **{abs(g):.1f}%** comparing the second half of the period to the first.")
    s = segments(df, target)
    if s:
        L.append(f"Top segment: **{s[0]['key']}** ({s[0]['col']}) averages {s[0]['value']:,.1f} {target}.")
    bad = [c for c in df.columns if df[c].isna().mean() > .05]
    if bad:
        R.append(f"🧹 Data quality: {len(bad)} column(s) have over 5% missing values ({', '.join(bad[:3])}).")
    y = df[target].dropna()
    z = int(((y - y.mean()).abs() > 3 * y.std()).sum())
    if z:
        R.append(f"⚠️ {z} extreme outlier(s) in {target} may distort averages.")
    return L, R or ["✅ No critical data risks detected."]


# ------------------------------------------------------------------ advisor
def answer(q, df, m, target, weights):
    l = q.lower()
    cols = sorted([c for c in df.columns if c.lower() in l or c.lower().replace("_", " ") in l], key=len, reverse=True)
    c = cols[0] if cols else None
    w = re.search(r"(increase|raise|boost|grow|cut|reduce|decrease|lower|drop)[^%\d]*?(\d+(?:\.\d+)?)\s*%", l)
    if m and (("what if" in l) or w) and c in [d["name"] for d in m["drivers"]]:
        p = float(w.group(2)) * (-1 if re.search(r"cut|reduce|decrease|lower|drop", w.group(1)) else 1) if w else 10.0
        d = next(x for x in m["drivers"] if x["name"] == c)
        e = impact(d, p)
        return (f"If **{c}** changes by {p:g}%, predicted {target} moves by **{e:+,.1f} ({e / m['ym'] * 100:+.1f}%)** "
                f"from {m['ym']:,.1f}, holding other levers constant. Model confidence: {m['r2'] * 100:.0f}% R². "
                "Use the Simulation Workspace to combine several moves.")
    if m and re.search(r"recommend|strategy|should we|best strategy", l):
        o = min(evaluate(m, default_scenarios(m), weights), key=lambda r: r["rank"])
        return (f"Under default scenarios and your objective weights, **{o['name']}** ranks first: predicted {target} "
                f"{o['pred']:,.1f} ({o['pct']:+.1f}%), risk {o['risk']:.0f}/100. Moves: {plan_text(o['c'])}. Validate it in the Simulation Workspace.")
    if m and re.search(r"driver|influenc|affect|impact|why|factor", l):
        ds = sorted(m["drivers"], key=lambda d: -abs(d["beta"] * d["mean"]))
        return f"Drivers of **{target}**, by impact of a +10% change:\n\n" + "\n".join(f"- {d['name']}: {impact(d, 10):+,.2f}" for d in ds)
    if re.search(r"trend|growth|over time|season", l):
        t = trend(df, target)
        if t is None:
            return "No date column was detected, so I cannot compute a time trend."
        return (f"{target} moved from {t.iloc[0]:,.1f} ({t.index[0]:%Y-%m}) to {t.iloc[-1]:,.1f} ({t.index[-1]:%Y-%m}), "
                f"a {(t.iloc[-1] - t.iloc[0]) / abs(t.iloc[0]) * 100:.1f}% change. Peak: {t.idxmax():%Y-%m} at {t.max():,.1f}.")
    if re.search(r"outlier|anomal|unusual", l):
        y = df[target].dropna()
        n = int(((y - y.mean()).abs() > 3 * y.std()).sum())
        return f"{n} value(s) in {target} lie beyond 3 standard deviations. Investigate before relying on averages." if n else f"No extreme outliers in {target}."
    if re.search(r"segment|region|categor|group|top|which", l):
        s = segments(df, target, c if c in cat_cols(df) else None)
        if not s:
            return "No categorical columns found."
        return f"Average {target} by segment:\n\n" + "\n".join(f"- {x['key']}: {x['value']:,.1f}" for x in s[:6]) + f"\n\nGap between best and worst: {s[0]['value'] - s[-1]['value']:,.1f}."
    if re.search(r"missing|quality|clean|null", l):
        ms = df.isna().sum()
        ms = ms[ms > 0]
        return "Missing values: " + ", ".join(f"{k} ({v})" for k, v in ms.items()) if len(ms) else "No missing values. The dataset is complete."
    if c in numeric_cols(df):
        s = df[c]
        txt = f"**{c}**: mean {s.mean():,.2f}, total {s.sum():,.2f}, min {s.min():,.2f}, max {s.max():,.2f}, std {s.std():,.2f}."
        return txt + (f" Correlation with {target}: {s.corr(df[target]):.2f}." if c != target else "")
    ex = m["drivers"][0]["name"] if m else "a column"
    return f"I can help with drivers, trends, segments, outliers, data quality, column stats, recommendations and what-if moves, for example “What if we increase {ex} by 20%?”"

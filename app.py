"""CogniStrat: Cognitive Decision Intelligence Framework (Streamlit)."""
import datetime as dt
import json
import pathlib

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

import engine as E

st.set_page_config(page_title="CogniStrat · Decision Intelligence", page_icon="🧭",
                   layout="wide", initial_sidebar_state="collapsed")
LOG = pathlib.Path("data/decision_log.json")
ACC, ACC2, OK, BAD = "#4f46e5", "#0ea5e9", "#059669", "#dc2626"

st.markdown("""<style>
[data-testid=stSidebar],[data-testid=collapsedControl],header[data-testid=stHeader],[data-testid=stToolbar]{display:none!important}
.block-container{padding-top:1.1rem;max-width:1280px}
.st-key-navbar{background:#fff;border:1px solid #dde3ee;border-radius:18px;padding:10px 18px;box-shadow:0 6px 24px rgba(30,40,90,.07);margin-bottom:10px}
.topbar{display:flex;align-items:center;gap:12px}
.logo{width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#4f46e5,#0ea5e9);color:#fff;display:grid;place-items:center;font-size:20px;flex:none}
.brand{font-weight:800;font-size:22px;letter-spacing:-.5px;line-height:1}
.brand small{display:block;font-size:10.5px;font-weight:600;color:#5b6579;letter-spacing:1px;text-transform:uppercase;margin-top:3px}
.dspill{display:inline-block;margin-left:6px;padding:3px 10px;border-radius:99px;background:#eef1ff;color:#4f46e5;font-size:12px;font-weight:600;max-width:190px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;vertical-align:middle}
[data-testid=stFileUploaderDropzone]{padding:6px 10px;min-height:0;border:1.5px dashed #b9c3ee;background:#f7f8ff;border-radius:12px;align-items:center}
[data-testid=stFileUploaderDropzoneInstructions],[data-testid=stFileUploaderFile],[data-testid=stFileUploaderDeleteBtn]{display:none}
[data-testid=stFileUploaderDropzone] button{font-size:0;background:linear-gradient(135deg,#4f46e5,#0ea5e9);border:0;border-radius:10px;padding:8px 16px;width:100%}
[data-testid=stFileUploaderDropzone] button::after{content:"⬆  Upload dataset";font-size:14px;font-weight:600;color:#fff}
.hero{text-align:center;padding:46px 10px 20px}.hero h1{font-size:42px;letter-spacing:-1px;margin-bottom:6px}
.hero p{color:#5b6579;max-width:660px;margin:auto}
.feat{background:#fff;border:1px solid #dde3ee;border-radius:14px;padding:16px;height:100%}
.kpi{background:#fff;border:1px solid #dde3ee;border-radius:14px;padding:14px 16px}
.kpi span{font-size:11.5px;color:#5b6579;text-transform:uppercase;letter-spacing:.6px}.kpi b{display:block;font-size:25px;letter-spacing:-.5px}
.scen{background:#fff;border:1px solid #dde3ee;border-radius:16px;padding:16px}.scen.top{border:2px solid #4f46e5}
.scen b.big{font-size:26px;display:block}
.up{color:#059669;font-weight:600}.dn{color:#dc2626;font-weight:600}
.stTabs [data-baseweb=tab-list]{gap:6px;border-bottom:1px solid #dde3ee}
.stTabs [data-baseweb=tab]{font-weight:600;padding:10px 16px}
.pfoot{position:relative;overflow:hidden;margin-top:56px;border-radius:22px;padding:38px 40px 16px;color:#cdd5ea;background:radial-gradient(900px 300px at 85% -10%,rgba(14,165,233,.28),transparent 60%),radial-gradient(700px 300px at 0% 110%,rgba(79,70,229,.35),transparent 60%),linear-gradient(135deg,#0b1020,#151d38)}
.pfoot .grid{display:grid;grid-template-columns:1.6fr 1fr 1fr 1.2fr;gap:30px}
.pfoot h4{color:#fff;font-size:12px;letter-spacing:1.2px;text-transform:uppercase;margin:0 0 12px}
.pfoot .fb{display:flex;align-items:center;gap:10px;color:#fff;font-weight:800;font-size:20px;letter-spacing:-.4px}
.pfoot .fb i{width:34px;height:34px;border-radius:10px;background:linear-gradient(135deg,#4f46e5,#0ea5e9);display:grid;place-items:center;font-style:normal;font-size:16px}
.pfoot p{font-size:13.5px;line-height:1.6;margin:12px 0 0;color:#97a3bf}
.pfoot ul{list-style:none;margin:0;padding:0;font-size:13.5px;line-height:2.1}
.pfoot .tag{display:inline-block;margin:0 6px 8px 0;padding:4px 11px;border-radius:99px;font-size:11.5px;font-weight:600;color:#cfe3ff;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.06)}
.pfoot .bar{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-top:26px;padding-top:16px;border-top:1px solid rgba(255,255,255,.12);font-size:13px;color:#97a3bf}
.pfoot .bar b{color:#fff;background:linear-gradient(90deg,#a5b4fc,#7dd3fc);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
@media(max-width:800px){.pfoot .grid{grid-template-columns:1fr 1fr}.pfoot{padding:28px 22px 14px}}
</style>""", unsafe_allow_html=True)


def footer():
    yr = dt.date.today().year
    st.markdown(
        '<div class="pfoot"><div class="grid">'
        '<div><div class="fb"><i>◆</i>CogniStrat</div>'
        '<p>Cognitive decision intelligence for modern business strategy. Turn raw data into predicted outcomes, '
        'quantified trade-offs and defensible decisions.</p></div>'
        '<div><h4>Platform</h4><ul><li>Executive overview</li><li>Insights engine</li><li>Simulation workspace</li><li>Decision tracker</li></ul></div>'
        '<div><h4>Capabilities</h4><ul><li>Predictive driver model</li><li>What-if scenarios</li><li>Multi-objective ranking</li><li>AI strategy advisor</li></ul></div>'
        '<div><h4>Built with</h4><span class="tag">Python</span><span class="tag">Streamlit</span><span class="tag">Pandas</span>'
        '<span class="tag">NumPy</span><span class="tag">Plotly</span></div></div>'
        f'<div class="bar"><span>© {yr} CogniStrat · Cognitive Decision Intelligence Framework</span>'
        '<span>Designed and Developed by <b>Mohamed Riyaz S</b></span></div></div>', unsafe_allow_html=True)


def kpi(label, value):
    return f'<div class="kpi"><span>{label}</span><b>{value}</b></div>'


@st.cache_data(show_spinner=False)
def cached_fit(df, target):
    return E.fit(df, target)


def load_log():
    try:
        return json.loads(LOG.read_text())
    except Exception:
        return []


def save_log(rows):
    try:
        LOG.parent.mkdir(exist_ok=True)
        LOG.write_text(json.dumps(rows, indent=2, default=str))
    except Exception:
        pass


# ------------------------------------------------------------------ premium top navbar
ss = st.session_state
with st.container(key="navbar"):
    c1, c2, c3, c4 = st.columns([2.6, 1.7, 1.1, 1.7], vertical_alignment="center")
    brand = c1.empty()
    up = c2.file_uploader("Upload dataset", label_visibility="collapsed",
                          type=["csv", "tsv", "txt", "json", "xlsx", "xls", "xlsm", "ods", "parquet"])
    if c3.button("Load sample", use_container_width=True):
        ss.df, ss.name = E.sample_data(), "sample_business_data.csv"
    if up is not None and ss.get("sig") != (up.name, up.size):
        try:
            ss.df, ss.name, ss.sig = E.load_file(up), up.name, (up.name, up.size)
        except Exception as e:
            st.error(f"Could not read that file: {e}")
    df = ss.get("df")
    nums = E.numeric_cols(df) if df is not None else []
    if nums:
        if ss.get("target") not in nums:
            ss.target = next((c for c in nums if any(k in c.lower() for k in ["revenue", "sales", "profit", "income", "amount", "total"])), nums[-1])
        target = c4.selectbox("Target KPI", nums, key="target")
    else:
        c4.caption("Target KPI appears after upload")
pill = f'<span class="dspill">📄 {ss.name}</span>' if df is not None else ""
brand.markdown('<div class="topbar"><div class="logo">◆</div><div class="brand">CogniStrat'
               f'<small>Decision Intelligence</small></div>{pill}</div>', unsafe_allow_html=True)

TABS = ["Overview", "Insights", "Simulation Workspace", "AI Strategy Advisor", "Decision Tracker"]
if df is None or not nums:
    tb = st.tabs(TABS)
    with tb[0]:
        if df is not None:
            st.error("No numeric columns found. Predictive analysis needs at least one numeric KPI.")
        st.markdown('<div class="hero"><h1>From raw data to defensible strategy</h1><p>Upload any dataset '
                    '(CSV, Excel, JSON, TSV, Parquet) using the navbar above. CogniStrat profiles it, learns what drives '
                    'your KPIs, simulates combined strategies and ranks them against your objectives.</p></div>',
                    unsafe_allow_html=True)
        for col, (t, d) in zip(st.columns(4), [("Multi-format ingestion", "CSV, TSV, XLSX, JSON, Parquet."),
                                               ("Predictive drivers", "Multivariate model quantifies each lever."),
                                               ("What-if simulation", "Combine several moves and see the joint effect."),
                                               ("Multi-objective ranking", "Balance growth, risk and effort.")]):
            col.markdown(f'<div class="feat"><b>{t}</b><br><span style="color:#5b6579">{d}</span></div>', unsafe_allow_html=True)
    for t in tb[1:]:
        t.info("Upload a dataset or click **Load sample** in the navbar to unlock this section.")
    footer()
    st.stop()

model = cached_fit(df, target)

# reset scenarios when dataset or target changes
sig = (ss.name, target)
if model and ss.get("simsig") != sig:
    ss.simsig = sig
    for i, s in enumerate(E.default_scenarios(model)):
        for k, v in s["c"].items():
            ss[f"s{i}_{k}"] = v

tabs = st.tabs(TABS)

# ------------------------------------------------------------------ Overview
with tabs[0]:
    st.subheader("Executive overview")
    st.caption(f"Dataset: {ss.name}")
    y = df[target].dropna()
    comp = 1 - df.isna().sum().sum() / df.size
    cards = [("Records", f"{len(df):,}"), ("Variables", df.shape[1]), ("Completeness", f"{comp * 100:.1f}%"),
             (f"Avg {target}", f"{y.mean():,.1f}"), (f"Total {target}", f"{y.sum():,.0f}"),
             ("Model fit (R²)", f"{model['r2'] * 100:.0f}%" if model else "–")]
    for col, (l, v) in zip(st.columns(6), cards):
        col.markdown(kpi(l, v), unsafe_allow_html=True)
    L, R = E.analysis(df, model, target)
    a, b = st.columns(2)
    with a.container(border=True):
        st.markdown("**Situation analysis**")
        for x in L:
            st.markdown(f"- {x}")
    with b.container(border=True):
        st.markdown("**Risks & opportunities**")
        for x in R:
            st.markdown(f"- {x}")
    with st.expander("Preview data"):
        st.dataframe(df.head(200), use_container_width=True)

# ------------------------------------------------------------------ Insights
with tabs[1]:
    a, b = st.columns(2)
    if model:
        d = pd.DataFrame([{"Driver": x["name"], "Effect": E.impact(x, 10)} for x in model["drivers"]]).sort_values("Effect")
        fig = px.bar(d, x="Effect", y="Driver", orientation="h", title=f"Driver impact: effect on {target} of a +10% change",
                     color=d["Effect"] > 0, color_discrete_map={True: OK, False: BAD})
        fig.update_layout(showlegend=False, height=340, margin=dict(t=50, b=10))
        a.plotly_chart(fig, use_container_width=True)
    t = E.trend(df, target)
    if t is not None:
        fig = px.area(t.reset_index(), x=t.index.name, y=target, title=f"Trend: average {target} by month")
        fig.update_traces(line_color=ACC)
    else:
        fig = px.histogram(df, x=target, nbins=20, title=f"Distribution of {target}", color_discrete_sequence=[ACC])
    fig.update_layout(height=340, margin=dict(t=50, b=10))
    b.plotly_chart(fig, use_container_width=True)
    a, b = st.columns(2)
    cats = E.cat_cols(df)
    if cats:
        sc = a.selectbox("Segment by", cats)
        s = pd.DataFrame(E.segments(df, target, sc)[:10])
        fig = px.bar(s, x="key", y="value", title=f"Average {target} by {sc}", color_discrete_sequence=[ACC2])
        fig.update_layout(height=320, xaxis_title=None, yaxis_title=target, margin=dict(t=50, b=10))
        a.plotly_chart(fig, use_container_width=True)
    b.markdown("**Strongest correlations**")
    b.dataframe(E.top_correlations(df), use_container_width=True, hide_index=True)
    nc = E.numeric_cols(df)
    if len(nc) > 2:
        fig = px.imshow(df[nc].corr(), text_auto=".2f", color_continuous_scale="RdBu_r", zmin=-1, zmax=1, title="Correlation heatmap")
        fig.update_layout(height=460, margin=dict(t=50, b=10))
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("**Data profile & quality**")
    st.dataframe(E.profile(df), use_container_width=True, hide_index=True)

# ------------------------------------------------------------------ Simulation
with tabs[2]:
    st.subheader("Decision simulation workspace")
    if not model:
        st.warning("Not enough numeric data to build a predictive model for this target.")
    else:
        st.caption(f"Model: {len(model['drivers'])} drivers → {target} · R² {model['r2'] * 100:.0f}% · "
                   f"{model['n']} observations · baseline {model['ym']:,.1f}")
        w1, w2, w3, w4 = st.columns([1, 1, 1, .6], vertical_alignment="bottom")
        wg = w1.slider("Growth weight", 0, 100, 50)
        wr = w2.slider("Low-risk weight", 0, 100, 30)
        we = w3.slider("Low-effort weight", 0, 100, 20)
        if w4.button("Reset scenarios"):
            ss.pop("simsig", None)
            st.rerun()
        names = [s["name"] for s in E.default_scenarios(model)]
        hdr = st.columns([1.4, .8, 1, 1, 1])
        hdr[0].markdown("**Lever**")
        hdr[1].markdown("**Effect**")
        for i, n in enumerate(names):
            hdr[2 + i].markdown(f"**{n}**")
        for d in model["drivers"]:
            r = st.columns([1.4, .8, 1, 1, 1], vertical_alignment="center")
            r[0].markdown(d["name"].replace("_", " "))
            r[1].markdown("↑ lifts" if d["beta"] > 0 else "↓ drags")
            for i in range(3):
                r[2 + i].slider(f"{d['name']}{i}", -50, 50, step=5, key=f"s{i}_{d['name']}", label_visibility="collapsed", format="%d%%")
        scens = [{"name": names[i], "c": {d["name"]: ss.get(f"s{i}_{d['name']}", 0) for d in model["drivers"]}} for i in range(3)]
        res = E.evaluate(model, scens, (wg, wr, we))
        st.divider()
        for col, r in zip(st.columns(3), res):
            cls = "up" if r["delta"] >= 0 else "dn"
            col.markdown(f"""<div class="scen {'top' if r['rank'] == 1 else ''}"><b>{r['name']}</b>
            <span style="float:right">{'🏆 ' if r['rank'] == 1 else ''}Rank #{r['rank']}</span>
            <small style="color:#5b6579;display:block;margin-top:8px">PREDICTED {target.upper()}</small>
            <b class="big">{r['pred']:,.1f}</b><span class="{cls}">{'▲' if r['delta'] >= 0 else '▼'} {abs(r['pct']):.1f}% vs baseline (±{r['band']:,.1f})</span>
            <div style="color:#5b6579;font-size:13px;margin-top:8px">Risk {r['risk']:.0f}/100 · Effort {r['eff']} pts · Score {r['score']:.1f}</div></div>""",
                         unsafe_allow_html=True)
        x = st.columns(2)
        fig = go.Figure(go.Bar(x=["Baseline"] + [r["name"].split(" ")[0] for r in res], y=[model["ym"]] + [r["pred"] for r in res],
                               marker_color=["#97a3bf", ACC, ACC2, OK],
                               error_y=dict(type="data", array=[0] + [r["band"] for r in res])))
        fig.update_layout(title=f"Predicted {target}", height=320, margin=dict(t=50, b=10))
        x[0].plotly_chart(fig, use_container_width=True)
        mx = max(r["pct"] for r in res) or 1
        fig = go.Figure()
        for r in res:
            fig.add_trace(go.Scatterpolar(r=[max(r["pct"], 0) / max(abs(mx), 1) * 100, 100 - r["risk"], 100 - min(r["eff"] / 150, 1) * 100],
                                          theta=["Growth", "Low risk", "Low effort"], fill="toself", name=r["name"]))
        fig.update_layout(title="Trade-off profile", height=320, margin=dict(t=50, b=10), polar=dict(radialaxis=dict(range=[0, 100])))
        x[1].plotly_chart(fig, use_container_width=True)
        best = min(res, key=lambda r: r["rank"])
        if st.button(f"Commit top strategy ({best['name']}) to Decision Tracker", type="primary"):
            lg = load_log()
            lg.insert(0, dict(Date=str(dt.date.today()), Strategy=best["name"], Moves=E.plan_text(best["c"]), KPI=target,
                              Expected=round(best["pred"], 2), Actual=None))
            save_log(lg)
            st.success("Strategy committed. Open the Decision Tracker tab.")

# ------------------------------------------------------------------ Advisor
with tabs[3]:
    st.subheader("AI strategy advisor")
    st.caption("Ask about drivers, trends, segments, outliers or what-if moves.")
    ss.setdefault("msgs", [{"role": "assistant", "content": f"Dataset analysed. I modelled **{target}**. Ask me anything about it."}])
    chips = [f"What drives {target}?", "Summarise the trend", "Any outliers?", "Which segment performs best?", "Recommend a strategy"]
    picked = None
    for col, ch in zip(st.columns(len(chips)), chips):
        if col.button(ch, use_container_width=True):
            picked = ch
    prompt = st.chat_input("e.g. What if we increase Marketing_Spend by 20%?") or picked
    if prompt:
        ss.msgs.append({"role": "user", "content": prompt})
        ss.msgs.append({"role": "assistant", "content": E.answer(prompt, df, model, target, (50, 30, 20))})
    for m in ss.msgs:
        st.chat_message(m["role"]).markdown(m["content"])

# ------------------------------------------------------------------ Tracker
with tabs[4]:
    st.subheader("Decision tracker")
    st.caption("Record committed strategies, then enter actual outcomes to measure forecast accuracy.")
    lg = pd.DataFrame(load_log())
    if lg.empty:
        st.info("No decisions recorded yet. Commit a strategy from the Simulation Workspace.")
    else:
        ed = st.data_editor(lg, use_container_width=True, hide_index=True, disabled=["Date", "Strategy", "Moves", "KPI", "Expected"])
        if st.button("Save outcomes"):
            save_log(ed.where(ed.notna(), None).to_dict("records"))
            st.success("Saved.")
        e = ed.dropna(subset=["Actual"]).copy()
        if not e.empty:
            e["Forecast error %"] = ((e["Actual"] - e["Expected"]) / e["Expected"].abs() * 100).round(1)
            st.dataframe(e[["Date", "Strategy", "Expected", "Actual", "Forecast error %"]], use_container_width=True, hide_index=True)

footer()

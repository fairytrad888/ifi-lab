"""Leadership read: how each theme has been earning its strength, how that compares with its own past, and how much of it macro explains.
A reading aid for review, not a score: nothing here ranks themes for buying and no trait has a pass mark. Paper research only.
  read(X, M, day) -> table, one row per theme, for the session `day`
  lines(table, previous) -> markdown for the board"""
import numpy as np, pandas as pd
from ifi.indicators import trend
MACRO = {"CL=F": "oil", "^TNX": "yields", "DX-Y.NYB": "dollar", "SMH": "chips"}


def read(X, members, names, day):
    C, V = X["Close"].astype(float), X["Volume"].astype(float); ix = C["SPY"].loc[:day].dropna().index; C, V = C.loc[ix].ffill(limit=3), V.loc[ix]; spy = C["SPY"]; m = spy.pct_change()
    mac = pd.DataFrame({n: (C[k].diff() if k == "^TNX" else C[k].pct_change()) for k, n in MACRO.items() if k in C}).fillna(0); every = [s for s in sorted({s for v in members.values() for s in v}) if s in C]; tot = (C[every] * V[every]).sum(axis=1); rows = []
    for c, mem in members.items():
        mem = [s for s in mem if s in C]; q = C[mem].pct_change(fill_method=None).clip(-.5, .5); n = q.notna().sum(axis=1); e = (q.mean(axis=1) - m).where(n >= min(4, len(mem)))
        e = e.loc[e.first_valid_index():]; ra = (1 + e.fillna(0)).cumprod(); sd = e.rolling(120, min_periods=60).std(); mm = m.reindex(e.index); u20 = sd * 20 ** .5
        w = ra.resample("W-FRI").last(); f = pd.DataFrame(dict(open=w.shift().fillna(w), close=w)); f["high"], f["low"], f["volume"] = f.max(axis=1), f[["open", "close"]].min(axis=1), 1.; t = trend(f[["open", "high", "low", "close", "volume"]]); ab = (w > t.line).values[::-1]
        own = (1 + q.sub(m, axis=0).fillna(0)).cumprod().where(q.notna()); br = 100 * (own > own.rolling(50).mean()).where(own.notna()).mean(axis=1); g = q.sub(m, axis=0).iloc[-20:].sum().sort_values(ascending=False)
        d = (C[mem] * V[mem]).sum(axis=1).reindex(e.index); tt = tot.reindex(e.index); att = (d.rolling(10).sum() / tt.rolling(10).sum()) / (d.rolling(60).sum() / tt.rolling(60).sum()); z20 = e.rolling(20).sum() / u20
        # what oil, yields, the dollar and chips explain of the move against SPY (fitted on the 120 sessions before the last 5)
        A = pd.concat([mm.rename("spy"), mac.reindex(e.index)], axis=1).fillna(0); y = e.fillna(0); a, b = A.iloc[-125:-5].values, y.iloc[-125:-5].values; k = np.linalg.lstsq(np.c_[a, np.ones(len(a))], b, rcond=None)[0]; res = y.iloc[-125:].values - A.iloc[-125:].values @ k[:-1]; rs = res[:-5].std()
        L = {}
        for x in mac:
            o = mac[x].reindex(e.index).iloc[-40:].values; s = mm.iloc[-40:].values; r1, r2 = (v - np.polyval(np.polyfit(s, v, 1), s) for v in (y.iloc[-40:].values, o)); L[x] = np.corrcoef(r1, r2)[0, 1] if r2.std() > 0 else np.nan
        rows.append(dict(code=c, name=names[c], weeks_above=int(np.argmin(ab)) if not ab.all() else len(ab), count=int(t["count"].iloc[-1] * t.count_dir.iloc[-1]), from_line=100 * (w.iloc[-1] / t.line.iloc[-1] - 1), from_high=100 * (ra.iloc[-1] / ra.iloc[-120:].max() - 1),
                         down_days=(e.where(mm < 0, 0).rolling(20).sum() / u20).iloc[-1], up_days=(e.where(mm >= 0, 0).rolling(20).sum() / u20).iloc[-1], breadth=br.iloc[-1], breadth_10=br.iloc[-11], pace=z20.iloc[-1], pace_past=100 * (z20.iloc[-252:] <= z20.iloc[-1]).mean(),
                         volume_past=100 * (att.iloc[-252:] <= att.iloc[-1]).mean(), day_vs_spy=100 * e.iloc[-1], week_vs_spy=100 * y.iloc[-5:].sum(), own_week=res[-5:].sum() / (rs * 5 ** .5), own_day=res[-1] / rs, top=g.index[0], top_share=g.iloc[0] / g.abs().sum() if g.abs().sum() else np.nan, **{f"m_{x}": v for x, v in L.items()}))
    T = pd.DataFrame(rows); up, dn = T.up_days, T.down_days
    T["earns"] = np.select([(up >= .25) & (dn >= .25), (dn >= .4) & (up <= -.4), (up >= .4) & (dn <= -.4), (up <= -.25) & (dn <= -.25)], ["on both", "mostly when SPY falls", "mostly when SPY rises", "on neither"], "mixed"); return T


def lines(T, prev=None):
    s = lambda r: ", ".join(f"{x[2:]} {getattr(r, x):+.1f}" for x in T if x.startswith("m_") and abs(getattr(r, x)) >= .35) or "none clear"; P = prev.set_index("code") if prev is not None else None
    H = ["| Theme | Weeks above weekly trend | Weekly count | From trend / from high | Gains against SPY come | Breadth now (10 sessions ago) | 20-session pace against own year | Volume share against own year | Week vs SPY | Of that, own move | Macro link |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    row = lambda r: f"| {r.name_} | {r.weeks_above} | {r.count:+d} | {r.from_line:+.0f}% / {r.from_high:+.0f}% | {r.earns} | {r.breadth:.0f}% ({r.breadth_10:.0f}%) | {r.pace_past:.0f} | {r.volume_past:.0f} | {r.week_vs_spy:+.1f}% | {r.own_week:+.1f} | {s(r)} |"
    q = T.rename(columns={"name": "name_"}); up = q.weeks_above >= 3; near = q.from_high >= -8; gain = q.breadth - q.breadth_10
    G = {"Leading: strong when SPY falls and when it rises": q[(q.weeks_above >= 1) & (q.earns == "on both")], "Quietly holding: above trend, near its high, broad, without a fast run": q[up & near & (q.breadth >= 60) & (q.pace_past < 90) & (q.earns != "on both")],
         "Rebuilding: more of its stocks turning up, not yet a proven leader": q[(gain >= 15) & (q.earns != "on both") & (q.from_line > -8)], "Shelter: gains only when SPY falls, usually given back in a rebound": q[(q.earns == "mostly when SPY falls")], "Riding rebounds: gains only when SPY rises, untested in a drop": q[(q.earns == "mostly when SPY rises") & (q.pace > 0)]}
    L = ["", "## Leadership read", "Grouped to speed up review. The groups are not scores or buy lists, and a theme can sit in more than one.", "", "Own move: how far the last 5 sessions went beyond what SPY, oil, yields, the dollar and chips explain. Beyond +/-2 is unusual. Macro link: last 40 sessions with SPY removed; about 0.3 is noise."]
    for h, g in G.items(): L += ["", f"**{h}**", "", *(H + [row(r) for r in g.sort_values("pace", ascending=False).itertuples()] if len(g) else ["none"])]
    o = q[q.own_day.abs() >= 2].sort_values("own_day", ascending=False); L += ["", "**Moved today beyond what macro explains:** " + ("; ".join(f"{r.name_} {r.day_vs_spy:+.1f}% vs SPY ({r.own_day:+.1f})" for r in o.itertuples()) or "none")]
    if P is not None:
        z = q[[c in P.index for c in q.code]]; k = [f"{r.name_}: gains came {P.earns[r.code]}, now {r.earns}" for r in z.itertuples() if P.earns[r.code] != r.earns and "mixed" not in (P.earns[r.code], r.earns)] + [f"{r.name_}: {'back above' if r.weeks_above else 'fell below'} its weekly trend" for r in z.itertuples() if (P.weeks_above[r.code] > 0) != (r.weeks_above > 0)]
        L += ["", "**Changed since the last board:** " + ("; ".join(k) or "none")]
    return L

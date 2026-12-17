"""Rebuild chart images and table snippets from data/*.csv. Run: python scripts/make_charts.py"""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BG, FG, AC, GR = "#0b0c10", "#e6e6ea", "#c6f24e", "#2a2c35"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": FG, "axes.labelcolor": FG,
    "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": GR})

def hbar(df, label, value, out, xlabel, w=9, h=3.6, fs=12, pct=False):
    d = df.sort_values(value)
    fig, ax = plt.subplots(figsize=(w, h), dpi=160); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.barh(d[label], d[value], color=AC, height=.62)
    for y, v in enumerate(d[value]):
        ax.text(v + d[value].max()*.015, y, f"{v:g}{'%' if pct else ''}", va="center", fontsize=fs, color=FG)
    ax.set_xlabel(xlabel, fontsize=fs); ax.tick_params(labelsize=fs)
    ax.xaxis.grid(True, color=GR, lw=.8); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.set_xlim(0, d[value].max()*1.12)
    fig.tight_layout(); fig.savefig(out, facecolor=BG); plt.close(fig)

def md(df, cols, names, out):
    lines = ["| " + " | ".join(names) + " |", "|" + "|".join("---" for _ in names) + "|"]
    for _, r in df.iterrows(): lines.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    open(out, "w").write("\n".join(lines) + "\n")

f = pd.read_csv("data/mart_funnel.csv")
hbar(f.iloc[::-1] if False else f, "step", "pct_of_sessions", "images/chart-funnel.png", "% of all sessions", pct=True)
hbar(f, "step", "pct_of_sessions", "images/chart-funnel-slide.png", "% of all sessions", w=10, h=4, fs=15, pct=True)
c = pd.read_csv("data/channels.csv"); hbar(c, "channel", "sessions", "images/chart-channels.png", "Sessions")
p = pd.read_csv("data/pages.csv"); hbar(p, "page_path", "views", "images/chart-pages.png", "Page views", w=9, h=3.2, fs=11)
k = pd.read_csv("data/countries.csv"); hbar(k, "country", "active_users", "images/chart-countries.png", "Active users", h=4)
md(c, ["channel","sessions","engaged_sessions","engagement_rate_pct","avg_engagement_sec","key_events"],
   ["Channel","Sessions","Engaged","Engagement %","Avg engagement (s)","Key events"], "_inc/channels.md")
md(p, ["page_path","views","active_users","avg_engagement_sec"], ["Page","Views","Active users","Avg engagement (s)"], "_inc/pages.md")
b = pd.read_csv("data/browsers.csv")
md(b, ["browser","active_users","new_users","engaged_sessions","engagement_rate_pct"], ["Browser","Active users","New users","Engaged sessions","Engagement %"], "_inc/browsers.md")

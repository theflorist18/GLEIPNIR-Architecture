"""Result figures of the paper from campaigns 6-8 (c68.py): cell means of n = 9 runs with 95 % CI bars.
IEEE double column = 7.0 in, Times New Roman 8 pt, Okabe-Ito colours in a fixed variant order, markers and line
styles as the second encoding, one shared legend above each figure.
  python make_charts.py [e1 e3a scen conf_e3a conf_scen]  ->  figures/<name>.png next to this script
  (or the folder in GLEIPNIR_FIGURES)
"""
import os
import sys

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import NullFormatter, ScalarFormatter  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c68  # noqa: E402

OUT = os.environ.get("GLEIPNIR_FIGURES", os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures"))
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.linewidth": 0.6,
    "lines.linewidth": 1.1, "lines.markersize": 4, "axes.grid": True, "grid.color": "#dddddd",
    "grid.linewidth": 0.5, "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "figure.dpi": 300, "savefig.dpi": 600, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "mathtext.fontset": "stix",
})
PAGE = 7.0
VARIANTS = c68.VARIANTS
ANCH = ["anchoring", "parallel-anchored"]
LABEL = {"standard": "Standard", "anchoring": "Anchoring", "parallel": "Parallel", "parallel-anchored": "Parallel-Anchored"}
STYLE = {
    "standard": dict(color="#0072B2", marker="o", linestyle="-"),
    "anchoring": dict(color="#E69F00", marker="s", linestyle="--"),
    "parallel": dict(color="#009E73", marker="^", linestyle=":"),
    "parallel-anchored": dict(color="#CC79A7", marker="D", linestyle="-."),
}
GUIDE = dict(color="#666666", linestyle="--", linewidth=0.7)
KEPT = {"standard": "Standard, campaigns 7–8"}


def panel_label(ax, s):
    ax.text(0.0, 1.03, s, transform=ax.transAxes, fontsize=8, fontweight="bold", va="bottom", ha="left")


def series(ax, df, k, variants=VARIANTS, xs=None):
    """Cell means with 95 % CI bars; x levels that are not numbers (E1's 'ref') are skipped. A cell with fewer than 9
    values (E3a rounds without a measurable finalized throughput) is drawn without a bar: its campaign means come
    from unequal numbers of rounds."""
    for v in variants:
        c = c68.cells(df[df["variant"] == v], k)
        c = c[c["x"].map(lambda x: isinstance(x, (int, float, np.integer)))]
        if xs is not None:
            c = c[c["x"].isin(xs)]
        c = c.sort_values("x")
        if c.empty:
            continue
        ax.errorbar(c["x"].astype(float), c["mean"], yerr=c["ci"].where(c["n"] >= 9, 0).fillna(0), label=LABEL[v],
                    capsize=1.5,
                    elinewidth=0.6, markerfacecolor="white", markeredgewidth=0.9, **STYLE[v])


def reference(ax, df, k, v):
    """E1's Standard and Parallel reference runs (no batches): a horizontal line at their mean."""
    m = df[(df["variant"] == v) & (df["x"] == "ref")][k].mean()
    ax.axhline(m, color=STYLE[v]["color"], linestyle=(0, (8, 4)), linewidth=0.9, label=f"{LABEL[v]} (reference)")


def without_disturbed(ax, df, exp, k, v):
    """The cell means of one variant without the clock-disturbed runs (c68.CLOCK_DISTURBED), no CI: two campaigns."""
    g = df[(df["variant"] == v) & ~c68.clock_disturbed(exp, df)].groupby("x")[k].mean().sort_index()
    ax.plot(g.index.astype(float), g.values, color=STYLE[v]["color"], linestyle=(0, (1, 1.5)), linewidth=0.9,
            marker=STYLE[v]["marker"], markersize=2.5, label=KEPT[v])


def legend_top(fig, axes, ncol=4, y=1.0):
    seen = {}
    for ax in np.ravel(axes):
        for h, lab in zip(*ax.get_legend_handles_labels()):
            seen.setdefault(lab, h)
    order = [l for l in [*LABEL.values(), *KEPT.values(), "Standard (reference)", "Parallel (reference)", "send rate",
                         "0.9 × send rate"]
             if l in seen]
    fig.legend([seen[l] for l in order], order, loc="lower center", bbox_to_anchor=(0.5, y), ncol=ncol,
               handlelength=2.6, columnspacing=1.2)


def logx(ax, ticks):
    ax.set_xscale("log")
    ax.set_xticks(ticks)
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.xaxis.set_minor_formatter(NullFormatter())


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    fig.savefig(f"{OUT}/{name}.png")
    plt.close(fig)
    print("wrote", f"{OUT}/{name}.png")


def fig_e1():
    d = c68.runs("e1")
    d["totalBytes"] = d["onChainBytesPerEvent"] + d["offChainBytesPerEvent"].fillna(0)
    fig, axes = plt.subplots(2, 2, figsize=(PAGE, 3.4))
    panels = [("onChainBytesPerEvent", "On-chain bytes per event (B)", True),
              ("totalBytes", "On- plus off-chain bytes per event (B)", False),
              ("auditMsPerEvent", "Audit time per event (ms)", True),
              ("finalizationP95S", "Finalization latency p95 (s)", True)]
    for ax, (k, ylab, log), lab in zip(axes.ravel(), panels, "abcd"):
        for v in ("standard", "parallel"):
            reference(ax, d, k, v)
        series(ax, d, k, ANCH)
        logx(ax, [10, 25, 50, 100, 200])
        if log:
            ax.set_yscale("log")
        ax.set_ylabel(ylab)
        panel_label(ax, f"({lab})")
    for ax in axes[1]:
        ax.set_xlabel("Batch size $N$ (events)")
    fig.tight_layout(h_pad=1.2, w_pad=2.0)
    legend_top(fig, axes, ncol=4, y=1.0)
    save(fig, "fig_e1")


def fig_e3a():
    d = c68.runs("e3a")
    rates = sorted(d["x"].unique())
    fig, axes = plt.subplots(1, 3, figsize=(PAGE, 2.25))
    ax = axes[0]
    ax.plot(rates, rates, label="send rate", **GUIDE)
    ax.plot(rates, [0.9 * r for r in rates], label="0.9 × send rate", color="#999999", linestyle=":", linewidth=0.7)
    series(ax, d, "finalizedTps")
    ax.set_yscale("log")
    ax.set_ylabel("Finalized throughput (TPS)")
    series(axes[1], d, "finalizationP95S")
    axes[1].set_yscale("log")
    axes[1].set_ylabel("Finalization latency p95 (s)")
    # submitted events without a ledger record: client failures, plus (anchored) accepted events never finalized
    anch = d["variant"].isin(ANCH)
    d["lostPct"] = d["failureRatePct"]
    d.loc[anch, "lostPct"] = d["failureRatePct"] + (1 - d["failureRatePct"] / 100) * d["notFinalizedPct"].fillna(0)
    series(axes[2], d, "lostPct")
    axes[2].set_ylabel("Not finalized (% of submitted)")
    for ax, lab in zip(axes, "abc"):
        logx(ax, [100, 200, 400, 1000, 2500])
        ax.set_xlabel("Send rate (tx/s)")
        panel_label(ax, f"({lab})")
    fig.tight_layout(w_pad=1.6)
    legend_top(fig, axes, ncol=6, y=1.0)
    save(fig, "fig_e3a")


def fig_scen():
    a, b = c68.runs("e3b"), c68.runs("e3c")
    # Scenario B's 20-case point (5 tx/s per case = 100 tx/s) is E1's baseline cell: N = 50 and the reference runs
    e1 = c68.runs("e1")
    base = e1[(e1["x"] == "ref") | (e1["x"] == 50)].assign(x=20)
    b = pd.concat([b, base], ignore_index=True)
    fig, axes = plt.subplots(2, 3, figsize=(PAGE, 3.9))
    series(axes[0, 0], a, "finalizationP95S")
    without_disturbed(axes[0, 0], a, "e3b", "finalizationP95S", "standard")
    axes[0, 0].set_ylabel("Finalization p95 (s)")
    series(axes[0, 1], a, "auditMsPerEvent")
    axes[0, 1].set_ylabel("Audit time per event (ms)")
    series(axes[0, 2], a, "memMb")
    axes[0, 2].set_ylabel("Memory (MB)")
    cases_b = sorted(b["x"].unique())
    axes[1, 0].plot(cases_b, [5 * c for c in cases_b], label="send rate", **GUIDE)
    series(axes[1, 0], b, "finalizedTps")
    axes[1, 0].set_ylabel("Finalized throughput (TPS)")
    series(axes[1, 1], b, "finalizationP95S")
    axes[1, 1].set_ylabel("Finalization p95 (s)")
    series(axes[1, 2], b, "memMb")
    axes[1, 2].set_ylabel("Memory (MB)")
    for ax in (axes[0, 0], axes[0, 1], axes[1, 1]):
        ax.set_yscale("log")
    for ax in axes[0]:
        ax.set_xticks([5, 10, 20, 30, 40, 50])
        ax.set_xlabel("Cases (100 tx/s in total)")
    for ax in axes[1]:
        ax.set_xticks([10, 30, 50, 100])
        ax.set_xlabel("Cases (5 tx/s per case)")
    for ax, lab in zip(axes.ravel(), "abcdef"):
        panel_label(ax, f"({lab})")
    fig.tight_layout(h_pad=1.4, w_pad=1.6)
    legend_top(fig, axes, ncol=6, y=1.0)
    save(fig, "fig_scen")


COL = 3.45   # one IEEE column, for the short conference version


def conf_e3a():
    """Capacity and saturation for the short version: E3a's finalized throughput and the share of submitted events
    that failed or were accepted but never finalized, one column, two stacked panels."""
    d = c68.runs("e3a")
    rates = sorted(d["x"].unique())
    fig, axes = plt.subplots(2, 1, figsize=(COL, 3.15), sharex=True)
    ax = axes[0]
    ax.plot(rates, rates, label="send rate", **GUIDE)
    ax.plot(rates, [0.9 * r for r in rates], label="0.9 × send rate", color="#999999", linestyle=":", linewidth=0.7)
    series(ax, d, "finalizedTps")
    ax.set_yscale("log")
    ax.set_ylabel("Finalized throughput (TPS)")
    anch = d["variant"].isin(ANCH)
    d["lostPct"] = d["failureRatePct"]
    d.loc[anch, "lostPct"] = d["failureRatePct"] + (1 - d["failureRatePct"] / 100) * d["notFinalizedPct"].fillna(0)
    series(axes[1], d, "lostPct")
    axes[1].set_ylabel("Not finalized\n(% of submitted)")
    for ax, lab in zip(axes, "ab"):
        logx(ax, [100, 200, 400, 1000, 2500])
        panel_label(ax, f"({lab})")
    axes[1].set_xlabel("Send rate (tx/s)")
    fig.tight_layout(h_pad=1.0)
    legend_top(fig, axes, ncol=3, y=1.0)
    save(fig, "conf_e3a")


def conf_scen():
    """Scalability and overhead for the short version: (a) Scenario B's finalized throughput (5 tx/s per case) and
    (b) Scenario A's memory (100 tx/s in total), one column, two stacked panels."""
    a, b = c68.runs("e3b"), c68.runs("e3c")
    e1 = c68.runs("e1")
    base = e1[(e1["x"] == "ref") | (e1["x"] == 50)].assign(x=20)   # Scenario B's 20-case point = E1's baseline
    b = pd.concat([b, base], ignore_index=True)
    fig, axes = plt.subplots(2, 1, figsize=(COL, 3.15))
    cases_b = sorted(b["x"].unique())
    axes[0].plot(cases_b, [5 * c for c in cases_b], label="send rate", **GUIDE)
    series(axes[0], b, "finalizedTps")
    axes[0].set_ylabel("Finalized throughput (TPS)")
    axes[0].set_xticks([10, 30, 50, 100])
    axes[0].set_xlabel("Cases, Scenario B (5 tx/s per case)")
    series(axes[1], a, "memMb")
    axes[1].set_ylabel("Memory (MB)")
    axes[1].set_xticks([5, 10, 20, 30, 40, 50])
    axes[1].set_xlabel("Cases, Scenario A (100 tx/s in total)")
    for ax, lab in zip(axes, "ab"):
        panel_label(ax, f"({lab})")
    fig.tight_layout(h_pad=1.2)
    legend_top(fig, axes, ncol=3, y=1.0)
    save(fig, "conf_scen")


if __name__ == "__main__":
    todo = sys.argv[1:] or ["e1", "e3a", "scen"]
    for name in todo:
        {"e1": fig_e1, "e3a": fig_e3a, "scen": fig_scen, "conf_e3a": conf_e3a, "conf_scen": conf_scen}[name]()

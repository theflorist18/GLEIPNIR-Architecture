"""Result tables of the paper from campaigns 6-8 (c68.py): mean ± SD over n = 9 runs per cell (3 campaigns x 3
repetitions), the comparisons of the four variants with 95 % CIs, the outcomes of the submitted events in E3a, the
sensitivity cells, the clock-affected timing results, and the main table of the short conference version.
Writes tables/<name>.md (Markdown tables with a caption line) next to this script.
  python make_tables.py
"""
import json
import math
import os

import c68

T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tables")
LABEL = {"standard": "Standard", "anchoring": "Anchoring", "parallel": "Parallel",
         "parallel-anchored": "Parallel-Anchored"}
MINUS = "−"


def nd_for(v, sig=3):
    return 0 if not v else max(0, min(3, sig - 1 - math.floor(math.log10(abs(v)))))


def f(v, nd):
    return f"{v:.{nd}f}".replace("-", MINUS)


def nd_auto(mean, sd):
    """3 significant digits of the mean, one more decimal when the SD would print as zero."""
    nd = nd_for(mean)
    return nd + int(sd > 0 and round(sd, nd) == 0 and nd < 3)


def pm(mean, sd, nd=None):
    nd = nd_auto(mean, sd) if nd is None else nd
    return f"{f(mean, nd)} ± {f(sd, nd)}"


def write(name, caption, attrs, header, rows, notes=()):
    lines = [f"Table: {caption} {{#tab:{name} {attrs}}}", "| " + " | ".join(header) + " |",
             "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(r) + " |" for r in rows] + list(notes)
    os.makedirs(T, exist_ok=True)
    open(os.path.join(T, name + ".md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("wrote", name)


def cell(df, k, v, x):
    c = c68.cells(df[(df["variant"] == v) & (df["x"] == x)], k)
    return c.iloc[0] if len(c) else None


def with_total(df):
    df = df.copy()
    df["totalBytes"] = df["onChainBytesPerEvent"] + df["offChainBytesPerEvent"].fillna(0)
    return df


# metric, row label, log scale (effects as ratios), decimals of a linear effect
BASELINE_ROWS = [
    ("finalizationAvgS", "Finalization, mean (s)", True, None),
    ("finalizationP95S", "Finalization, p95 (s)", True, None),
    ("onChainBytesPerEvent", "On-chain (B/event)", True, None),
    ("totalBytes", "On + off-chain (B/event)", True, None),
    ("auditMsPerEvent", "Audit (ms/event)", True, None),
    ("memMb", "Memory (MB)", False, 0),
    ("cpuPct", "CPU (%)", False, 1),
]


def effect(e, log, nd):
    if log:
        n = 4 if e["est"] < 0.1 else 3 if 0.9 < e["est"] < 1.1 else nd_for(e["est"])   # 0.0219; near 1: 1.003
        return f"×{f(e['est'], n)} [{f(e['lo'], n)}, {f(e['hi'], n)}]"
    return f"{f(e['est'], nd)} [{f(e['lo'], nd)}, {f(e['hi'], nd)}]"


def pct(v):
    """A success rate: '100' when nothing was lost, else three decimals (99.997)."""
    return "100" if v >= 100 else f"{v:.3f}"


def t_baseline():
    """E1's N = 50 cell and its Standard / Parallel reference runs: the four variants at the baseline operating
    point (20 cases, 100 tx/s, N = 50), with their finalization success, and the four named comparisons
    (c68.ratios, paired by campaign)."""
    d = with_total(c68.runs("e1"))
    d = d[(d["x"] == "ref") | (d["x"] == 50)]
    s = c68.success("e1")
    s = s[(s["x"] == "ref") | (s["x"] == 50)].set_index("variant")
    assert s["submitted"].nunique() == 1, s["submitted"]          # every variant submitted the same 201 600 events
    cells, pairs = [], []
    for k, label, log, nd in BASELINE_ROWS:
        means, cis = [], []
        for v in c68.VARIANTS:
            c = c68.cells(d[d["variant"] == v], k).iloc[0]
            means.append(pm(c["mean"], c["sd"]))
            n = nd_auto(c["mean"], c["sd"])
            cis.append(f"[{f(c['mean'] - c['ci'], n)}, {f(c['mean'] + c['ci'], n)}]")
        cells += [[label, *means], ["95% CI", *cis]]
        r = c68.ratios(d, k, log=log).set_index("comparison")
        name = label.split(" (")[0]
        pairs.append([name if log else f"{name}, difference ({'MB' if k == 'memMb' else 'points'})",
                      *(effect(r.iloc[i], log, nd) for i in range(4))])
    lost = []
    for v in c68.VARIANTS:
        never, mvcc, other = (int(s.loc[v, c]) for c in ("neverFinalized", "mvccInvalid", "otherFailed"))
        lost.append(" + ".join([f"{mvcc} MVCC"] * bool(mvcc) + [f"{never} never finalized"] * bool(never)
                               + [f"{other} failed"] * bool(other)) or "0")
    cells += [["Finalization success (%)", *(pct(s.loc[v, "successPct"]) for v in c68.VARIANTS)],
              ["Not finalized, of " + f"{int(s['submitted'].iloc[0]):,}".replace(",", " "), *lost]]
    write("baseline", "The Four Variants at the Baseline Operating Point (20 Cases, 100 tx/s, *N* = 50): Mean ± SD "
          "of 9 Runs and 95% CI", "width=page widths=24,19,19,19,19",
          ["Metric", "Standard (S)", "Anchoring (A)", "Parallel (P)", "Parallel-Anchored (PA)"], cells,
          ["The 95% CI of a cell is a Student *t* interval with two degrees of freedom over its three campaign means, "
           "because the runs of one campaign share one VM boot. Storage intervals narrower than the last printed "
           "digit print as [x, x]. Finalization success is the share of the submitted events of the nine runs that "
           "were finalized; the latencies count finalized events only."])
    write("effects", "Pairwise Comparisons at the Baseline Operating Point: Ratio or Difference of Two Variants "
          "with 95% CI", "width=page widths=24,19,19,19,19",
          ["Metric", "Anchoring / Standard", "Parallel / Standard", "Parallel-Anchored / Anchoring",
           "Parallel-Anchored / Parallel"], pairs,
          ["Each comparison is computed inside each campaign, from the three-run means of the two variants. Rows with "
           "× give the geometric mean of the three campaign ratios. The memory and CPU rows give the mean of the "
           "three campaign differences (first variant minus second). The 95% CI is a Student *t* interval with two "
           "degrees of freedom over the three campaign values, on the log scale for ratios, and it is not adjusted "
           "for multiple comparisons. Parallel-Anchored / Anchoring changes the channels and the batch scope "
           "together. At this point, Standard runs near its saturation point, and the p95 row depends on the pause "
           "between the rounds of the harness."])


def saturation():
    """The E3a verdicts of report.py, identical in the three campaigns (asserted)."""
    out = None
    for c in c68.SOURCES["e3a"]:
        s = json.load(open(f"{c68.PROCESSED}/{c}/e3a/e3a-saturation.json", encoding="utf-8"))
        s = {v: (s[v]["keptUpToSendRateTps"], s[v]["saturationSendRateTps"]) for v in c68.VARIANTS}
        assert out in (None, s), f"E3a verdicts differ between campaigns: {out} vs {s} ({c})"
        out = s
    return out


def share(o, k, possible, nd=None):
    """A share of the submitted events (mean ± SD of the data points); '—' where the outcome cannot occur."""
    if not possible:
        return "—"
    m, sd = o[k + "Pct"], o[k + "Sd"]
    return "0" if m == 0 and sd == 0 else pm(m, sd, nd)


def t_e3a():
    """E3a at the highest kept-up rate and at the saturation point of each variant: finalized throughput, p95 and the
    outcome of every submitted event, all shares of the submitted events (c68.outcomes), so a row adds up to 100%."""
    d = c68.runs("e3a")
    sat = saturation()
    out = c68.outcomes("e3a").set_index(["variant", "x"])
    rows = []
    for v in c68.VARIANTS:
        direct = v not in c68.ANCHORED
        for x, verdict in zip(sat[v], ("kept up", "saturated")):
            fin, p95, o = cell(d, "finalizedTps", v, x), cell(d, "finalizationP95S", v, x), out.loc[(v, x)]
            assert o["unclassified"] / o["submitted"] < 1e-4, (v, x)
            rows.append([LABEL[v] if verdict == "kept up" else "", f"{x} ({verdict})",
                         pm(fin["mean"], fin["sd"], 0), pm(p95["mean"], p95["sd"]),
                         # kept-up rows: two decimals, so that the two finalized shares add up to the printed success
                         share(o, "finalizedIn", True, 2 if verdict == "kept up" else None),
                         share(o, "finalizedAfter", True), share(o, "rejected", True),
                         share(o, "invalid", direct), share(o, "unknown", direct),
                         share(o, "neverFinalized", not direct)])
    write("e3a", "E3a at the Highest Kept-Up Rate and at the Saturation Point (20 Cases, *N* = 50): Outcome of the "
          "Submitted Events, Mean ± SD of 9 Rounds", "width=page widths=12,10,10,9,10,10,9,10,10,10",
          ["Variant", "Send rate (tx/s)^{a}", "Finalized throughput (TPS)", "Finalization p95 (s)^{b}",
           "Finalized in the send window (%)", "Finalized after the send window (%)", "Rejected (%)^{c}",
           "Failed validation (%)", "Commit status unknown (%)^{d}", "Accepted, never finalized (%)^{e}"], rows,
          ["Every share is a percentage of the submitted events of a round, and each row adds up to 100%. The "
           "finalization success rate is the sum of the two finalized columns. ^{a} The highest rate at which the "
           "finalized throughput was at least 0.9 × the send rate, and the next rate, the saturation point. The "
           "verdicts were identical in all three campaigns. At a kept-up rate, the finalized throughput can equal "
           "the measured send rate, which was up to 0.1% above the configured rate. ^{b} Finalized events only. ^{c} Standard and Parallel: "
           "refused by the peer gateway before ordering or aborted by the chaincode. Anchored variants: the REST call "
           "failed, and no such event entered a batch. ^{d} Ordered, but the client got no commit status. Nearly all "
           "of these transactions reached a block, with unknown validity, so the finalized share of Standard and "
           "Parallel is a lower bound. ^{e} HTTP 202, but the root of the batch was never committed, because its "
           "submission failed and was not repeated."])


SENS_ROWS = [("standard", "baseline"), ("standard", "endorse-all"),
             ("anchoring", "baseline"), ("anchoring", "endorse-all"), ("anchoring", "idle-5s"),
             ("parallel", "baseline"), ("parallel", "endorse-all"),
             ("parallel-anchored", "baseline"), ("parallel-anchored", "endorse-all"), ("parallel-anchored", "idle-5s")]
SENS_LABEL = {"baseline": "1-of-any", "endorse-all": "2-of-2", "idle-5s": "1-of-any, 5 s idle timer"}


def t_sens():
    d = c68.runs("sens")
    rows = []
    for v, x in SENS_ROWS:
        r = [cell(d, k, v, x) for k in ("onChainBytesPerEvent", "finalizationAvgS", "finalizationP95S", "cpuPct")]
        rows.append([LABEL[v], SENS_LABEL[x], pm(r[0]["mean"], r[0]["sd"], 1), pm(r[1]["mean"], r[1]["sd"]),
                     pm(r[2]["mean"], r[2]["sd"]), pm(r[3]["mean"], r[3]["sd"], 1)])
    sc = c68.sensitivity_clock("sens", ["finalizationAvgS", "finalizationP95S"]).set_index(["metric", "variant", "x"])
    kept = {k: sc.loc[k, "meanKept"] for k in sc.index}          # the clock sensitivity analysis (all runs kept above)
    a_p95 = sorted(kept[("finalizationP95S", "anchoring", x)] for x in ("baseline", "endorse-all", "idle-5s"))
    assert a_p95[-1] - a_p95[0] < 0.01, a_p95                   # one value for the three Anchoring settings
    write("sens", "Sensitivity Cells at the Baseline Operating Point: Cell Mean ± SD of 9 Runs",
          "width=page widths=20,24,16,14,14,12",
          ["Variant", "Setting", "On-chain bytes per event (B)", "Finalization mean (s)", "Finalization p95 (s)",
           "CPU (%)"], rows,
          ["The idle timer closes a batch 5 s after its last event; it applies to the anchored variants only. "
           "Every cell finalized at least 99.99% of its submitted events, and the anchored cells all of them. "
           "Campaign 6 ran these cells with a disturbed guest clock ({tab:clock}). Without campaign 6, the "
           f"finalization p95 is {kept[('finalizationP95S', 'standard', 'baseline')]:.2f} and "
           f"{kept[('finalizationP95S', 'standard', 'endorse-all')]:.2f} s on Standard (1-of-any, 2-of-2) and "
           f"{a_p95[0]:.2f} s on Anchoring in all three settings, and the finalization mean of Standard is "
           f"{kept[('finalizationAvgS', 'standard', 'baseline')]:.2f} and "
           f"{kept[('finalizationAvgS', 'standard', 'endorse-all')]:.2f} s."])


# The timing results of the paper that change by more than 2% without the clock-disturbed runs (c68.CLOCK_DISTURBED):
# label, cells (exp, metric, variant, x), "list" (values joined by " / ") or "range", unit factor, cause.
CLOCK_ROWS = [
    ("Standard, finalization p95, Scenario A, 5–50 cases (s)",
     [("e3b", "finalizationP95S", "standard", x) for x in (5, 10, 20, 30, 40, 50)], "range", 1, "Bursts, step error"),
    ("Standard, finalization p95, sensitivity cells, 1-of-any / 2-of-2 (s)",
     [("sens", "finalizationP95S", "standard", x) for x in ("baseline", "endorse-all")], "list", 1, "Bursts, step error"),
    ("Standard, finalization mean, sensitivity cells, 1-of-any / 2-of-2 (s)",
     [("sens", "finalizationAvgS", "standard", x) for x in ("baseline", "endorse-all")], "list", 1, "Bursts, step error"),
    ("Standard, finalization p95, per-operation writes (s)",
     [("ops", "finalizationP95S", "standard", x) for x in ("create", "transfer", "dispose")], "range", 1, "Step error"),
    ("Anchoring, finalization p95, sensitivity cells, 1-of-any / 2-of-2 / idle timer (s)",
     [("sens", "finalizationP95S", "anchoring", x) for x in ("baseline", "endorse-all", "idle-5s")], "list", 1,
     "Step error"),
    ("Anchoring, finalization mean, sensitivity cells, 1-of-any / idle timer (s)",
     [("sens", "finalizationAvgS", "anchoring", x) for x in ("baseline", "idle-5s")], "list", 1, "Step error"),
    ("Anchoring / Parallel, finalization p95, Scenario A, 50 cases (s)",
     [("e3b", "finalizationP95S", v, 50) for v in ("anchoring", "parallel")], "list", 1, "Step error"),
    ("Audit time per event, sensitivity cells, all ten (ms)",
     [("sens", "auditMsPerEvent", v, x) for v, x in SENS_ROWS], "range", 1, "Slew"),
    ("Parallel-Anchored, finalization p95, E1, *N* = 25–200 (s)",
     [("e1", "finalizationP95S", "parallel-anchored", x) for x in (25, 50, 100, 200)], "range", 1, "Pauses"),
    ("Parallel-Anchored, finalization p95, Scenario A, 5–50 cases (s)",
     [("e3b", "finalizationP95S", "parallel-anchored", x) for x in (5, 10, 20, 30, 40, 50)], "range", 1, "Pauses"),
    ("Parallel-Anchored, finalization mean, Scenario A, 5 cases (s)",
     [("e3b", "finalizationAvgS", "parallel-anchored", 5)], "list", 1, "Pauses"),
    ("Parallel-Anchored, finalization p95, sensitivity cells, 1-of-any (s)",
     [("sens", "finalizationP95S", "parallel-anchored", "baseline")], "list", 1, "Pauses"),
    ("Parallel-Anchored, finalization p95, per-operation writes (s)",
     [("ops", "finalizationP95S", "parallel-anchored", x) for x in ("create", "transfer", "dispose")], "range", 1,
     "Pauses"),
    ("Client p95: Anchoring acceptance in E1; reads and verification, per-operation runs (ms)",
     [("e1", "latencyP95S", "anchoring", 50)] + [("ops", "latencyP95S", v, x) for v in c68.VARIANTS
                                                for x in ("read-evidence", "read-trail")]
     + [("ops", "latencyP95S", "anchoring", "verify-event")], "range", 1000, "Variation"),
]


def sig(v):
    return f(v, nd_for(v))


def pct_change(v):
    return f"{v:+.0f}%".replace("-", MINUS) if abs(v) >= 9.95 else f"{v:+.1f}%".replace("-", MINUS)


def t_clock():
    """Every timing result that the paper prints and that changes by more than 2% without the clock-disturbed runs:
    the all-run mean (as everywhere in the paper) next to the mean of campaigns 7 and 8."""
    sens = {e: c68.sensitivity_clock(e).set_index(["metric", "variant", "x"]) for e in ("e1", "ops", "e3b", "sens")}
    rows = []
    for label, items, mode, unit, cause in CLOCK_ROWS:
        got = [sens[e].loc[(k, v, x)] for e, k, v, x in items if (k, v, x) in sens[e].index]
        got = [g for g in got if abs(g["deltaPct"]) > 2]
        assert got and (mode == "range" or len(got) == len(items)), label
        a, w, ch = ([g[c] * s for g in got] for c, s in (("meanAll", unit), ("meanKept", unit), ("deltaPct", 1)))
        if mode == "list":
            cells = [" / ".join(map(sig, a)), " / ".join(map(sig, w)), " / ".join(map(pct_change, ch))]
        else:
            lo, hi = sorted(ch)[0], sorted(ch)[-1]
            cells = [f"{sig(min(a))}–{sig(max(a))}", f"{sig(min(w))}–{sig(max(w))}",
                     pct_change(lo) if lo == hi else f"{pct_change(lo)} to {pct_change(hi)}"]
        rows.append([label, *cells, cause])
    write("clock", "Timing Results That Change by More Than 2% Without the Clock-Disturbed Runs: Mean of the Nine Runs "
          "of Campaigns 6–8 and of the Six Runs of Campaigns 7 and 8", "width=page widths=42,15,15,16,12",
          ["Result", "All runs", "Without campaign 6", "Change", "Cause"], rows,
          ["Campaign 6 ran E1, the per-operation runs, Scenario A, and the sensitivity cells with a disturbed guest "
           "clock ({sec:env}). The results of this paper use all runs. Bursts: Caliper's rate controller follows the "
           "wall clock, so each forward step released a burst of transactions, which Standard, near its capacity, "
           "queued; the bursts explain 72%–87% of the excess of campaign 6. Step error: a latency that spans a "
           "forward step reads longer by the size of the step. Slew: the audit uses the monotonic clock, which ran up "
           "to 7.9% slow. Pauses: the pauses between rounds differed between the campaigns, in most cells longer in campaign 6, "
           "and the part-filled batches of Parallel-Anchored wait through them; this is not an effect of the clock. Variation: run-to-run "
           "variation of millisecond values. Every other timing value that the paper gives changes by 2% or less, "
           "and the comparisons in {tab:effects} change by at most 2.6%. In Scenario A and the sensitivity cells, "
           "the finalized throughput changes by less than 0.5%. Storage and success rates do not change. The "
           "repository gives every cell with and without these runs."])


def t_conf_main():
    """The one results table of the short conference version: per variant, the four main metrics (on-chain bytes
    and audit time per event, finalization p95, finalization success) at the baseline operating point, plus capacity
    (E3a) and memory."""
    d = with_total(c68.runs("e1"))
    d = d[(d["x"] == "ref") | (d["x"] == 50)]
    s = c68.success("e1")
    s = s[(s["x"] == "ref") | (s["x"] == 50)].set_index("variant")
    e3a, sat = c68.runs("e3a"), saturation()
    suc = c68.success("e3a").set_index(["variant", "x"])

    def m(k, v):
        c = c68.cells(d[d["variant"] == v], k).iloc[0]
        return f(c["mean"], 1 if k == "onChainBytesPerEvent" else nd_for(c["mean"]))

    rows = [["On-chain bytes per event", *(m("onChainBytesPerEvent", v) for v in c68.VARIANTS)],
            ["Audit time per event (ms)", *(m("auditMsPerEvent", v) for v in c68.VARIANTS)],
            ["Finalization mean (s)^{a}", *(m("finalizationAvgS", v) for v in c68.VARIANTS)],
            ["Finalization p95 (s)^{a}", *(m("finalizationP95S", v) for v in c68.VARIANTS)],
            ["Finalization success (%)", *(pct(s.loc[v, "successPct"]) for v in c68.VARIANTS)],
            ["Kept up / saturated (tx/s)^{b}", *(f"{sat[v][0]}/{sat[v][1]}" for v in c68.VARIANTS)],
            ["Success at top kept-up rate (%)^{b}",
             *(("100" if (x := suc.loc[(v, sat[v][0]), "successPct"]) >= 100 else f"{x:.2f}") for v in c68.VARIANTS)],
            ["Memory (MB)", *(m("memMb", v) for v in c68.VARIANTS)]]
    p95_e3a = cell(e3a, "finalizationP95S", "parallel-anchored", 100)
    write("conf_main", "Results per Variant at the Baseline (20 Cases, 100 tx/s, *N* = 50): Mean of 9 Runs",
          "width=col widths=37,15,16,15,17",
          ["Metric", "S", "A", "P", "PA"], rows,
          ["S Standard, A Anchoring, P Parallel, PA Parallel-Anchored. Finalization success is the finalized share of "
           "the submitted events. The 95% CIs are in the repository supplement. "
           f"^{{a}} Finalized events only. For PA, both include events that waited in a part-filled batch through the "
           f"pause between two rounds. Under continuous load, its p95 was {p95_e3a['mean']:.1f} s. ^{{b}} E3a at 20 cases, on "
           "our host and configuration."])


if __name__ == "__main__":
    t_baseline()
    t_e3a()
    t_sens()
    t_clock()
    t_conf_main()

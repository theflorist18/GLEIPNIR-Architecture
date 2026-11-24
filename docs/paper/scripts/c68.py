"""Analysis of campaigns 6-8 for the paper: per run, per cell with 95 % CIs, the comparisons of the four variants,
the finalization outcomes, the clock sensitivity analysis and the run counts.

runs(exp)                 one row per run (per round for e3a and ops): variant, x, ref, campaign (6, 7, 8), rep,
                          and the metric keys of report.ALL_METRICS
cells(df, k)              per (variant, x, ref): n, mean, sd, ci (95 % half-width from the campaign means,
                          Student t with campaigns - 1 df)
factorial(df, k, log)     a 2 x 2 model with campaign blocks (effects with 95 % CIs and partial eta^2); not used by
                          the paper, which compares the four variants in named pairs (ratios() below), because on
                          the anchored side the channel and the batch scope change together
baseline()                the 36 runs of the baseline operating point (E1 N = 50 + references)
ratios(df, k, log)        A/S, P/S, PA/A, PA/P paired by campaign, t interval (2 df) on the log scale;
                          log=False: paired differences (memory, CPU)
success(exp)              finalization success per cell with the write counts pooled over its 9 runs
outcomes(exp)             the outcome of every submitted event per cell (finalized inside / after the send window,
                          rejected, invalid, commit status unknown, never finalized), as counts and shares
sensitivity_clock(exp)    clock sensitivity (CLOCK_DISTURBED): all-run cell means next to those without the
                          disturbed runs
counts()                  the run counts: the 738 analysed runs, the repeats among them, and the superseded runs
                          and runs outside the 738 where their records are present
variance_components(df, k, log)  sigma campaign, campaign x variant and run; F test of campaign x variant vs runs

CLI (python c68.py ...): split | ratios | success [exp] | outcomes [exp] | sens-clock [exp] | counts | variance |
supplement <outdir> (all tables as CSV + GitHub Markdown); no argument runs the self-check.

Paths (environment variables, defaults relative to this repository):
  GLEIPNIR_DATA     the unpacked raw-data release, <archive>/<exp>/<variant>/<level>/r<k>/ (default <repo>/data)
  GLEIPNIR_RESULTS  the per-campaign result tables (default <repo>/docs/results)

Sources of the 738 analysed runs:
- C6's E3a and E3c were repeated on the final code as 6-e3a and 6-e3c, and those repeats replace C6's own.
- C7's three runs with a disturbance (a host clock step, a latency burst of unknown cause, and a run with little free
  host memory) are replaced by their repeats in 7-rerun, each labelled r0 there. E3a: the base ladders only; the
  climb runs stay C7's.
- C6's E1, ops, E3b and sens ran while the guest clock was stepped. They stay in the results; sensitivity_clock()
  repeats the timing analysis without them.
"""
import collections
import glob
import json
import math
import os
import re
import sys

import numpy as np
import pandas as pd

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))   # repository
DATA = os.environ.get("GLEIPNIR_DATA", os.path.join(ROOT, "data"))
PROCESSED = os.environ.get("GLEIPNIR_RESULTS", os.path.join(ROOT, "docs", "results"))
sys.path.insert(0, os.path.join(ROOT, "orchestration"))
sys.dont_write_bytecode = True                        # importing the orchestration modules writes no .pyc files
import collect  # noqa: E402
import report  # noqa: E402

C6, C7, C8 = "campaign6-20261109", "campaign7-20261113", "campaign8-20261115"
RERUN = "campaign7-rerun-20261115"
SOURCES = {"e1": (C6, C7, C8), "ops": (C6, C7, C8), "e3b": (C6, C7, C8), "sens": (C6, C7, C8),
           "e3c": ("campaign6-e3c-20261111", C7, C8), "e3a": ("campaign6-e3a-20261110", C7, C8)}
REPLACED = {("ops", "standard", 0), ("e3a", "standard", 0), ("e3a", "parallel", 2)}   # (exp, variant, C7 rep)
METRICS = [k for k, _, _ in report.ALL_METRICS]
VARIANTS = report.VARIANT_ORDER
FACTORS = {"standard": (0, 0), "anchoring": (1, 0), "parallel": (0, 1), "parallel-anchored": (1, 1)}
# Student t, 0.975 quantile; a df between two entries takes the lower one (wider interval)
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
        11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093,
        20: 2.086, 21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064, 25: 2.060, 26: 2.056, 27: 2.052, 28: 2.048,
        29: 2.045, 30: 2.042, 40: 2.021, 60: 2.000, 120: 1.980}


def t975(df):
    return T975[max(d for d in T975 if d <= df)] if df < 10 ** 6 else 1.960


def _climb(m):
    return "-rate" in m["runId"]


def manifests(exp):
    """-> [(campaign number, manifest)] with C7's replaced runs swapped for their re-runs; `_dir` = the archive
    folder the run came from (the run folder is DATA/_dir/runId)."""
    out = []
    for i, c in enumerate(SOURCES[exp]):
        for m in report.load_manifests(exp, f"{DATA}/{c}"):
            if c == C7 and (exp, m["variant"], m["repetition"]) in REPLACED and not _climb(m):
                continue
            out.append((6 + i, dict(m, _dir=c)))
    if exp in ("ops", "e3a"):
        for m in report.load_manifests(exp, f"{DATA}/{RERUN}"):
            for e, v, rep in REPLACED:
                if e == exp and v == m["variant"] and not _climb(m):
                    out.append((7, dict(m, repetition=rep, _dir=RERUN)))
    return out


def runs(exp):
    rows = []
    for camp, m in manifests(exp):
        pts = report.data_points(exp, [m])
        # accepted but never finalized (% of the round's writes; anchored: no root committed), per data point
        fins = [r.get("finalization") or {} for r in m["rounds"]]
        if exp not in ("e3a", "ops"):
            fins = [{k: sum(f.get(k) or 0 for f in fins) for k in ("finalized", "notFinalized", "pausedEvents")}]
        for (v, x, ref, met), f in zip(pts, fins):
            tot = (f.get("finalized") or 0) + (f.get("notFinalized") or 0)
            rows.append({"variant": v, "x": "ref" if ref else x, "campaign": camp, "rep": m["repetition"],
                         **{k: met.get(k) for k in METRICS},
                         "notFinalizedPct": 100.0 * (f.get("notFinalized") or 0) / tot if tot else None,
                         # anchored: accepted events whose batch closed after the round's last write (they
                         # waited through the pause between rounds, collect.py pausedEvents)
                         "pausedPct": 100.0 * (f.get("pausedEvents") or 0) / tot if tot else None})
    df = pd.DataFrame(rows)
    dup = df.duplicated(["variant", "x", "campaign", "rep"])
    assert not dup.any(), f"{exp}: two values for one run: {df[dup].head()}"
    return df


SPLIT = ["acceptS", "batchS", "rootS", "totalS"]


def anchored_split():
    """E3a, anchored variants: the finalization latency of each finalized write, split at the batcher's own
    timestamps (anchoring.json enqueuedAtMs / closedAt / committedAt, joined on the tx log's batchId and leafIndex):
    acceptS = submission -> enqueued, batchS = enqueued -> its batch closed, rootS = batch closed -> root committed
    (the receipt PUTs, the root's endorsement, ordering, block wait and commit). One row per round as runs("e3a"),
    the mean over the round's finalized writes in s. Reads every tx log (minutes); each round's totalS must equal
    collect.py's mean finalization latency, which checks the join."""
    rows = []
    for camp, m in manifests("e3a"):
        if m["variant"] not in ("anchoring", "parallel-anchored"):
            continue
        run = f"{DATA}/{m['_dir']}/{m['runId']}"
        with open(f"{run}/anchoring.json", encoding="utf-8") as fh:
            bt = {b["batchId"]: (b["enqueuedAtMs"], collect._iso_ms(b["closedAt"]), collect._iso_ms(b["committedAt"]))
                  for b in json.load(fh)["batches"] if b.get("rootStatus") == "committed"}
        for r in m["rounds"]:
            st = []
            for t in collect.load_txlog(f"{run}/rounds/{r['label']}"):   # collect.finalization_metrics' writes
                if not (collect.is_timed(t) and t.get("ok") is True and t.get("op") in collect.WRITE_OPS
                        and isinstance(t.get("tCreate"), (int, float)) and t.get("batchId") in bt):
                    continue
                enq, closed, committed = bt[t["batchId"]]
                e = enq[t["leafIndex"]]
                st.append((e - t["tCreate"], closed - e, committed - closed, committed - t["tCreate"]))
            if not st:
                continue
            means = np.mean(np.array(st, dtype=float), axis=0) / 1000.0
            want = r["finalization"]["latencyMs"]["mean"] / 1000.0
            assert abs(means[3] - want) < 1e-6, (m["runId"], r["label"], means[3], want)
            rows.append({"variant": m["variant"], "x": r["sendRateTps"], "campaign": camp, "rep": m["repetition"],
                         **dict(zip(SPLIT, means))})
    return pd.DataFrame(rows)


def cells(df, k):
    """mean and SD over the runs; the 95 % CI uses the campaign means as replicates (t with campaigns - 1 df),
    because the runs of one campaign share a VM boot and are not independent."""
    out = []
    for (v, x), g in df.groupby(["variant", "x"], sort=False):
        vals = g[k].dropna().astype(float)
        n = len(vals)
        if not n:
            continue
        sd = vals.std(ddof=1) if n > 1 else float("nan")
        cm = g.dropna(subset=[k]).groupby("campaign")[k].mean().astype(float)
        ci = t975(len(cm) - 1) * cm.std(ddof=1) / math.sqrt(len(cm)) if len(cm) > 1 else float("nan")
        out.append({"variant": v, "x": x, "n": n, "mean": vals.mean(), "sd": sd, "ci": ci,
                    "campaigns": cm.to_dict()})
    return pd.DataFrame(out)


def _ols(X, y):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    rss = float(((y - X @ beta) ** 2).sum())
    return beta, rss


def factorial(df, k, log=False):
    """y ~ a + p + a:p + campaign, effect coding a, p in {-1/2, +1/2}. With this coding the coefficient of a is the
    anchoring main effect (the mean of its two simple effects), that of p the partitioning main effect, and that of
    a:p the interaction = (PA - P) - (A - S). log=True fits log(y), so effects read as ratios (exp of the
    coefficient; interaction = (PA / P) / (A / S)). Partial eta^2 = SS_term / (SS_term + SS_residual), SS_term
    from dropping the term."""
    d = df[df["variant"].isin(FACTORS)].dropna(subset=[k])
    y = np.log(d[k].astype(float).to_numpy()) if log else d[k].astype(float).to_numpy()
    a = np.array([FACTORS[v][0] - 0.5 for v in d["variant"]])
    p = np.array([FACTORS[v][1] - 0.5 for v in d["variant"]])
    camps = sorted(d["campaign"].unique())
    blocks = [(d["campaign"].to_numpy() == c).astype(float) for c in camps[1:]]
    cols = {"anchoring": a, "partitioning": p, "interaction": a * p}
    X = np.column_stack([np.ones(len(y)), *cols.values(), *blocks])
    beta, rss = _ols(X, y)
    dof = len(y) - X.shape[1]
    s2 = rss / dof
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    t = t975(dof)
    out = {"n": len(y), "dof": dof}
    for i, name in enumerate(cols, start=1):
        _, rss_drop = _ols(np.delete(X, i, axis=1), y)
        ss = rss_drop - rss
        est, lo, hi = beta[i], beta[i] - t * se[i], beta[i] + t * se[i]
        if log:
            est, lo, hi = math.exp(est), math.exp(lo), math.exp(hi)
        out[name] = {"est": est, "lo": lo, "hi": hi, "eta2": ss / (ss + rss) if ss + rss > 0 else float("nan")}
    out["campaign"] = {int(c): float(beta[4 + j]) for j, c in enumerate(camps[1:])}   # vs the first campaign
    return out


def factorial_campaign_means(df, k, log=False):
    """The same model fitted on the 12 campaign means of the four cells (campaign = replicate, 6 df):
    the check on the run-level CIs of factorial(), whose runs inside one campaign share a VM boot."""
    d = df[df["variant"].isin(FACTORS)].dropna(subset=[k]).copy()
    if log:
        d[k] = np.log(d[k].astype(float))
    m = d.groupby(["variant", "campaign"], as_index=False)[k].mean()
    if log:
        m[k] = np.exp(m[k])
    return factorial(m, k, log=log)


def published(exp, campaign_dir):
    """The per-campaign table report.py wrote (docs/results)."""
    name = {"ops": "ops-writes"}.get(exp, exp)
    return pd.read_csv(f"{PROCESSED}/{campaign_dir}/{exp}/{name}.csv", encoding="utf-8-sig")


# ---- The comparisons of the four variants (no 2 x 2 model), finalization success and outcomes, the clock
# sensitivity analysis, the run counts and the variance components. The self-check asserts the values of the paper.

# the rows of Table IV; True = compared on the log scale (ratios), False = as differences in their own unit
BASELINE_KEYS = [("finalizationAvgS", True), ("finalizationP95S", True), ("onChainBytesPerEvent", True),
                 ("totalBytes", True), ("auditMsPerEvent", True), ("memMb", False), ("cpuPct", False)]
PAIRS = [("anchoring", "standard"), ("parallel", "standard"), ("parallel-anchored", "anchoring"),
         ("parallel-anchored", "parallel")]
ABBR = {"standard": "S", "anchoring": "A", "parallel": "P", "parallel-anchored": "PA"}
WRITE_OPS = ("CREATE", "TRANSFER", "ACCESS", "DISPOSE")
REPEATS = (SOURCES["e3a"][0], SOURCES["e3c"][0], RERUN)   # the repeat archives inside the 738


def baseline():
    """The baseline operating point (20 cases, 100 tx/s, N = 50) as Table IV uses it: E1's N = 50 cell and the
    Standard / Parallel reference runs, 36 runs, plus totalBytes = on-chain + off-chain bytes per event (as
    make_tables.with_total)."""
    d = runs("e1")
    d = d[(d["x"] == "ref") | (d["x"] == 50)].copy()
    d["totalBytes"] = d["onChainBytesPerEvent"] + d["offChainBytesPerEvent"].fillna(0)
    return d


def _order(t):
    """Rows in the variant order S, A, P, PA, then by x (numbers before labels)."""
    key = [(VARIANTS.index(v), isinstance(x, str), 0 if isinstance(x, str) else x, str(x))
           for v, x in zip(t["variant"], t["x"])]
    return t.iloc[sorted(range(len(t)), key=key.__getitem__)].reset_index(drop=True)


def ratios(df, k, log=True):
    """The four named comparisons of a table with one cell per variant (e.g. baseline()), paired by campaign:
    A/S, P/S, PA/A, PA/P. In each campaign, the ratio of the two variants' run means (3 runs each); then the
    geometric mean of the campaign ratios with a Student t interval on the log scale,
    exp(mean(ln r) +- t975(c - 1) * SD(ln r) / sqrt(c)), c = 3 campaigns, t = 4.303. log=False (memory, CPU):
    the paired differences of the campaign means, mean +- the same t. The campaign is the replicate, as in cells();
    no error term is pooled over the variants, whose run-to-run spread differs widely.
    -> one row per comparison: est, lo, hi and the per-campaign ratios (differences) C6, C7, C8."""
    assert (df.groupby("variant")["x"].nunique() == 1).all(), "ratios() needs one cell per variant"
    cm = df.dropna(subset=[k]).groupby(["variant", "campaign"])[k].mean().astype(float).unstack()
    back = math.exp if log else float
    out = []
    for a, b in PAIRS:
        d = (np.log(cm.loc[a] / cm.loc[b]) if log else cm.loc[a] - cm.loc[b]).dropna()
        mid, half = d.mean(), t975(len(d) - 1) * d.std(ddof=1) / math.sqrt(len(d))
        out.append({"comparison": f"{ABBR[a]}/{ABBR[b]}" if log else f"{ABBR[a]} - {ABBR[b]}",
                    "est": back(mid), "lo": back(mid - half), "hi": back(mid + half),
                    **{f"C{c}": back(v) for c, v in d.items()}})
    return pd.DataFrame(out)


def success(exp):
    """Finalization success per cell; timed writes only, counts summed over the cell's 9 runs (e3a, ops: rounds).
      submitted         timed write transactions (tx log perOp count of CREATE, TRANSFER, ACCESS, DISPOSE)
      accepted          those the client saw succeed (anchored: HTTP 202 from the enqueue; direct: a valid commit)
      finalized         collect.py finalization.finalized: anchored, the event's batch root committed; direct, its
                        own valid commit
      neverFinalized    accepted, but the batch root never committed (anchored; 0 by construction on Standard and
                        Parallel, whose accepted writes are committed)
      mvccInvalid       direct: failures with validation code 11 (MVCC_READ_CONFLICT; in a block, invalid), from
                        the manifest's caliper.log scan (failureClassesLogScan.fabricStatusCodes)
      otherFailed       submitted - accepted - mvccInvalid: refused, timed-out or aborted submissions (direct),
                        failed enqueue calls (anchored)
      successPct        100 * finalized / submitted (every lost event stays in the denominator)
      finOfAcceptedPct  100 * finalized / accepted
      units, unitsNeverFinalized   runs (e3a, ops: rounds) in the cell, and how many of them lost an accepted event
    In saturated direct rounds some Caliper failures did reach a block (CommitStatusError), so successPct is a lower
    bound there. ops read rounds have no writes and are left out."""
    rows = []
    for _, m in manifests(exp):
        groups = [[r] for r in m["rounds"]] if exp in ("e3a", "ops") else [m["rounds"]]   # as runs(): data points
        for (v, x, ref, _), rs in zip(report.data_points(exp, [m]), groups):
            rs = [r for r in rs if (r.get("finalization") or {}).get("finalized") is not None]
            if not rs:
                continue
            po = [(r.get("txlog") or {}).get("perOp") or {} for r in rs]
            rows.append({"variant": v, "x": "ref" if ref else x,
                         "submitted": sum(p[o]["count"] for p in po for o in WRITE_OPS if o in p),
                         "accepted": sum(p[o]["ok"] for p in po for o in WRITE_OPS if o in p),
                         "finalized": sum(r["finalization"]["finalized"] for r in rs),
                         "neverFinalized": sum(r["finalization"].get("notFinalized") or 0 for r in rs),
                         "mvccInvalid": sum(((r.get("failureClassesLogScan") or {}).get("fabricStatusCodes") or {})
                                            .get("11", 0) for r in rs)})
    g = pd.DataFrame(rows).groupby(["variant", "x"], sort=False)
    t = g.sum()
    t["otherFailed"] = t["submitted"] - t["accepted"] - t["mvccInvalid"]
    assert (t["otherFailed"] >= 0).all() and (t["finalized"] <= t["accepted"]).all(), t
    t["successPct"] = 100.0 * t["finalized"] / t["submitted"]
    t["finOfAcceptedPct"] = 100.0 * t["finalized"] / t["accepted"]
    t["units"] = g.size()
    t["unitsNeverFinalized"] = g["neverFinalized"].apply(lambda s: int((s > 0).sum()))
    return _order(t.reset_index())


ANCHORED = ("anchoring", "parallel-anchored")
OUTCOMES = ["finalizedIn", "finalizedAfter", "rejected", "invalid", "unknown", "neverFinalized", "unclassified"]
_FAILED = "Failed to perform submit transaction"
_DEADLINE = re.compile(r"DEADLINE_EXCEEDED|deadline exceeded|ETIMEDOUT")
_CODE = re.compile(r"status code:\s*(\d+)")


def _log_failures(path):
    """The failure messages in a direct round's caliper.log -> Counter of rejected, invalid, unknown. Two messages can
    share one physical line, so every occurrence is classified. rejected: EndorseError or SubmitError refused by the
    peer gateway ('too many requests'), timed out, or ABORTED by the chaincode, so it never reached ordering;
    invalid: committed with a validation code (always 11, MVCC_READ_CONFLICT, in these runs); unknown:
    CommitStatusError, ordered, but the client got no commit status."""
    n = collections.Counter()
    if not os.path.exists(path):
        return n
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            for msg in line.split(_FAILED)[1:]:
                if _CODE.search(msg):
                    n["invalid"] += 1
                elif "CommitStatusError" in msg:
                    n["unknown"] += 1
                elif ("EndorseError" in msg or "SubmitError" in msg) and (
                        "too many requests" in msg or _DEADLINE.search(msg) or "ABORTED" in msg):
                    n["rejected"] += 1
    return n


def _round_outcomes(run, r, anchored, roots):
    """One round's timed writes by outcome (counts). finalizedIn / finalizedAfter: its ledger record (own commit, or
    the commit of its batch root) at or before / after the round's last submission, the end of the send window.
    unclassified: direct failures without a complete caliper.log line."""
    rd = f"{run}/rounds/{r['label']}"
    sub, last, ok = 0, None, []
    for t in collect.load_txlog(rd):
        if collect.is_timed(t) and t.get("op") in collect.WRITE_OPS and isinstance(t.get("tCreate"), (int, float)):
            sub += 1
            last = t["tCreate"] if last is None else max(last, t["tCreate"])
            if t.get("ok") is True:
                ok.append(roots.get(t.get("batchId")) if anchored else t.get("tFinal"))
    c = collections.Counter(submitted=sub, finalizedIn=sum(f is not None and f <= last for f in ok),
                            finalizedAfter=sum(f is not None and f > last for f in ok),
                            neverFinalized=sum(f is None for f in ok))
    if anchored:
        c["rejected"] = sub - len(ok)                     # the REST call failed: no HTTP 202, nothing enqueued
    elif sub > len(ok):
        c.update(_log_failures(f"{rd}/caliper.log"))
        c["unclassified"] = sub - len(ok) - c["rejected"] - c["invalid"] - c["unknown"]
    return c


def outcomes(exp):
    """The outcome of every submitted event (timed write), per cell, as counts and as shares of the submitted events.
    Each data point (e3a, ops: a round; otherwise a run) splits its submitted events into
      finalizedIn      finalized inside the send window (by the round's last submission)
      finalizedAfter   finalized after it, while the backlog drained
      rejected         never reached ordering: refused by the peer gateway, timed out, or aborted by the chaincode
                       (direct); the REST call failed (anchored)
      invalid          committed in a block but invalid (MVCC read conflict)
      unknown          ordered, but the client got no commit status (direct, saturated rounds): the event most likely
                       reached a block, with unknown validity, so finalizedIn + finalizedAfter is a lower bound there
      neverFinalized   HTTP 202, but the root of its batch was never committed (anchored)
      unclassified     direct failures whose caliper.log line is missing or cut
    and the seven add up to the submitted events. -> one row per (variant, x): units, submitted, per outcome the
    pooled count <k>, the mean <k>Pct and SD <k>Sd of the data points' shares (in %)."""
    rows = []
    for camp, m in manifests(exp):
        anchored = m["variant"] in ANCHORED
        run = f"{DATA}/{m['_dir']}/{m['runId']}"
        roots = {}
        if anchored:
            with open(f"{run}/anchoring.json", encoding="utf-8") as fh:
                roots = {b["batchId"]: collect._iso_ms(b["committedAt"]) for b in json.load(fh)["batches"]
                         if b.get("rootStatus") == "committed"}
        groups = [[r] for r in m["rounds"]] if exp in ("e3a", "ops") else [m["rounds"]]
        for (v, x, ref, _), rs in zip(report.data_points(exp, [m]), groups):
            c = collections.Counter()
            for r in rs:
                c.update(_round_outcomes(run, r, anchored, roots))
            if c["submitted"]:                            # ops read rounds have no writes
                rows.append({"variant": v, "x": "ref" if ref else x, "campaign": camp, **c})
    df = pd.DataFrame(rows).fillna(0)
    for k in OUTCOMES:
        if k not in df:
            df[k] = 0
    assert (df[OUTCOMES].sum(axis=1) == df["submitted"]).all() and (df[OUTCOMES] >= 0).all().all(), exp
    out = []
    for (v, x), g in df.groupby(["variant", "x"], sort=False):
        row = {"variant": v, "x": x, "units": len(g), "submitted": int(g["submitted"].sum())}
        for k in OUTCOMES:
            share = 100.0 * g[k] / g["submitted"]
            row.update({k: int(g[k].sum()), k + "Pct": share.mean(),
                        k + "Sd": share.std(ddof=1) if len(g) > 1 else 0.0})
        out.append(row)
    return _order(pd.DataFrame(out))


# The clock rule: timing values measured while the guest clock was disturbed. They stay in the primary results
# (all 738 runs) and are left out only in sensitivity_clock(); the raw records are never changed.
# (exp, campaign, variant, rep, x); None = every run of that campaign's stage.
CLOCK_DISTURBED = [
    ("e1", 6, None, None, None), ("ops", 6, None, None, None),     # campaign 6 ran with systemd-timesyncd active
    ("e3b", 6, None, None, None), ("sens", 6, None, None, None),   # (disabled 2026-11-09 23:03:37)
    ("e3a", 7, "anchoring", 1, 2250),   # climb round: host clock step +1.779 s (11-13 12:17:04) during its drain
    ("e3a", 8, "anchoring", 1, 100),    # base round: host clock step +1.885 s (11-15 12:17:01), send gap +2.04 s
]
# the timing metrics (report.ALL_METRICS keys): finalization mean and p95, Caliper client latency avg and p95,
# finalized throughput, audit time per event. Storage, counts and success rates read no clock.
CLOCK_METRICS = ["finalizationAvgS", "finalizationP95S", "latencyAvgS", "latencyP95S", "finalizedTps",
                 "auditMsPerEvent"]


def clock_disturbed(exp, df):
    """Boolean mask over a runs(exp) table: the rows CLOCK_DISTURBED leaves out."""
    mask = pd.Series(False, index=df.index)
    for e, camp, v, rep, x in CLOCK_DISTURBED:
        if e == exp:
            hit = df["campaign"] == camp
            if v is not None:
                hit &= (df["variant"] == v) & (df["rep"] == rep) & (df["x"] == x)
            mask |= hit
    return mask


def sensitivity_clock(exp, metrics=CLOCK_METRICS):
    """The clock sensitivity analysis: per cell and timing metric, the primary all-run mean (nAll = 9, ciAll from 3
    campaign means) next to the mean without the CLOCK_DISTURBED runs (e3a: rounds), deltaPct = the change in %.
    Only cells that lose a value are listed (e3c: none). Where two campaigns remain (e1, ops, e3b, sens), the kept
    runs give meanKept +- sdKept and the two campaign means (C7, C8), and no CI: a t interval on two campaign means
    has 1 df (t = 12.7). Where three remain (e3a), ciKept is the usual campaign-mean half-width."""
    df = runs(exp)
    kept = df[~clock_disturbed(exp, df)]
    nan = float("nan")
    out = []
    for k in metrics:
        keep = {(r["variant"], r["x"]): r for _, r in cells(kept, k).iterrows()}
        for _, a in cells(df, k).iterrows():
            key = (a["variant"], a["x"])
            b = keep.get(key)
            if b is not None and b["n"] == a["n"]:
                continue
            cm = b["campaigns"] if b is not None else {}
            mk = b["mean"] if b is not None else nan
            out.append({"exp": exp, "metric": k, "variant": key[0], "x": key[1], "nAll": a["n"], "meanAll": a["mean"],
                        "ciAll": a["ci"], "nKept": b["n"] if b is not None else 0, "meanKept": mk,
                        "sdKept": b["sd"] if b is not None else nan, "ciKept": b["ci"] if len(cm) > 2 else nan,
                        "deltaPct": 100.0 * (mk - a["mean"]) / a["mean"] if a["mean"] else nan,
                        **{f"C{c}": cm.get(c, nan) for c in (6, 7, 8)}})
    return _order(pd.DataFrame(out)) if out else pd.DataFrame(out)


def sensitivity_summary(t):
    """One row per experiment and metric of a sensitivity_clock() table: cells changed, runs kept, median and max
    |deltaPct| and the cell of the max."""
    rows = []
    for (e, k), g in t.assign(absd=t["deltaPct"].abs()).groupby(["exp", "metric"], sort=False):
        w = g.loc[g["absd"].idxmax()] if g["absd"].notna().any() else None
        rows.append({"exp": e, "metric": k, "cells": len(g), "nKept": f"{g['nKept'].min()}-{g['nKept'].max()}",
                     "medianAbsPct": g["absd"].median(), "maxAbsPct": g["absd"].max(),
                     "maxCell": f"{w['variant']} {w['x']}" if w is not None else ""})
    return pd.DataFrame(rows)


# Runs outside the 738 analysed runs. Their records are not in the raw-data release; the counts come from the full
# archive of the benchmark and are given here so that counts() prints the complete table of the paper.
NOT_RELEASED = [
    ("superseded", "C6's own E3a, replaced by 6-e3a", 24), ("superseded", "C6's own E3c, replaced by 6-e3c", 60),
    ("superseded", "C7 runs replaced by 7-rerun", 3), ("superseded", "7-rerun climbs, not used", 2),
    ("superseded", "replaced, total", 87), ("superseded", "superseded, total", 89),
    ("outside the 738", "smoke test E0 of the final design", 4),
    ("outside the 738", "pilots before campaign 6", 14),
    ("outside the 738", "pilots after campaign 6, before the repeats", 17),
    ("outside the 738", "crash tests", 2), ("outside the 738", "tamper tests", 2),
    ("outside the 738", "earlier design C1-C5 (e1, e2, e3a, e3b, ops)", 750),
    ("outside the 738", "earlier design: C1 ramp", 4), ("outside the 738", "earlier design: C4 cut E3b runs", 4)]


def counts():
    """The run counts of the paper as one long table (section, item, runs, source). The 738 analysed runs are counted
    from the raw-data release in DATA (manifests(); an e3a base ladder and its climb are two runs): by experiment and
    archive, per campaign, primary vs sensitivity, and the 99 repeat runs among them. The superseded runs and the runs
    outside the 738 are the constants of NOT_RELEASED."""
    used = {exp: manifests(exp) for exp in SOURCES}
    rows = [("analysed", f"{exp} from {src}", n, src) for exp, ms in used.items()
            for src, n in collections.Counter(m["_dir"] for _, m in ms).items()]
    total, sens = sum(map(len, used.values())), len(used["sens"])
    rows += [("analysed", "analysed runs, total", total, "raw-data release"),
             ("analysed", "primary (e1, e3a, e3b, e3c, ops)", total - sens, ""),
             ("analysed", "sensitivity (sens)", sens, "")]
    rows += [("analysed", f"campaign {c}", n, "") for c, n in
             sorted(collections.Counter(c for ms in used.values() for c, _ in ms).items())]
    rep = collections.Counter(m["_dir"] for ms in used.values() for _, m in ms if m["_dir"] in REPEATS)
    rows += [("repeats", f"used from {d}", rep[d], d) for d in REPEATS]
    rows += [("repeats", "used, total", sum(rep.values()), "")]
    rows += [(section, item, n, "not in the raw-data release") for section, item, n in NOT_RELEASED]
    return pd.DataFrame(rows, columns=["section", "item", "runs", "source"])


def _f_sf(f, d1, d2):
    """P(F > f) for an F(d1, d2) variable with even d1: I_x(d2/2, d1/2), x = d2 / (d2 + d1 f), which for an integer
    d1/2 is the finite sum x^a * sum_j C(a + j - 1, j) (1 - x)^j, a = d2/2 (avoids a scipy dependency)."""
    assert d1 % 2 == 0, d1
    a, x = d2 / 2, d2 / (d2 + d1 * f)
    return x ** a * sum(math.exp(math.lgamma(a + j) - math.lgamma(a) - math.lgamma(j + 1)) * (1 - x) ** j
                        for j in range(d1 // 2))


def variance_components(df, k, log=False):
    """Variance components of a balanced variant x campaign x run table (the baseline: 4 x 3 x 3), from the ANOVA
    expected mean squares E[MS_run] = s2_run, E[MS_cxv] = s2_run + r s2_cxv, E[MS_c] = s2_run + r s2_cxv + v r s2_c
    (r runs per cell, v variants); a negative estimate is set to 0. F = MS_cxv / MS_run tests the campaign x variant
    component against the runs on ((v - 1)(c - 1), v c (r - 1)) df = (6, 24) at the baseline. log=True: on ln y,
    where sigma x 100 reads as a CV in %. -> sigmaCampaign, sigmaCampaignVariant, sigmaRun, F, df1, df2, p."""
    d = df.dropna(subset=[k])
    y = np.log(d[k].astype(float)) if log else d[k].astype(float)
    g = y.groupby([d["variant"], d["campaign"]])
    n = g.size()
    assert n.nunique() == 1, f"{k}: unbalanced cells {n.to_dict()}"
    r = int(n.iloc[0])
    m = g.mean().unstack()                                       # variant x campaign means
    v, c = m.shape
    grand, vm, cm = m.to_numpy().mean(), m.mean(axis=1), m.mean(axis=0)
    ms_run = float(((y - g.transform("mean")) ** 2).sum()) / (v * c * (r - 1))
    ms_cv = r * float(((m.sub(vm, axis=0).sub(cm, axis=1) + grand) ** 2).to_numpy().sum()) / ((v - 1) * (c - 1))
    ms_c = v * r * float(((cm - grand) ** 2).sum()) / (c - 1)
    f, df1, df2 = ms_cv / ms_run, (v - 1) * (c - 1), v * c * (r - 1)
    return {"sigmaCampaign": math.sqrt(max(0.0, (ms_c - ms_cv) / (v * r))),
            "sigmaCampaignVariant": math.sqrt(max(0.0, (ms_cv - ms_run) / r)), "sigmaRun": math.sqrt(ms_run),
            "F": f, "df1": df1, "df2": df2, "p": _f_sf(f, df1, df2)}


# ---- the supplement tables, one builder each (CLI and supplement())
def t_baseline_cells():
    """Table IV: per baseline metric and variant, n, mean, SD of the 9 runs, the 95 % CI from the 3 campaign means
    (cells()) and the campaign means C6, C7, C8."""
    b = baseline()
    rows = [{"metric": k, "variant": c["variant"], "x": c["x"], "n": c["n"], "mean": c["mean"], "sd": c["sd"],
             "ciLo": c["mean"] - c["ci"], "ciHi": c["mean"] + c["ci"],
             **{f"C{cc}": v for cc, v in c["campaigns"].items()}}
            for k, _ in BASELINE_KEYS for _, c in cells(b, k).iterrows()]
    t = pd.DataFrame(rows)
    return pd.concat([_order(t[t["metric"] == k]) for k, _ in BASELINE_KEYS], ignore_index=True)


def t_ratios():
    """ratios() of every baseline metric (log rows as ratios, memory and CPU as differences and as ratios)."""
    b = baseline()
    parts = [ratios(b, k, log).assign(metric=k, scale="ratio" if log else "difference") for k, log in BASELINE_KEYS]
    parts += [ratios(b, k).assign(metric=k, scale="ratio") for k, log in BASELINE_KEYS if not log]
    t = pd.concat(parts, ignore_index=True)
    return t[["metric", "scale", "comparison", "est", "lo", "hi", "C6", "C7", "C8"]]


def t_success(exps=tuple(SOURCES)):
    t = pd.concat([success(e).assign(exp=e) for e in exps], ignore_index=True)
    t.insert(0, "exp", t.pop("exp"))
    return t


def t_outcomes(exps=tuple(SOURCES)):
    t = pd.concat([outcomes(e).assign(exp=e) for e in exps], ignore_index=True)
    t.insert(0, "exp", t.pop("exp"))
    return t


def t_clock(exps=tuple(SOURCES)):
    parts = [t for e in exps if len(t := sensitivity_clock(e))]
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()


def t_variance():
    b = baseline()
    return pd.DataFrame([{"metric": k, "scale": "ln" if log else "linear", **variance_components(b, k, log)}
                         for k, log in BASELINE_KEYS])


SUPPLEMENT = {"baseline-cells": t_baseline_cells, "ratios": t_ratios, "finalization-success": t_success,
              "finalization-outcomes": t_outcomes, "clock-sensitivity": t_clock, "run-counts": counts,
              "variance-components": t_variance}


def _md(t):
    """A DataFrame as a GitHub Markdown table (avoids a tabulate dependency)."""
    def cell(v):
        if isinstance(v, float):
            return "" if math.isnan(v) else f"{v:.6g}"
        return str(v)
    lines = ["| " + " | ".join(map(str, t.columns)) + " |", "|" + "---|" * len(t.columns)]
    return "\n".join(lines + ["| " + " | ".join(map(cell, row)) + " |" for row in t.itertuples(index=False)]) + "\n"


def supplement(outdir):
    """Write every SUPPLEMENT table into outdir as <name>.csv (UTF-8, full precision) and <name>.md."""
    os.makedirs(outdir, exist_ok=True)
    for name, build in SUPPLEMENT.items():
        t = build()
        t.to_csv(os.path.join(outdir, name + ".csv"), index=False, encoding="utf-8")
        with open(os.path.join(outdir, name + ".md"), "w", encoding="utf-8") as fh:
            fh.write(_md(t))
        print(f"wrote {name}.csv/.md ({len(t)} rows)")


def _selfcheck():
    # 1. every cell has 3 runs per campaign (e3a/ops: per round), 9 in all
    for exp in SOURCES:
        df = runs(exp)
        n = df.groupby(["variant", "x"]).size()
        assert (n == 9).all(), f"{exp}: cells without 9 runs: {n[n != 9]}"
    # 2. the 3-run means of C8 reproduce its published E1 table (no re-run in C8)
    d = runs("e1")
    pub = published("e1", C8)
    row = pub[(pub["variant"] == "anchoring") & (pub["batch size (events)"].astype(str) == "50")].iloc[0]
    mine = d[(d["campaign"] == 8) & (d["variant"] == "anchoring") & (d["x"] == 50)]["onChainBytesPerEvent"].mean()
    assert abs(round(mine, 1) - float(row["on-chain bytes/event (B)"])) < 1e-9, (mine, row["on-chain bytes/event (B)"])
    # 3. the substitution: C7's ops Standard dispose is the re-run's value (97.1 TPS), not the clock-hit 75.7
    o = runs("ops")
    s = o[(o["campaign"] == 7) & (o["variant"] == "standard") & (o["x"] == "dispose")]
    assert len(s) == 3 and s["throughputTps"].min() > 90, s
    # 4. the model: a noiseless 2 x 2 returns its effects exactly
    t = pd.DataFrame([{"variant": v, "campaign": c, "y": 10 + 4 * a + 2 * p + 1 * a * p + c}
                      for v, (a, p) in FACTORS.items() for c in (6, 7, 8) for _ in range(3)])
    t["y"] += np.tile([0.0, 0.01, -0.01], len(t) // 3)
    f = factorial(t, "y")
    assert abs(f["anchoring"]["est"] - 4.5) < 1e-9 and abs(f["partitioning"]["est"] - 2.5) < 1e-9, f
    assert abs(f["interaction"]["est"] - 1.0) < 1e-9, f
    _selfcheck_values()
    print("c68 selfcheck ok")


def _near(x, want):
    """x prints as want (a string, a value of the paper): within 0.6 units of its last digit (the t quantiles here
    are rounded to 3 decimals)."""
    d = len(want.split(".")[1]) if "." in want else 0
    return abs(x - float(want)) <= 0.6 * 10 ** -d


def _selfcheck_values():
    """The comparisons, success rates, clock sensitivity, run counts and variance components against the paper."""
    b = baseline()
    assert len(b) == 36 and (b.groupby(["variant", "campaign"]).size() == 3).all()
    # 5. ratios at the baseline (the paper's comparison table); the geometric campaign ratio stays within 0.11 %
    #    of the ratio of the 9-run means (the numbers the text quotes)
    want = {("auditMsPerEvent", "A/S"): ("16.42", "15.86", "17.01"),
            ("auditMsPerEvent", "P/S"): ("1.017", "1.004", "1.031"),
            ("finalizationAvgS", "A/S"): ("7.613", "6.727", "8.616"),
            ("finalizationAvgS", "PA/P"): ("9.900", "9.335", "10.499"),
            ("finalizationP95S", "PA/A"): ("13.45", "11.70", "15.45"),
            ("onChainBytesPerEvent", "A/S"): ("0.02188", "0.02187", "0.02189"),
            ("totalBytes", "PA/P"): ("0.3556", "0.3551", "0.3561"), ("memMb", "A/S"): ("0.8072", "0.7482", "0.8708"),
            ("cpuPct", "PA/P"): ("0.9073", "0.8241", "0.9988")}
    for (k, comp), w in want.items():
        r = ratios(b, k).set_index("comparison").loc[comp]
        assert all(map(_near, r[["est", "lo", "hi"]], w)), (k, comp, r.to_dict(), w)
    for k, comp, w in (("memMb", "P - S", ("463.7", "431.5", "495.8")),
                       ("memMb", "A - S", ("-118.1", "-163.3", "-72.9")),
                       ("cpuPct", "PA - P", ("-5.47", "-10.81", "-0.13")),
                       ("cpuPct", "P - S", ("0.11", "-7.54", "7.76"))):
        r = ratios(b, k, log=False).set_index("comparison").loc[comp]
        assert all(map(_near, r[["est", "lo", "hi"]], w)), (k, comp, r.to_dict(), w)
    for k, log in BASELINE_KEYS:
        m = b.groupby("variant")[k].mean()
        for _, r in ratios(b, k).iterrows():
            num, den = (next(v for v, s in ABBR.items() if s == p) for p in r["comparison"].split("/"))
            assert abs(r["est"] / (m[num] / m[den]) - 1) < 1.1e-3, (k, r["comparison"])
    # 6. finalization success at the baseline and in E3a
    s = success("e1").set_index(["variant", "x"])
    for v in ("anchoring", "parallel-anchored"):
        assert s.loc[(v, 50), ["submitted", "finalized", "neverFinalized"]].tolist() == [201600, 201600, 0]
    cols = ["submitted", "finalized", "mvccInvalid", "otherFailed"]
    assert s.loc[("standard", "ref"), cols].tolist() == [201600, 201593, 7, 0]
    assert s.loc[("parallel", "ref"), cols].tolist() == [201600, 201586, 14, 0]
    s = success("e3a").set_index(["variant", "x"])
    pa = s.loc[("parallel-anchored", 1250)]
    assert pa["neverFinalized"] == 813 and pa["unitsNeverFinalized"] == 4 and pa["units"] == 9
    assert round(100 * pa["neverFinalized"] / pa["accepted"], 2) == 0.12, pa
    assert s.loc[("anchoring", 1250), "neverFinalized"] == 0
    assert s.loc[("parallel", 1000), ["mvccInvalid", "otherFailed"]].tolist() == [2058, 0]
    assert _near(s.loc[("standard", 150), "successPct"], "87.39")
    lost = s[s["neverFinalized"] > 0].reset_index()
    assert set(lost["variant"]) <= {"anchoring", "parallel-anchored"} and lost["x"].min() == 1250, lost
    # 7. clock sensitivity (CLOCK_DISTURBED)
    c = {e: sensitivity_clock(e) for e in ("e1", "e3b", "sens", "e3a", "e3c")}

    def cl(e, k, v, x):
        t = c[e]
        return t[(t["metric"] == k) & (t["variant"] == v) & (t["x"] == x)].iloc[0]
    for e, k, v, x, w_all, w_kept in (("e3b", "latencyP95S", "standard", 50, "0.614", "0.303"),
                                      ("e3b", "latencyP95S", "standard", 5, "0.299", "0.293"),
                                      ("e3b", "finalizationAvgS", "standard", 50, "0.273", "0.222"),
                                      ("e3b", "finalizationP95S", "anchoring", 50, "2.608", "2.555"),
                                      ("e3b", "finalizationAvgS", "anchoring", 5, "2.249", "2.116"),
                                      ("e3b", "finalizationP95S", "parallel", 50, "2.223", "2.160"),
                                      ("e3b", "finalizationP95S", "parallel-anchored", 5, "33.8", "28.6"),
                                      ("e3b", "finalizationP95S", "parallel-anchored", 50, "50.8", "48.7"),
                                      ("sens", "finalizationP95S", "standard", "baseline", "0.795", "0.293"),
                                      ("sens", "finalizationP95S", "standard", "endorse-all", "0.867", "0.331"),
                                      ("sens", "finalizationP95S", "anchoring", "idle-5s", "2.941", "2.572"),
                                      ("sens", "finalizationP95S", "parallel-anchored", "baseline", "35.1", "35.9"),
                                      ("sens", "finalizationP95S", "parallel-anchored", "idle-5s", "12.6", "12.4"),
                                      ("e1", "finalizationP95S", "parallel-anchored", 25, "28.5", "23.5")):
        r = cl(e, k, v, x)
        assert _near(r["meanAll"], w_all) and _near(r["meanKept"], w_kept), (e, k, v, x, r.to_dict())
    for e in ("e1", "e3b", "sens"):
        assert (c[e]["nAll"] == 9).all() and (c[e]["nKept"] == 6).all() and c[e]["ciKept"].isna().all()
        assert c[e]["C6"].isna().all() and c[e][["C7", "C8"]].notna().all().all()
    # E1: S and P (finalization, client latency, finalized TPS) and the finalization p95 of S, A, P move <= 0.5 %.
    # Not the anchored finalization means: they include the events that wait through the pause between rounds
    # (longer in C6), so they move with the paused share, Anchoring -0.05 % at N = 10 (none paused) to -4.6 % at
    # N = 100; PA's p95 up to -17.5 % (N = 25).
    e1 = c["e1"]
    direct = e1[e1["variant"].isin(["standard", "parallel"]) & (e1["metric"] != "auditMsPerEvent")]
    p95 = e1[(e1["metric"] == "finalizationP95S") & (e1["variant"] != "parallel-anchored")]
    assert len(direct) == 10 and direct["deltaPct"].abs().max() <= 0.5 and p95["deltaPct"].abs().max() <= 0.5
    am = e1[(e1["metric"] == "finalizationAvgS") & (e1["variant"] == "anchoring")].set_index("x")["deltaPct"]
    assert abs(am[10]) < 0.1 and _near(am[100], "-4.6"), am
    assert len(c["e3c"]) == 0
    a = c["e3a"]
    assert set(zip(a["variant"], a["x"])) == {("anchoring", 100), ("anchoring", 2250)} and (a["nKept"] == 8).all()
    assert _near(a[a["metric"] == "finalizationP95S"]["deltaPct"].abs().max(), "0.3") and a["ciKept"].notna().all()
    sm = sensitivity_summary(pd.concat(c.values(), ignore_index=True)).set_index(["exp", "metric"])
    assert sm.loc[("e3b", "finalizedTps"), "maxAbsPct"] <= 0.5
    assert _near(sm.loc[("e3b", "latencyP95S"), "maxAbsPct"], "50.6")
    assert _near(sm.loc[("sens", "latencyP95S"), "medianAbsPct"], "49.7")
    assert _near(sm.loc[("e1", "finalizationP95S"), "maxAbsPct"], "17.5")
    # 8. run counts of the analysed runs
    n = counts().set_index("item")["runs"]
    assert (n["analysed runs, total"], n["primary (e1, e3a, e3b, e3c, ops)"], n["sensitivity (sens)"]) == (738, 648, 90)
    assert n.index.is_unique
    assert [n[f"campaign {i}"] for i in (6, 7, 8)] == [246] * 3
    assert n["used, total"] == 99
    # 9. variance components at the baseline (F critical value 2.508 on (6, 24) df)
    for k, log, w in (("finalizationAvgS", True, ("0.0000", "0.0248", "0.0242", "4.14", "0.005")),
                      ("finalizationP95S", True, ("0.0000", "0.0238", "0.0396", "2.08", "0.093")),
                      ("auditMsPerEvent", True, ("0.0021", "0.0160", "0.0276", "2.02", "0.103")),
                      ("memMb", False, ("2.41", "3.00", "13.86", "1.14", "0.370")),
                      ("cpuPct", False, ("0.88", "1.00", "1.59", "2.19", "0.080"))):
        vc = variance_components(b, k, log)
        got = [vc[x] for x in ("sigmaCampaign", "sigmaCampaignVariant", "sigmaRun", "F", "p")]
        assert all(map(_near, got, w)) and (vc["df1"], vc["df2"]) == (6, 24), (k, vc, w)
    assert abs(_f_sf(2.508, 6, 24) - 0.05) < 5e-4
    # 10. outcomes of the submitted events in E3a = the values of the paper's E3a table
    o = outcomes("e3a").set_index(["variant", "x"])
    s = success("e3a").set_index(["variant", "x"])
    assert (o["finalizedIn"] + o["finalizedAfter"] == s["finalized"]).all()
    assert (o["neverFinalized"] == s["neverFinalized"]).all() and o["unclassified"].sum() == 91, o["unclassified"]
    cols = ["finalizedInPct", "finalizedAfterPct", "rejectedPct", "invalidPct", "unknownPct", "neverFinalizedPct"]
    for cell, w in ((("standard", 150), ("77.346", "10.041", "8.3248", "4.2589", "0.0289", "0")),
                    (("anchoring", 1500), ("62.587", "28.513", "0.1343", "0", "0", "8.7657")),
                    (("parallel", 1250), ("70.721", "3.976", "15.3207", "4.7141", "5.2682", "0")),
                    (("parallel-anchored", 1500), ("57.318", "33.518", "0.2827", "0", "0", "8.8809"))):
        assert all(map(_near, o.loc[cell, cols], w)), (cell, o.loc[cell, cols].to_dict())


def _show(t):
    print(t.to_string(index=False, float_format=lambda v: f"{v:.6g}"))


if __name__ == "__main__":
    cmd, arg = (sys.argv[1:] + [None, None])[:2]
    if sys.argv[1:] == ["split"]:   # E3a anchored latency split, cell means of 9 runs (reads every tx log)
        s = anchored_split()
        tab = pd.concat([cells(s, k).set_index(["variant", "x"])["mean"].rename(k) for k in SPLIT], axis=1)
        print(tab.sort_index().round(3).to_string())
    elif cmd == "ratios":           # the baseline comparisons, paired by campaign, 95 % CI with 2 df
        _show(t_ratios())
    elif cmd == "success":          # finalization success per cell (all experiments, or one)
        _show(t_success((arg,) if arg else tuple(SOURCES)))
    elif cmd == "outcomes":         # outcome of every submitted event per cell (reads every tx log of the stage)
        _show(t_outcomes((arg,) if arg else tuple(SOURCES)))
    elif cmd == "sens-clock":       # clock sensitivity: per experiment and metric; with an experiment, its cells
        _show(t_clock((arg,)) if arg else sensitivity_summary(t_clock()))
    elif cmd == "counts":
        _show(counts())
    elif cmd == "variance":
        _show(t_variance())
    elif cmd == "supplement" and arg:
        supplement(arg)
    else:
        _selfcheck()

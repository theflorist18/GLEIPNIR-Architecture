#!/usr/bin/env python3
"""GLEIPNIR presentation workbook: campaigns 1-5 pooled.

  py -3.11 orchestration/present.py [--out docs/results/pooled-c1-c5]

Every value is the mean and the sample SD (n - 1) over the 15 runs of a cell: 5 campaigns x 3
repetitions (e3a/ops: that cell's round in each of the 15 runs). The SD is shown, never used as an
input. The runs come from the per-campaign archives benchmark/results/campaign<N>-<date>/ through
report.py (load_manifests, data_points), so they are the numbers behind the per-campaign tables.
Writes <out>/gleipnir-results-pooled-c1-c5.xlsx: README; one sheet per table (mean and SD as Excel
formulas over the runs, native charts with +-1 SD error bars); one "<exp> runs" sheet per experiment
with the 15 run values and each campaign's own mean and SD. Stops unless every cell has exactly its
15 runs and each campaign's 3-run mean equals its published table in docs/results/campaign<N>-<date>/.
"""
import argparse
import csv
import datetime
import os
import subprocess

import yaml
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference, ScatterChart, Series
from openpyxl.chart.axis import ChartLines
from openpyxl.chart.data_source import NumDataSource, NumRef
from openpyxl.chart.error_bar import ErrorBars
from openpyxl.chart.marker import Marker
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.fill import ColorChoice, PatternFillProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.styles import Alignment, Border, Font, Side
from openpyxl.utils import get_column_letter

import report
from variant_style import VARIANT_STYLE

CAMPAIGNS = ("campaign1-20261003", "campaign2-20261005", "campaign3-20261011",
             "campaign4-20261013", "campaign5-20261016")
REPS = (0, 1, 2)
RUNS = [(c, r) for c in CAMPAIGNS for r in REPS]          # the 15 run columns, C1 r0 ... C5 r2
OUT = os.path.join(report.REPO_ROOT, "docs", "results", "pooled-c1-c5")
XLSX = "gleipnir-results-pooled-c1-c5.xlsx"
NAME = {"e1": "E1", "e2": "E2", "e3a": "E3a", "e3b": "E3b", "ops": "Ops"}
XL = dict(report.X_LABEL, ops="operation type")         # shown; report.X_LABEL stays the key of its CSVs
HEAD = {"latencyMinS": "latency min (s; clock-affected)", "anchoringDelayS": "anchoring delay (s; all batches)"}
OPS_ORDER = report.WRITE_OPS + report.READ_OPS
LATENCY = ("latencyMinS", "latencyMaxS", "latencyAvgS", "latencyP95S")
ENQUEUE = LATENCY + ("throughputTps",)
ANCHORED = ("anchoring", "parallel-anchored")
N_NOTE = "mean ± 1 SD, n = 15 runs (5 campaigns × 3)"
ENQUEUE_NOTE = ("Anchoring and Parallel-Anchored: latency and throughput are the enqueue side (the batcher answers the "
                "REST call with 202), not commit; reaching the chain is the anchoring delay.")
SUB_FLOOR = "SUB-FLOOR (400-transaction rounds of ≈ 4 s): not a steady-state benchmark result."
TABLES = [  # sheet, exp, operations (ops only), title, subtitle
    ("E1", "e1", None, "E1 — batch-size calibration",
     "X = batch size (events): Anchoring and Parallel-Anchored. Standard and Parallel are reference runs without "
     "batching (level 'ref'; long-dash lines in the charts). Steady state. " + ENQUEUE_NOTE),
    ("E2", "e2", None, "E2 — channel-count calibration",
     "X = channels (one channel per case): Parallel only. Steady state."),
    ("E3a", "e3a", None, "E3a — scalability vs send rate",
     "X = configured send rate (tx/s), all four variants; one value per round (each run sweeps every send rate). "
     "Saturation = throughput < 0.9 × send rate. Steady state. Storage, audit time and anchoring delay are measured "
     "once per run, so they are not repeated here (see E1, E3b). " + ENQUEUE_NOTE),
    ("E3b", "e3b", None, "E3b — scalability vs cases",
     "X = cases (= channels on Parallel and Parallel-Anchored), all four variants. Steady state. " + ENQUEUE_NOTE),
    ("Ops writes", "ops", report.WRITE_OPS, "Per-operation breakdown — write operations",
     SUB_FLOOR + " One value per round; writes and reads in separate tables. " + ENQUEUE_NOTE),
    ("Ops reads", "ops", report.READ_OPS, "Per-operation breakdown — read operations",
     SUB_FLOOR + " One value per round. Reads are synchronous in every variant (no enqueue), but the anchored variants "
     "answer them from the off-chain receipt store through the REST gateway, Standard and Parallel with a Fabric "
     "evaluate on a peer: not like-for-like. verify-event (anchored only) = fetch the event, recompute its Merkle "
     "branch, verify the root."),
]

FONT, BOLD = Font(name="Arial", size=10), Font(name="Arial", size=10, bold=True)
TITLE = Font(name="Arial", size=12, bold=True)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
FMT = {0: "#,##0", 1: "#,##0.0", 2: "0.00", 3: "0.000"}
DASH = {"standard": "solid", "anchoring": "dash", "parallel": "sysDot", "parallel-anchored": "dashDot"}
SYMBOL = {"o": "circle", "s": "square", "^": "triangle", "D": "diamond"}   # variant_style markers in Excel
GREY, INK, GRID = "82796A", "404040", "D9D9D9"                             # GREY = variant_style.REFERENCE_LINE


def head(k, h):
    return HEAD.get(k, h)


# ---------------------------------------------------------------- data

def load(exp):
    """-> {(variant, x, ref): {(campaign, rep): metrics}}, runs per campaign, commits per campaign."""
    cells, nruns, commits = {}, {}, {}
    for c in CAMPAIGNS:
        ms = report.load_manifests(exp, os.path.join(report.RESULTS_DIR, c))
        nruns[c] = len(ms)
        commits[c] = {((m.get("provenance") or {}).get("gitCommit") or "?")[:7] for m in ms}
        for m in ms:
            for v, x, ref, met in report.data_points(exp, [m]):
                runs = cells.setdefault((v, x, ref), {})
                assert (c, m["repetition"]) not in runs, f"{exp} {v} {x}: two runs for {c} r{m['repetition']}"
                runs[(c, m["repetition"])] = met
    for key, runs in cells.items():
        assert set(runs) == set(RUNS), f"{exp} {key}: not exactly 5 campaigns x 3 runs"
    return cells, nruns, commits


def values(runs, k):
    """The 15 run values of metric k, or None when it does not apply — never a partial set."""
    vals = [runs[rk].get(k) for rk in RUNS]
    have = [isinstance(v, (int, float)) for v in vals]
    if not any(have):
        return None
    assert all(have), f"{k}: only {sum(have)} of 15 runs have a value"
    return vals


def columns(exp, cells):
    """report.METRICS minus: e3a's send rate (= its X), the run-level metrics of the per-round tables, empty ones."""
    per_round = exp in ("e3a", "ops")
    return [(k, h, d) for k, h, d in report.METRICS
            if not (exp == "e3a" and k == "sendRateTps") and not (per_round and k in report.RUN_LEVEL_METRICS)
            and any(values(runs, k) for runs in cells.values())]


def ordered(keys, exp):
    xkey = OPS_ORDER.index if exp == "ops" else report._sort_x
    return sorted(keys, key=lambda k: (report.VARIANT_ORDER.index(k[0]), xkey(k[1]), k[2]))


def check_published(exp, cells, cols):
    """Each campaign's 3-run mean, rounded as report.py rounds it, equals its published table."""
    for c in CAMPAIGNS:
        for name in (("ops-writes", "ops-reads") if exp == "ops" else (exp,)):
            path = os.path.join(report.REPO_ROOT, "docs", "results", c, exp, f"{name}.csv")
            with open(path, encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    level = row[report.X_LABEL[exp]]
                    x = None if level == "ref" else int(level) if level.isdigit() else level
                    runs = cells[(row["variant"].replace(" (reference)", ""), x, row["variant"].endswith(" (reference)"))]
                    for k, h, d in cols:
                        mine = report.mean([runs[(c, r)].get(k) for r in REPS])
                        assert (mine is None) == (row[h] == ""), f"{path}: {row['variant']} {level} {h}"
                        assert mine is None or abs(round(mine, d) - float(row[h])) < 1e-9, \
                            f"{path}: {row['variant']} {level} {h}: {round(mine, d)} != {row[h]}"


def per_channel(exp, xs, base):
    """docs/methodology/experiments.md §7: the per-channel send rate beside every Parallel latency. A block holds at most 10
    transactions or is cut by the 2 s BatchTimeout (network/configtx/configtx.yaml)."""
    rate, ch = base["send_rate_tps"], base["channels"]
    pcs = [rate / x if exp in ("e2", "e3b") else (x if exp == "e3a" else rate) / ch for x in xs]
    span = f"{pcs[0]:g} tx/s" if len(set(pcs)) == 1 else f"{pcs[0]:g} → {pcs[-1]:g} tx/s along X"
    return (f"Parallel: per-channel send rate = send rate ÷ channels = {span}. A block holds at most 10 transactions "
            "or is cut by the 2 s BatchTimeout, so below 5 tx/s per channel the timer sets Parallel latency.")


# ---------------------------------------------------------------- workbook

def put(ws, row, col, value, font=FONT, fmt=None, align=None):
    cell = ws.cell(row=row, column=col, value=value)
    cell.font = font
    if fmt:
        cell.number_format = fmt
    if align:
        cell.alignment = align
    return cell


def label(v, ref):
    return VARIANT_STYLE[v]["label"] + (" (reference)" if ref else "")


def runs_sheet(ws, exp, cells, cols):
    """One row per (metric, variant, level): the 15 run values, then each campaign's mean and SD.
    -> {(variant, x, ref, metric): row}"""
    put(ws, 1, 1, f"{NAME[exp]} runs{' (SUB-FLOOR)' if exp == 'ops' else ''} — the 15 individual runs behind every "
                  "mean and SD", TITLE)
    put(ws, 2, 1, f"C<N> r<k> = campaign N, repetition k: benchmark/results/campaign<N>-<date>/{exp}/<variant>/<level>/"
                  "r<k>/manifest.json, read with orchestration/report.py. Right: each campaign's own mean and SD over "
                  "its 3 runs (= its table in docs/results/campaign<N>-<date>/).")
    if exp != "e2":
        put(ws, 3, 1, ENQUEUE_NOTE + (" (Writes only; reads are plain reads.)" if exp == "ops" else ""))
    hdr = ["metric", "variant", XL[exp]] + [f"C{CAMPAIGNS.index(c) + 1} r{r}" for c, r in RUNS] + [""] \
        + [f"C{i} {s}" for i in range(1, 6) for s in ("mean", "SD")]
    for j, h in enumerate(hdr, 1):
        put(ws, 4, j, h, BOLD, align=CENTER).border = Border(top=Side("medium"), bottom=Side("thin"))
    rowmap, row = {}, 5
    for k, h, d in cols:
        for v, x, ref in ordered(cells, exp):
            vals = values(cells[(v, x, ref)], k)
            if vals is None:
                continue
            put(ws, row, 1, head(k, h))
            put(ws, row, 2, label(v, ref))
            put(ws, row, 3, "ref" if x is None else x)
            for j, val in enumerate(vals, 4):
                put(ws, row, j, val, fmt=FMT[d])
            for i in range(len(CAMPAIGNS)):
                rng = f"{get_column_letter(4 + 3 * i)}{row}:{get_column_letter(6 + 3 * i)}{row}"
                put(ws, row, 20 + 2 * i, f"=AVERAGE({rng})", fmt=FMT[d])
                put(ws, row, 21 + 2 * i, f"=_xlfn.STDEV.S({rng})", fmt=FMT[d])
            rowmap[(v, x, ref, k)] = row
            row += 1
    for j in range(1, len(hdr) + 1):
        ws.column_dimensions[get_column_letter(j)].width = {1: 32, 2: 22, 3: 13}.get(j, 9)
    ws.freeze_panes = "D5"
    return rowmap


def table_sheet(ws, exp, ops, title, subtitle, cells, cols, rowmap, base):
    """The mean / SD table (formulas over the runs sheet) with its charts below."""
    runs = f"'{NAME[exp]} runs'"
    put(ws, 1, 1, title, TITLE)
    put(ws, 2, 1, subtitle)
    put(ws, 3, 1, f"Each value: mean and SD over 15 runs (5 campaigns × 3 repetitions). SD = sample standard deviation "
                  f"(n − 1), shown beside the mean and as ±1 SD error bars, never used as an input. Formulas over sheet {runs}.")
    for j, h in enumerate(["variant", XL[exp], "n (runs)"], 1):
        put(ws, 5, j, h, BOLD, align=CENTER)
        ws.merge_cells(start_row=5, start_column=j, end_row=6, end_column=j)
    for i, (k, h, d) in enumerate(cols):
        c = 4 + 2 * i
        put(ws, 5, c, head(k, h), BOLD, align=CENTER)
        ws.merge_cells(start_row=5, start_column=c, end_row=5, end_column=c + 1)
        put(ws, 6, c, "mean", BOLD, align=CENTER)
        put(ws, 6, c + 1, "SD", BOLD, align=CENTER)
    blocks, row = {}, 7   # (variant, ref) -> [first row, last row, levels]
    for v, x, ref in ordered([k for k in cells if ops is None or k[1] in ops], exp):
        put(ws, row, 1, label(v, ref))
        put(ws, row, 2, "ref" if x is None else x, align=Alignment(horizontal="right"))
        first = rowmap[(v, x, ref, "throughputTps")]
        put(ws, row, 3, f"=COUNT({runs}!D{first}:R{first})", fmt="0")
        for i, (k, h, d) in enumerate(cols):
            rr = rowmap.get((v, x, ref, k))
            for c, f in ((4 + 2 * i, "AVERAGE"), (5 + 2 * i, "_xlfn.STDEV.S")):
                if rr is None:
                    put(ws, row, c, "–", align=CENTER)
                else:
                    put(ws, row, c, f"={f}({runs}!D{rr}:R{rr})", fmt=FMT[d])
        b = blocks.setdefault((v, ref), [row, row, []])
        b[1] = row
        b[2].append(x)
        row += 1
    px = next((b[2] for (v, _), b in blocks.items() if v == "parallel"), None)
    if px and ops != report.READ_OPS:    # reads cut no block
        put(ws, 4, 1, per_channel(exp, px, base))
    last, ncol = row - 1, 3 + 2 * len(cols)
    for j in range(1, ncol + 1):
        ws.cell(5, j).border = Border(top=Side("medium"))
        ws.cell(6, j).border = Border(bottom=Side("thin"))
        ws.cell(last, j).border = Border(bottom=Side("medium"))
        ws.column_dimensions[get_column_letter(j)].width = {1: 24, 2: 12, 3: 9}.get(j, 10)
    ws.row_dimensions[5].height = 42
    charts = (bar_charts if exp == "ops" else line_charts)(ws, exp, cols, blocks, rowmap, last + 2)
    top = charts[0]
    for i, ch in enumerate(charts[1:]):
        ws.add_chart(ch, f"{'A' if i % 2 == 0 else 'H'}{top + (i // 2) * 19}")


def sd_bars(ref, color, direction="y"):
    src = str(ref)
    return ErrorBars(errDir=direction, errBarType="both", errValType="cust", noEndCap=False,
                     plus=NumDataSource(numRef=NumRef(f=src)), minus=NumDataSource(numRef=NumRef(f=src)),
                     spPr=GraphicalProperties(ln=LineProperties(solidFill=color, w=9525)))


def line(s, color, dash, width=19050, symbol=None, fill=None):
    s.smooth = False
    s.graphicalProperties.line.solidFill = color
    s.graphicalProperties.line.width = width
    s.graphicalProperties.line.dashStyle = dash
    s.marker = Marker(symbol=symbol or "none", size=7 if symbol else None)
    if symbol:
        s.marker.graphicalProperties = GraphicalProperties(solidFill=fill)
        s.marker.graphicalProperties.line.solidFill = color
    return s


def frame(ch, title, x_title, y_title):
    ch.title, ch.x_axis.title, ch.y_axis.title = title, x_title, y_title
    for t in (ch.title, ch.x_axis.title, ch.y_axis.title):
        t.overlay = False                              # left unset, Excel draws the titles on top of the plot
    ch.title.tx.rich.paragraphs[0].pPr.defRPr.sz, ch.title.tx.rich.paragraphs[0].pPr.defRPr.b = 1100, True
    ch.x_axis.delete = ch.y_axis.delete = False      # openpyxl 3.1 otherwise hides both axes in current Excel
    ch.y_axis.number_format = "General"
    ch.y_axis.majorGridlines = ChartLines(spPr=GraphicalProperties(ln=LineProperties(solidFill=GRID, w=6350)))
    ch.width, ch.height = 16, 9
    if len(ch.series) > 1:
        ch.legend.position, ch.legend.overlay = "b", False
    else:
        ch.legend = None
    return ch


def series_name(v, k, writes=True):
    """Anchored WRITES return at the batcher (REST 202): their latency and throughput are the enqueue side, not
    commits. Reads are plain reads."""
    return VARIANT_STYLE[v]["label"] + (" (enqueue)" if writes and k in ENQUEUE and v in ANCHORED else "")


def line_charts(ws, exp, cols, blocks, rowmap, top):
    """E1-E3b: one scatter-with-lines chart per report.CHART_METRICS column, one line per variant, ±1 SD bars.
    Returns [first free row, charts...]; reference lines read helper cells written under the table."""
    col = {k: 4 + 2 * i for i, (k, _, _) in enumerate(cols)}
    hc = 4              # helper values start in column D, so each label in A has room to overflow into B-C
    helper, row = {}, top
    lines = [(v, a, b, xs) for (v, ref), (a, b, xs) in blocks.items() if not ref]
    a0, b0 = lines[0][1], lines[0][2]
    if exp == "e1":     # Standard / Parallel reference: a horizontal line (± its SD) across the batch-size range
        put(ws, row, 1, "Chart helper cells — reference lines: mean at both ends, then its SD", BOLD)
        put(ws, row + 1, 1, "batch size (events)")
        put(ws, row + 1, hc, f"=MIN(B{a0}:B{b0})")
        put(ws, row + 1, hc + 1, f"=MAX(B{a0}:B{b0})")
        row += 2
        for (v, ref), (a, _, xs) in blocks.items():
            for k, h, _ in cols:
                if ref and k in report.CHART_METRICS and (v, xs[0], ref, k) in rowmap:
                    put(ws, row, 1, f"{label(v, ref)}: {head(k, h)}")
                    for j, c in enumerate((col[k], col[k], col[k] + 1, col[k] + 1)):
                        cell = f"{get_column_letter(c)}{a}"
                        put(ws, row, hc + j, f"={cell}", fmt=ws[cell].number_format)
                    helper[(v, k)] = row
                    row += 1
    elif exp == "e3a":  # y = x and the saturation threshold 0.9 x send rate
        put(ws, row, 1, "Chart helper cells — reference lines", BOLD)
        put(ws, row + 1, 1, "send rate (tx/s)")
        put(ws, row + 2, 1, "0.9 × send rate (saturation threshold)")
        for j, r in enumerate(range(a0, b0 + 1), hc):
            put(ws, row + 1, j, f"=B{r}")
            put(ws, row + 2, j, f"=0.9*B{r}", fmt="0.0")
        helper["rate"], helper["sat"], helper["n"] = row + 1, row + 2, b0 - a0 + 1
        row += 3
    charts = []
    for k, h, _ in cols:
        if k not in report.CHART_METRICS:
            continue
        log_y = k == "onChainBytesPerEvent" and exp in ("e1", "e3b")
        ch, shown = ScatterChart(scatterStyle="lineMarker"), []
        for v, a, b, xs in lines:
            if (v, xs[0], False, k) not in rowmap:
                continue
            st = VARIANT_STYLE[v]
            color = st["color"].lstrip("#")
            s = Series(Reference(ws, min_col=col[k], min_row=a, max_row=b), Reference(ws, min_col=2, min_row=a, max_row=b),
                       title=series_name(v, k))
            line(s, color, DASH[v], symbol=SYMBOL[st["marker"]], fill="FFFFFF" if st["mfc"] == "white" else color)
            s.errBars = sd_bars(Reference(ws, min_col=col[k] + 1, min_row=a, max_row=b), color)
            ch.series.append(s)
            shown.append(v)
        for v in ("standard", "parallel"):
            if (v, k) in helper:
                r, color = helper[(v, k)], VARIANT_STYLE[v]["color"].lstrip("#")
                s = Series(Reference(ws, min_col=hc, max_col=hc + 1, min_row=r),
                           Reference(ws, min_col=hc, max_col=hc + 1, min_row=top + 1), title=f"{label(v, True)}")
                line(s, color, "lgDash", 12700)
                s.errBars = sd_bars(Reference(ws, min_col=hc + 2, max_col=hc + 3, min_row=r), color)
                ch.series.append(s)
        if exp == "e3a" and k == "throughputTps":
            xs = Reference(ws, min_col=hc, max_col=hc - 1 + helper["n"], min_row=helper["rate"])
            ch.series.append(line(Series(xs, xs, title="y = x (send rate)"), GREY, "sysDot", 12700))
            ch.series.append(line(Series(Reference(ws, min_col=hc, max_col=hc - 1 + helper["n"], min_row=helper["sat"]), xs,
                                         title="0.9 × send rate (saturation threshold)"), GREY, "dash", 12700))
        if exp == "e2" and k == "throughputTps":
            v, a, b, _ = lines[0]
            ch.series.append(line(Series(Reference(ws, min_col=col["sendRateTps"], min_row=a, max_row=b),
                                         Reference(ws, min_col=2, min_row=a, max_row=b), title="send rate (configured)"),
                                  GREY, "sysDot", 12700))
        if exp == "e1":
            ch.x_axis.scaling.logBase, ch.x_axis.scaling.min = 10, 10
        if log_y:
            ch.y_axis.scaling.logBase = 10
        else:
            ch.y_axis.scaling.min = 0                     # never a truncated axis; the table holds the exact values
        ch.x_axis.majorGridlines = None
        who = f" ({VARIANT_STYLE[shown[0]]['label']})" if len(shown) == 1 else ""
        charts.append(frame(ch, f"{NAME[exp]}{who}: {head(k, h)} — {N_NOTE}",
                            XL[exp] + (", log scale" if exp == "e1" else ""), head(k, h) + (", log scale" if log_y else "")))
    return [row + 1] + charts


def bar_charts(ws, exp, cols, blocks, rowmap, top):
    """ops: clustered columns per operation, one bar per variant, ±1 SD bars — latency avg and p95."""
    col = {k: 4 + 2 * i for i, (k, _, _) in enumerate(cols)}
    cats = max(blocks.values(), key=lambda b: len(b[2]))    # verify-event exists for the anchored variants only
    charts = []
    for k, h, _ in cols:
        if k not in ("latencyAvgS", "latencyP95S"):
            continue
        ch = BarChart()
        ch.type, ch.grouping = "col", "clustered"
        for (v, _), (a, b, _) in blocks.items():
            color = VARIANT_STYLE[v]["color"].lstrip("#")
            s = Series(Reference(ws, min_col=col[k], min_row=a, max_row=b), title=series_name(v, k, ws.title == "Ops writes"))
            if v in ANCHORED:   # hatched, as their markers are hollow: green vs pink alone fails for deuteranopes
                s.graphicalProperties.pattFill = PatternFillProperties(
                    prst="wdUpDiag", fgClr=ColorChoice(srgbClr=color), bgClr=ColorChoice(srgbClr="FFFFFF"))
            else:
                s.graphicalProperties.solidFill = color
            s.graphicalProperties.line.solidFill = color
            s.errBars = sd_bars(Reference(ws, min_col=col[k] + 1, min_row=a, max_row=b), INK, None)
            ch.series.append(s)
        ch.set_categories(Reference(ws, min_col=2, min_row=cats[0], max_row=cats[1]))
        ch.y_axis.scaling.min = 0                         # a latency is never negative; SD bars stop at 0
        charts.append(frame(ch, f"{ws.title} (SUB-FLOOR): {head(k, h)} — {N_NOTE}", XL["ops"], head(k, h)))
    return [top] + charts


def readme(ws, info, base):
    git = ["git", "-C", report.REPO_ROOT]
    sha = subprocess.run(git + ["rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip() or "?"
    dirty = subprocess.run(git + ["status", "--porcelain", "--", "orchestration/present.py"],
                           capture_output=True, text=True).stdout.strip()
    per_campaign = {e: sorted(set(n.values())) for e, (n, _) in info.items()}
    commits = {c: sorted(set().union(*(cm[c] for _, cm in info.values()))) for c in CAMPAIGNS}
    lines = [
        ("GLEIPNIR benchmark results — campaigns 1–5 pooled", TITLE),
        (f"Generated {datetime.date.today():%Y-%m-%d} by orchestration/present.py (repo HEAD {sha}"
         + (", present.py not committed yet" if dirty else "") + "). Regenerate: py -3.11 orchestration/present.py", FONT),
        ("", FONT),
        ("What each value is", BOLD),
        ("• Every table value is the mean and the SD over 15 runs: 5 campaigns × 3 repetitions of the same configuration "
         "(E3a and ops: that configuration's round in each of the 15 runs).", FONT),
        ("• SD = sample standard deviation (n − 1, Excel STDEV.S) of the same 15 values. It is shown beside each mean and "
         "drawn as ±1 SD error bars; nothing is calculated from it (descriptive only, no significance tests).", FONT),
        ("• Mean and SD are Excel formulas over the 15 run values on the '… runs' sheets — click a value to see it. Those "
         "sheets also give each campaign's own mean and SD over its 3 runs (= the per-campaign tables in "
         "docs/results/campaign<N>-<date>/).", FONT),
        ("• The five campaigns are pooled for presentation (the run archives stay per campaign). "
         "Pooling puts each campaign's VM-clock bias (below) into the SD.", FONT),
        ("", FONT),
        ("Source", BOLD),
        ("• Runs: benchmark/results/<campaign>/<exp>/<variant>/<level>/r<k>/manifest.json, read with orchestration/report.py "
         "— the numbers behind the per-campaign tables (each campaign's mean is checked against its table when this file "
         "is built).", FONT),
        ("• Campaigns: " + ", ".join(f"C{i} = {c}" for i, c in enumerate(CAMPAIGNS, 1)) + ". Runs per campaign: "
         + ", ".join(f"{NAME[e]} {'/'.join(map(str, n))}" for e, n in per_campaign.items()) + ".", FONT),
        ("• Code the runs ran on (manifest provenance): "
         + "; ".join(f"C{i} {', '.join(commits[c])}" for i, c in enumerate(CAMPAIGNS, 1)) + ".", FONT),
        (f"• Operating point (benchmark/sweeps.yaml baseline): send rate {base['send_rate_tps']} tx/s, batch size "
         f"{base['batch_size']} events, {base['channels']} cases (= channels on Parallel and Parallel-Anchored); E3b goes "
         f"up to channels_max = {base['channels_max']}. These are baseline values, never 'optimal'.", FONT),
        ("", FONT),
        ("Sheets", BOLD),
        ("• " + ", ".join(t[0] for t in TABLES) + ": one table each (variant × level, mean and SD per metric, units in the "
         "headers) with its charts below — one metric per chart, one line or bar per variant, ±1 SD error bars.", FONT),
        ("• " + ", ".join(f"{NAME[e]} runs" for e in report.EXPS) + ": the 15 run values behind every mean and SD, plus "
         "each campaign's mean and SD.", FONT),
        ("", FONT),
        ("Reading the numbers", BOLD),
        ("• Send rate = the configured input (tx/s); throughput = the measured, successful-only output (TPS).", FONT),
        ("• Anchoring and Parallel-Anchored writes return at the batcher (the REST call answers 202): their latency is "
         "ENQUEUE latency and their throughput the rate the batcher accepted events — not commit latency or commit "
         "throughput; reaching the chain is the anchoring delay. The table subtitles say so and the charts label these "
         "series '(enqueue)'.", FONT),
        ("• Reads (ops reads) are synchronous in every variant, but the anchored variants answer them from the off-chain "
         "receipt store through the REST gateway, Standard and Parallel with a Fabric evaluate on a peer — read latency "
         "is not like-for-like across variants.", FONT),
        ("• Latency min / max / avg are Caliper's per-round report values, rounded to 0.01 s, so values near 0.01 s "
         "(anchored enqueue latency, reads) sit at that resolution; p95 comes from the per-transaction logs (ms). E3a and "
         "ops show one round per run; in E1, E2 and E3b a run's avg and p95 are the means of its 5 rounds and its min and "
         "max the extremes over them, so min and max cannot be compared across sheets.", FONT),
        ("• Parallel latency: a block holds at most 10 transactions or is cut by the 2 s BatchTimeout "
         "(network/configtx/configtx.yaml). Below 5 tx/s per channel (send rate ÷ channels, stated above every table "
         "with Parallel write rows) the timer cuts the blocks and sets the latency — that is why it grows with channels "
         "and falls with send rate, not host load.", FONT),
        ("• Parallel throughput includes each round's end-of-round drain (the 2 s BatchTimeout inside Caliper's window): "
         "≈ R·T/(T + 2 s) for send rate R and a T-second round. Drain-free throughput is not computed yet.", FONT),
        ("• On-chain bytes/event = OLS slope of ledger growth over every ledger write event. Storage compression = the "
         "per-event reduction in on-chain bytes vs Standard, never 1/N of total ledger size. Off-chain bytes/event "
         "(receipt store) are shown alongside, never netted.", FONT),
        ("• Anchoring delay (event enqueued → its root committed) = mean over ALL batches, including forced end-of-run "
         "batches and batches held open across the idle gap between rounds, so it reads high. A delay without forced "
         "batches is in every manifest but not tabled here.", FONT),
        ("• Failures are Fabric code 11 (MVCC_READ_CONFLICT); the anchored variants have none.", FONT),
        ("• WSL VM clock: its rate differed per VM boot and drifted within boots (−5.6 % to +9.2 %), and it was stepped "
         "every 30 s of VM time. Latency min is negative in most E1–E3b cells and not meaningful; latency max / p95, "
         "per-round throughput, anchoring delay and audit time carry this caveat.", FONT),
        ("• Caliper sometimes drops a round's first transactions; the tables do not correct for it.", FONT),
        ("• E1–E3b are steady state (≥ 10³ write events per channel); ops is SUB-FLOOR (≈ 4-s rounds), not a "
         "steady-state benchmark result.", FONT),
    ]
    for i, (text, font) in enumerate(lines, 1):
        put(ws, i, 1, text, font, align=Alignment(wrap_text=True, vertical="top"))
    ws.column_dimensions["A"].width = 150


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=OUT, help=f"output folder (default {os.path.relpath(OUT, report.REPO_ROOT)})")
    out = ap.parse_args().out
    with open(os.path.join(report.REPO_ROOT, "benchmark", "sweeps.yaml"), encoding="utf-8") as fh:
        base = yaml.safe_load(fh)["baseline"]
    wb = Workbook()
    wb.active.title = "README"
    for t in TABLES:
        wb.create_sheet(t[0])
    for exp in report.EXPS:
        wb.create_sheet(f"{NAME[exp]} runs")
    info = {}
    for exp in report.EXPS:
        cells, nruns, commits = load(exp)
        cols = columns(exp, cells)
        check_published(exp, cells, cols)
        rowmap = runs_sheet(wb[f"{NAME[exp]} runs"], exp, cells, cols)
        for sheet, texp, ops, title, subtitle in TABLES:
            if texp == exp:
                table_sheet(wb[sheet], exp, ops, title, subtitle, cells, cols, rowmap, base)
        info[exp] = (nruns, commits)
        print(f"{exp}: {len(cells)} cells x 15 runs; each campaign's means match its published table")
    readme(wb["README"], info, base)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, XLSX)
    wb.save(path)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()

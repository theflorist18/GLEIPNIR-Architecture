# Analysis scripts of the paper

These scripts compute every result table and figure of the paper from the raw data of the 738 analyzed runs of
campaigns 6 to 8. They read the run folders of the raw-data release and import the metric code of
[`orchestration/collect.py`](../../../orchestration/collect.py), which turned each run's logs into its manifest, and
[`orchestration/report.py`](../../../orchestration/report.py), which built the per-campaign tables in
[`docs/results/`](../../results/) from the manifests.

| Script | What it does |
|---|---|
| [`c68.py`](c68.py) | Loads the 738 analyzed runs; cell means, SDs and 95% CIs; the comparisons of the four variants; finalization success and the outcome of every submitted event; the clock sensitivity analysis; the run counts; the variance components. Without arguments it runs a self-check against the values of the paper. |
| [`make_tables.py`](make_tables.py) | The result tables of the paper (`tables/*.md`) |
| [`make_charts.py`](make_charts.py) | The result figures of the paper (`figures/*.png`) |
| [`export_raw.py`](export_raw.py) | Builds the raw-data release from the full archive of the benchmark (one zip file per campaign archive) |

## Requirements

Python 3.10 or later with numpy, pandas and matplotlib. The figures use Times New Roman when it is installed.

## Raw data

Download the six zip files and `SHA256SUMS.txt` from the release
[`paper-data-v1`](https://github.com/theflorist18/GLEIPNIR-Architecture/releases/tag/paper-data-v1), check them with
`sha256sum -c SHA256SUMS.txt`, and unzip them into one folder: `data/` at the root of this repository, or any folder
named in the environment variable `GLEIPNIR_DATA`. The unpacked data take about 14 GB.

Each zip file holds one campaign archive:

```
<archive>/clock.jsonl                  clock probes of the campaign (VM uptime, VM clock minus host clock)
<archive>/campaign.json                the campaign's stage history
<archive>/<exp>/<variant>/<level>/r<k>/
    manifest.json                      the metrics of the run and its rounds, written by orchestration/collect.py
    run.json                           provenance: Git commit, configuration hashes, host
    audit.json                         audit reconstruction of every case (process.hrtime durations); not in the
                                       per-operation (ops) runs
    anchoring.json                     anchored variants: per batch its leaves' enqueue times (enqueuedAtMs),
                                       openedAt, closedAt, committedAt and root status (Date.now() of the batcher)
    parallel-c<n>.yaml                 Parallel: Caliper's network configuration of the run's n case channels
    checkpoints.jsonl                  storage checkpoints (du of the named volumes) before the first round (t0) and
                                       after each round (t1 ... tN)
    rounds/<label>/round.json          the round's settings
    rounds/<label>/bench.yaml          Caliper's benchmark configuration of the round
    rounds/<label>/caliper.log         Caliper's log, with its failure messages and the round report
    rounds/<label>/report.html         Caliper's HTML report
    rounds/<label>/tx-w<k>.jsonl       one line per transaction of worker k: op, caseId, evidenceId, round,
                                       tCreate, tFinal (Date.now() in ms), latencyMs, ok, err, timed, and on the
                                       anchored variants batchId and leafIndex
```

The archives are `campaign6-20261109`, `campaign6-e3a-20261110` and `campaign6-e3c-20261111` (the repeats of
campaign 6's E3a and Scenario B on the final code), `campaign7-20261113`, `campaign7-rerun-20261115` (the three
repeat runs of campaign 7) and `campaign8-20261115`. `c68.SOURCES`, `c68.REPLACED` and `c68.manifests()` select
the 738 analyzed runs from them. The absolute path of the local checkout is replaced by `<repo>` in every file.

All latency, throughput and finalization values are differences of `Date.now()` timestamps (the VM's wall clock).
In campaign 6, the runs of E1, ops, Scenario A and the sensitivity cells ran while the guest clock was stepped and
slewed. `c68.CLOCK_DISTURBED` lists them, together with two E3a rounds of campaigns 7 and 8 that spanned a host
clock step. `python c68.py sens-clock <exp>` lists every timing cell that changes without them (without an argument
it prints a summary per experiment and metric), and `python c68.py supplement` writes the full table
`clock-sensitivity.csv`.

## Running

Paths are set with environment variables: `GLEIPNIR_DATA` (the unpacked release, default `data/` at the repository
root), `GLEIPNIR_RESULTS` (the per-campaign tables, default `docs/results/`; read by the self-check and
`make_tables.py`) and `GLEIPNIR_FIGURES` (the output folder of `make_charts.py`, default `figures/` next to the
scripts). From this folder:

```
python c68.py                       # self-check against the values of the paper ("c68 selfcheck ok")
python make_tables.py               # tables/*.md
python make_charts.py               # figures/fig_e1.png, fig_e3a.png, fig_scen.png
python make_charts.py conf_e3a conf_scen
python c68.py outcomes e3a          # the outcome of every submitted event in E3a, per cell
python c68.py sens-clock sens       # the clock sensitivity analysis of the sensitivity cells
python c68.py supplement ../tables  # the tables of the supplement, as CSV and Markdown
```

`c68.py outcomes` and the self-check read every transaction log of a stage, which takes about a minute for E3a.
On the raw-data release, `make_tables.py` writes the same tables as the paper.

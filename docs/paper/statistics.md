# Statistical method

This note describes how the paper computes its means, spreads, confidence intervals and comparisons. The
numbers come from the run manifests of campaigns 6, 7 and 8; the tables in [`tables/`](tables/) are the
machine-readable versions.

## Runs and cells

A run starts on a fresh ledger and replays the seeded trace of its cell (seed 20260922). A cell is one variant at
one level of one experiment. Each cell has nine runs: three repetitions in each of three campaigns. The value of
a run is the mean over its rounds; for a latency percentile, it is the mean of the per-round percentiles. In E3a
and in the per-operation stage, one round is one data point.

## Why the campaign is the unit of replication

The three runs of a cell inside one campaign ran on the same VM boot, back to back except in the sensitivity cells,
which ran repetition by repetition, and the stages ran in the same order in every campaign. These runs are
therefore not independent observations. In campaign 7, three runs (the per-operation run of Standard and the E3a
base ladders of Standard and Parallel) come from a later repeat session, so 22 of its cells take one data point
from that session (see [`experiment-configuration.md`](experiment-configuration.md)). At the baseline operating point,
the variation of a variant between campaigns was about as large as the variation between its runs for the mean
finalization latency (campaign × variant against runs: F = 4.14 on 6 and 24 degrees of freedom, p = 0.005).

## Cells

The paper reports the mean and the sample standard deviation (SD) of the nine runs. The SD describes the spread
of single runs. The 95% confidence interval (CI) is the Student *t* interval over the three campaign means:

    mean ± t(0.975, 2) × SD(campaign means) / √3,   t(0.975, 2) = 4.303

For three runs in each campaign, this is the exact interval for the mean of a model with a random campaign
effect: the variance of the three campaign means, divided by three, estimates the variance of the cell mean
(σ²_campaign/3 + σ²_run/9) without bias. The interval therefore covers both the variation between runs and the
variation between campaigns, with two degrees of freedom.

## Comparisons between variants

The four variants are compared as architectures, in four named pairs. They are not analyzed as a factorial
design: with anchoring, the per-case channel also sets the batch scope, so the two design choices are not
independent factors, and no main effects or interaction are estimated.

| Pair | What changes | Read as |
|---|---|---|
| Anchoring / Standard | the whole write path on one shared channel: per-event transactions become Merkle roots, plus the REST path, the batcher, the receipt store and the proof checks of the audit | anchoring as built here, on one channel |
| Parallel / Standard | one shared channel becomes one channel per case, with the per-event write path | case-level channels without anchoring |
| Parallel-Anchored / Anchoring | the channel layout and the batch scope together: one shared queue and channel become per-case queues with roots on the case channels | the per-case anchored design as a whole, not channels alone or batch scope alone |
| Parallel-Anchored / Parallel | the write path, as in Anchoring / Standard, with per-case batches | anchoring with per-case batches on case channels |

In each campaign, the three-run means of the two variants are divided. The comparison is the geometric mean of
the three campaign ratios, with a Student *t* interval with two degrees of freedom on the log scale:

    exp( mean(ln r_c) ± 4.303 × SD(ln r_c) / √3 )

Memory and CPU are compared as paired differences in their own unit, with the same *t* interval. Pairing removes
the shift that a campaign gives to both variants. The error is not pooled over the variants, because their
run-to-run variation differs strongly: the SD of the finalization p95 over nine runs is 0.13% of the mean on
Parallel and 8.3% on Parallel-Anchored.

The intervals are not adjusted for multiple comparisons. With a Bonferroni adjustment for the four comparisons of
each metric (t = 8.86), only the ratios that are already close to 1 include 1: the audit time of Parallel against
Standard and two CPU comparisons.

| Metric | Anchoring / Standard | Parallel / Standard | Parallel-Anchored / Anchoring | Parallel-Anchored / Parallel |
|---|---|---|---|---|
| Finalization latency, mean | ×7.61 [6.73, 8.62] | ×4.53 [4.18, 4.91] | ×5.89 [5.27, 6.57] | ×9.90 [9.33, 10.5] |
| Finalization latency, p95 | ×8.55 [8.14, 8.98] | ×6.93 [6.62, 7.25] | ×13.4 [11.7, 15.5] | ×16.6 [14.4, 19.2] |
| On-chain bytes per event | ×0.0219 [0.0219, 0.0219] | ×1.003 [1.003, 1.003] | ×1.26 [1.26, 1.26] | ×0.0275 [0.0275, 0.0275] |
| On- plus off-chain bytes per event | ×0.345 [0.345, 0.345] | ×1.003 [1.003, 1.003] | ×1.034 [1.033, 1.035] | ×0.356 [0.355, 0.356] |
| Audit time per event | ×16.4 [15.9, 17.0] | ×1.017 [1.004, 1.031] | ×0.248 [0.223, 0.276] | ×4.00 [3.56, 4.50] |
| Memory, difference (MB) | -118 [-163, -73] | +464 [+432, +496] | +251 [+246, +256] | -331 [-347, -314] |
| CPU, difference (percentage points) | -19.5 [-21.3, -17.7] | +0.1 [-7.5, +7.8] | +14.1 [+12.2, +16.0] | -5.5 [-10.8, -0.1] |

Rows with × are ratios (geometric mean of the three campaign ratios); the memory and CPU rows are differences, first variant minus second. Baseline operating point: 20 cases, 100 tx/s, N = 50, 36 runs. Machine-readable: [`tables/ratios.csv`](tables/ratios.csv).

## Variance components at the baseline

The table gives the components of a balanced two-level design (campaign, campaign × variant, run) at the
baseline operating point (20 cases, 100 tx/s, N = 50; 36 runs). Rows marked "ln" are on the log scale, where
SD × 100 ≈ coefficient of variation in percent.

| Metric | Scale | σ campaign | σ campaign × variant | σ run | F (6, 24 df) | p |
|---|---|---|---|---|---|---|
| Finalization latency, mean | ln | 0 | 0.0248 | 0.0242 | 4.14 | 0.005 |
| Finalization latency, p95 | ln | 0 | 0.0238 | 0.0396 | 2.08 | 0.093 |
| On-chain bytes per event | ln | 1.6e-05 | 0 | 0.0003 | 0.39 | 0.875 |
| On- plus off-chain bytes per event | ln | 9.6e-05 | 0 | 0.0007 | 0.47 | 0.824 |
| Audit time per event | ln | 0.0021 | 0.0160 | 0.0276 | 2.02 | 0.103 |
| Memory | MB | 2.41 | 3.00 | 13.86 | 1.14 | 0.370 |
| CPU | points | 0.88 | 1.00 | 1.59 | 2.19 | 0.080 |

Machine-readable: [`tables/variance-components.csv`](tables/variance-components.csv).

A mixed model with random campaign and campaign × variant effects gives the same intervals as the campaign-mean
analysis when its variance components are positive, and it cannot estimate them better from three campaigns.
When a component is estimated at zero (campaign for the timing metrics, campaign × variant for storage), such a
model moves between the two fixed analyses. The campaign-level *t* interval is the simple and honest choice.

## Clock sensitivity

All results use all 738 runs. The runs that ran with a disturbed guest clock are left out only in a separate
sensitivity analysis; see [`clock-sensitivity.md`](clock-sensitivity.md). Without them, some cells keep six runs
from two campaigns; for those, the analysis gives the mean ± SD and the two campaign means instead of a *t*
interval with one degree of freedom.

## Limits

All runs used one host, one trace and fixed Fabric settings, so the intervals describe the variation between
runs and VM boots on this host only. Three campaigns give two degrees of freedom for the variation between boots.

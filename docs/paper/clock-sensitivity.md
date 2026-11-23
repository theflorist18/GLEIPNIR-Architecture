# Guest clock disturbance and the sensitivity analysis

During campaign 6 the clock of the WSL2 guest, which every benchmark process reads, was disturbed. This note
says what happened, which clock each metric uses, which runs were affected, and how much the results change
without them. The paper keeps all 738 runs in its results and reports this analysis as a sensitivity check. The
archived runs are unchanged.

## What happened

Two time services corrected the guest clock toward different references. The network time client of the Ubuntu
guest (systemd-timesyncd) followed internet time; the time synchronization of Docker Desktop and WSL followed the
clock of the Windows host. Together they did two things:

- they **stepped the wall clock** (CLOCK_REALTIME) approximately every 30 s, mostly forward;
- they **slewed the kernel clock**, which changes the rate of the wall clock and of the monotonic clock
  (CLOCK_MONOTONIC) together.

The processor clock did not change: the TSC calibrated at 2419.200 MHz on every VM boot of campaigns 6 to 8, and
CLOCK_MONOTONIC_RAW was not slewed. Stopping the guest's network time client (`timedatectl set-ntp false`) removed
both effects in an A–B–A test: rate error −0.42% and −1.73% with the client running, +0.005% and no steps with it
stopped. The client was stopped on 2026-11-09 at 23:03, before the repeated stages of campaign 6 and before
campaigns 7 and 8. From then on, the benchmark driver refused to start a session unless the client was inactive.

| Campaign / stage | Rate error of the guest clock | Wall-clock steps (median / largest) |
|---|---|---|
| 6, E1 | 0.098% slow | 0.062 / 0.113 s |
| 6, ops | 0.392% slow | 0.121 / 0.145 s |
| 6, E3b (Scenario A) | 3.714% slow | 1.235 / 1.836 s |
| 6, sensitivity cells | 7.875% slow | 2.630 / 2.870 s |
| 6-e3a, 6-e3c, 7, 8, 7-rerun | within ±0.009% | none, except the host steps below |

After the fix, the guest clock stayed within 0.1 s of the host clock. The Windows time service stepped the host
clock three times by more than 1 s while runs were in progress, and the guest followed:

| Host step | Run in progress | Treatment |
|---|---|---|
| +1.820 s, 2026-11-11 | campaign 7, ops, Standard r0 | the run was repeated (campaign `7-rerun`) and replaced |
| +1.779 s, 2026-11-13 | campaign 7, E3a climb, Anchoring r1, 2250 tx/s round | excluded in the sensitivity analysis |
| +1.885 s, 2026-11-15 | campaign 8, E3a, Anchoring r1, 100 tx/s round | excluded in the sensitivity analysis |

## Which clock each metric uses

| Metric | Start and end stamps | Clock |
|---|---|---|
| Client latency (Caliper), per-transaction p50/p95/p99 | `Date.now()` before the submission and at the result (Caliper 0.6.0 `TxStatus`) | wall clock, one process |
| Finalization latency, Standard and Parallel | the same stamps as the client latency | wall clock, one process |
| Finalization latency, Anchoring and Parallel-Anchored | Caliper's submission stamp to the merkle-batcher's `committedAt` (`Date.now()` after the root commit) | wall clock, two processes on one kernel |
| Throughput, finalized throughput, send rate | Caliper and batcher stamps over the round | wall clock |
| Anchoring delay (batcher) | `enqueuedAt` to `committedAt`, both `Date.now()` | wall clock, one process |
| Audit time per case and per event | `process.hrtime.bigint()` around each case | monotonic clock, one process |

All processes run in one Linux kernel (the WSL2 VM), so stamps taken in different processes or containers share
one clock and need no offset correction. The durations are wall-clock differences, not monotonic durations. A
monotonic clock would not have removed the slew, because the kernel slews the monotonic clock too. Caliper's
fixed-rate controller also schedules submissions from `Date.now()`, so each forward step released a burst of about
step × send rate transactions: a real change of the offered load, not only of the measurement.

## Which runs are excluded in the sensitivity analysis

Every run that ran while the guest's network time client was active, and the two rounds with a host step:

| Experiment | Runs used in the results | Excluded in the sensitivity analysis | Left |
|---|---|---|---|
| E1 | 108 | 36 (campaign 6) | 72, from campaigns 7 and 8 |
| ops | 36 | 12 (campaign 6) | 24 |
| E3b (Scenario A) | 216 | 72 (campaign 6) | 144 |
| Sensitivity cells | 90 | 30 (campaign 6) | 60 |
| E3a | 72 | two rounds (see above) | all other rounds |
| E3c (Scenario B) | 216 | none (the repeat `6-e3c` ran with the clock fixed) | 216 |

Storage, failure counts and finalization success rates use no clock, so they keep all runs. Cells that keep six
runs from two campaigns are given as mean ± SD and the two campaign means, without a *t* interval.

## How much the results change

| Experiment | Metric | Cells changed | Runs kept per cell | Median change | Largest change (cell) |
|---|---|---|---|---|---|
| E1 | Finalization latency, mean | 12 | 6 | 1.9% | 5.2% (Parallel-Anchored, 25) |
| E1 | Finalization latency, p95 | 12 | 6 | 0.2% | 17.5% (Parallel-Anchored, 25) |
| E1 | Client latency, mean | 12 | 6 | 9.8% | 50.0% (Parallel-Anchored, 25) |
| E1 | Client latency, p95 | 12 | 6 | 2.1% | 3.9% (Parallel-Anchored, 200) |
| E1 | Finalized throughput | 12 | 6 | 0.0% | 25.7% (Parallel-Anchored, 200) |
| E1 | Audit time per event | 12 | 6 | 0.6% | 1.3% (Parallel, ref) |
| ops | Finalization latency, mean | 16 | 6 | 0.5% | 21.6% (Parallel-Anchored, transfer) |
| ops | Finalization latency, p95 | 16 | 6 | 0.2% | 22.5% (Parallel-Anchored, transfer) |
| ops | Client latency, mean | 26 | 6 | 0.4% | 28.6% (Parallel-Anchored, read-evidence) |
| ops | Client latency, p95 | 26 | 6 | 2.7% | 23.0% (Anchoring, verify-event) |
| ops | Finalized throughput | 16 | 0–6 | 1.2% | 3.2% (Parallel, transfer) |
| E3b (Scenario A) | Finalization latency, mean | 24 | 6 | 2.9% | 18.9% (Standard, 50) |
| E3b (Scenario A) | Finalization latency, p95 | 24 | 6 | 2.4% | 50.6% (Standard, 50) |
| E3b (Scenario A) | Client latency, mean | 24 | 6 | 3.1% | 100.0% (Parallel-Anchored, 40) |
| E3b (Scenario A) | Client latency, p95 | 24 | 6 | 1.8% | 50.6% (Standard, 50) |
| E3b (Scenario A) | Finalized throughput | 24 | 6 | 0.0% | 0.5% (Parallel-Anchored, 5) |
| E3b (Scenario A) | Audit time per event | 24 | 6 | 0.9% | 2.0% (Parallel-Anchored, 40) |
| Sensitivity cells | Finalization latency, mean | 10 | 6 | 1.8% | 30.6% (Standard, baseline) |
| Sensitivity cells | Finalization latency, p95 | 10 | 6 | 3.9% | 63.2% (Standard, baseline) |
| Sensitivity cells | Client latency, mean | 10 | 6 | 16.2% | 55.6% (Parallel-Anchored, endorse-all) |
| Sensitivity cells | Client latency, p95 | 10 | 6 | 49.7% | 63.2% (Standard, baseline) |
| Sensitivity cells | Finalized throughput | 10 | 6 | 0.0% | 0.3% (Parallel-Anchored, baseline) |
| Sensitivity cells | Audit time per event | 10 | 6 | 2.9% | 3.8% (Anchoring, baseline) |
| E3a | Finalization latency, mean | 2 | 8 | 0.1% | 0.1% (Anchoring, 2250) |
| E3a | Finalization latency, p95 | 2 | 8 | 0.2% | 0.3% (Anchoring, 2250) |
| E3a | Client latency, mean | 2 | 8 | 0.1% | 0.2% (Anchoring, 2250) |
| E3a | Client latency, p95 | 2 | 8 | 0.6% | 0.8% (Anchoring, 100) |
| E3a | Finalized throughput | 1 | 8 | 0.0% | 0.0% (Anchoring, 100) |
| E3a | Audit time per event | 2 | 8 | 0.1% | 0.1% (Anchoring, 100) |
| E3c (Scenario B) | all | 0 | 9 | — | no disturbed run |

Cells that change most (mean of all runs → mean without the disturbed runs):

| Cell | All runs | Without the disturbed runs |
|---|---|---|
| E3b, Standard, 50 cases, finalization p95 (s) | 0.614 | 0.303 |
| Sensitivity, Standard, 1-of-any, finalization p95 (s) | 0.795 | 0.293 |
| Sensitivity, Anchoring, 1-of-any, finalization p95 (s) | 2.80 | 2.57 |
| Sensitivity, Anchoring, idle timer, finalization p95 (s) | 2.94 | 2.57 |
| E3b, Parallel-Anchored, 5 cases, finalization p95 (s) | 33.8 | 28.6 |
| E1, Parallel-Anchored, N = 25, finalization p95 (s) | 28.5 | 23.5 |

The change is the difference of the cell means in percent. The 25.7% change of E1's finalized throughput (Parallel-Anchored, N = 200) is not a clock effect: the 150 campaign 6 runs used an older finalized-throughput estimator without the cap at the accepted rate (experiment-configuration.md, Section 9). The client latency of the anchored variants is the time to enqueue an event, a few milliseconds that Caliper reports in steps of 0.01 s, so its relative changes are large while its absolute changes stay below 10 ms. In ops, the anchored variants have a finalized throughput only in campaign 6, so none of it is kept. Where two campaigns remain, the full table gives the mean ± SD of the six kept runs and the two campaign means. Full per-cell table: [`tables/clock-sensitivity.csv`](tables/clock-sensitivity.csv).

Two effects in campaign 6 are not measurement errors of the clock:

- **Standard near saturation.** Most of its higher latency in campaign 6 is real queueing. Each forward step
  released a burst of transactions that the single channel then worked off. Removing the transactions whose
  interval contains a step lowers the p95 only a little; removing the bursts as well brings it close to campaigns
  7 and 8.
- **Parallel-Anchored's p95.** Its higher p95 in campaign 6 (Scenario A at five cases: 44.2 s against 28.7 and
  28.4 s) follows the longer pauses between rounds in campaign 6 (median 45 s against 31–32 s): the events of a
  part-filled batch wait through the pause. The same difference appears in campaign 6's E1, where the clock
  corrections were at most 0.113 s, and it disappears in the sensitivity cells, where campaign 6's pauses were not
  longer. This is performance variability of the host and the harness, not the clock.

For Anchoring and Parallel, the excess in campaign 6 is measurement error: without the transactions whose
interval contains a step, their campaign 6 values fall to those of campaigns 7 and 8.

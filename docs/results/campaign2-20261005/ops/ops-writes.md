# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 99.7 ± 0.5 | 0.107 (0.050–0.167), p95 0.157 | 5.2 ± 0.1 | 473 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| create | 3 | 100 ± 0 | 99.5 ± 0.4 | 0.107 (0.043–0.180), p95 0.158 | 5.5 ± 0.3 | 306 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| dispose | 3 | 100 ± 0 | 100.3 ± 0.4 | 0.110 (0.050–0.203), p95 0.159 | 5.6 ± 0.3 | 517 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| transfer | 3 | 100 ± 0 | 93.7 ± 10.5 | 0.110 (0.050–0.453), p95 0.156 | 5.4 ± 0.7 | 434 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.007 (0.000–0.013), p95 0.010 | 10.1 ± 0.6 | 423 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |
| create | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.000–0.077), p95 0.014 | 9.6 ± 3.1 | 305 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.3 | 0.010 (0.000–0.023), p95 0.013 | 7.5 ± 2.5 | 435 ± 18 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |
| transfer | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.010), p95 0.011 | 6.2 ± 0.5 | 391 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 76.8 ± 18.2 | 0.993 (0.070–2.653), p95 2.225 | 22.5 ± 1.6 | 780 ± 20 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5088.8 ± 0.9 | - | - | - |
| create | 3 | 100 ± 0 | 66.1 ± 0.2 | 0.913 (0.063–2.107), p95 1.715 | 22.2 ± 1.6 | 572 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5088.8 ± 0.9 | - | - | - |
| dispose | 3 | 100 ± 0 | 66.3 ± 0.1 | 0.910 (0.060–2.093), p95 1.713 | 19.3 ± 1.5 | 814 ± 31 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5088.8 ± 0.9 | - | - | - |
| transfer | 3 | 100 ± 0 | 71.7 ± 9.6 | 1.067 (0.067–2.450), p95 2.051 | 23.9 ± 0.5 | 731 ± 2 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5088.8 ± 0.9 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.007 (0.000–0.010), p95 0.010 | 24.6 ± 4.6 | 777 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |
| create | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.073), p95 0.010 | 21.9 ± 2.6 | 626 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |
| dispose | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.000–0.020), p95 0.011 | 23.9 ± 5.2 | 746 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |
| transfer | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.007 (0.000–0.037), p95 0.009 | 25.9 ± 2.5 | 739 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |

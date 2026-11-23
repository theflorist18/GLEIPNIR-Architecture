# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 99.3 ± 0.0 | 0.127 (0.060–0.183), p95 0.173 | 4.2 ± 1.4 | 481 ± 20 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| create | 3 | 100 ± 0 | 100.7 ± 2.6 | 0.123 (0.067–0.200), p95 0.177 | 5.0 ± 0.5 | 305 ± 2 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| dispose | 3 | 100 ± 0 | 99.2 ± 1.8 | 0.113 (-0.103–0.180), p95 0.168 | 6.0 ± 1.1 | 513 ± 19 | 397 ± 5 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| transfer | 3 | 100 ± 0 | 98.5 ± 0.6 | 0.123 (-0.080–0.337), p95 0.186 | 5.0 ± 1.0 | 439 ± 11 | 399 ± 2 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.7 ± 0.7 | 0.007 (0.000–0.017), p95 0.011 | 6.7 ± 2.0 | 425 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |
| create | 3 | 100 ± 0 | 100.6 ± 0.3 | 0.003 (-0.473–0.090), p95 0.019 | 10.2 ± 3.7 | 309 ± 7 | 399 ± 2 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.030), p95 0.014 | 5.2 ± 0.6 | 430 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |
| transfer | 3 | 100 ± 0 | 101.0 ± 0.3 | 0.010 (0.000–0.033), p95 0.012 | 5.6 ± 0.5 | 397 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 66.2 ± 0.2 | 0.930 (0.080–2.110), p95 1.735 | 19.8 ± 1.7 | 762 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5092.6 ± 4.2 | - | - | - |
| create | 3 | 100 ± 0 | 66.6 ± 0.5 | 0.933 (0.083–2.150), p95 1.733 | 19.0 ± 2.8 | 571 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5092.6 ± 4.2 | - | - | - |
| dispose | 3 | 100 ± 0 | 76.9 ± 18.9 | 0.720 (-0.967–2.120), p95 1.844 | 23.8 ± 3.2 | 798 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5092.6 ± 4.2 | - | - | - |
| transfer | 3 | 100 ± 0 | 69.8 ± 6.5 | 0.927 (0.073–2.107), p95 1.734 | 22.5 ± 2.0 | 712 ± 16 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5092.6 ± 4.2 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.2 ± 0.3 | 0.007 (0.000–0.010), p95 0.010 | 23.1 ± 3.3 | 774 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |
| create | 3 | 100 ± 0 | 101.7 ± 1.2 | 0.010 (0.000–0.087), p95 0.014 | 24.0 ± 3.0 | 623 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |
| dispose | 3 | 100 ± 0 | 101.7 ± 1.1 | 0.010 (0.000–0.033), p95 0.012 | 23.3 ± 2.3 | 749 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |
| transfer | 3 | 100 ± 0 | 101.3 ± 0.5 | 0.010 (0.000–0.067), p95 0.012 | 24.7 ± 1.3 | 716 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |

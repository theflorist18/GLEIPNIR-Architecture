# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 76.9 ± 19.5 | 0.123 (-0.507–1.463), p95 0.171 | 11.6 ± 5.9 | 486 ± 8 | 399 ± 2 | 0 ± 0 | 0.00 ± 0.00 | 4572.8 ± 0.3 | - | - | - |
| create | 3 | 100 ± 0 | 99.2 ± 0.2 | 0.127 (0.057–0.193), p95 0.172 | 4.4 ± 0.5 | 305 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.8 ± 0.3 | - | - | - |
| dispose | 3 | 100 ± 0 | 99.3 ± 0.3 | 0.120 (0.057–0.177), p95 0.170 | 4.6 ± 0.5 | 507 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.8 ± 0.3 | - | - | - |
| transfer | 3 | 100 ± 0 | 99.4 ± 0.3 | 0.120 (0.057–0.183), p95 0.172 | 5.0 ± 0.1 | 440 ± 2 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.8 ± 0.3 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 100.2 ± 1.0 | 0.010 (0.000–0.017), p95 0.011 | 10.7 ± 1.3 | 420 ± 6 | 397 ± 5 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |
| create | 3 | 100 ± 0 | 100.6 ± 0.8 | 0.010 (0.000–0.090), p95 0.021 | 13.2 ± 8.9 | 301 ± 10 | 399 ± 2 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.0 | 0.010 (0.000–0.020), p95 0.014 | 8.3 ± 5.4 | 422 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |
| transfer | 3 | 100 ± 0 | 100.6 ± 0.6 | 0.007 (0.000–0.020), p95 0.012 | 13.0 ± 6.9 | 390 ± 15 | 399 ± 2 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 69.6 ± 5.8 | 0.933 (0.073–2.120), p95 1.739 | 19.1 ± 3.5 | 764 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5091.9 ± 2.4 | - | - | - |
| create | 3 | 100 ± 0 | 70.2 ± 7.2 | 0.943 (-0.117–2.127), p95 1.843 | 26.6 ± 7.5 | 574 ± 3 | 397 ± 5 | 0 ± 0 | 0.00 ± 0.00 | 5091.9 ± 2.4 | - | - | - |
| dispose | 3 | 100 ± 0 | 66.3 ± 0.3 | 0.800 (-0.610–2.113), p95 1.837 | 21.3 ± 3.2 | 804 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5091.9 ± 2.4 | - | - | - |
| transfer | 3 | 100 ± 0 | 66.0 ± 0.2 | 0.930 (0.080–2.110), p95 1.733 | 21.3 ± 3.6 | 726 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5091.9 ± 2.4 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 100.3 ± 1.1 | 0.003 (-0.270–0.013), p95 0.010 | 51.0 ± 22.4 | 783 ± 10 | 397 ± 5 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |
| create | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.000–0.100), p95 0.012 | 21.7 ± 4.7 | 630 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |
| dispose | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.003–0.023), p95 0.012 | 25.8 ± 2.4 | 748 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |
| transfer | 3 | 100 ± 0 | 101.0 ± 0.6 | 0.010 (0.000–0.043), p95 0.011 | 26.8 ± 4.6 | 735 ± 2 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |

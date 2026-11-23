# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 96.3 ± 1.8 | 0.237 (0.113–0.367), p95 0.316 | 5.2 ± 0.3 | 506 ± 31 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.3 | 99.4 ± 0.4 | 0.235 ± 0.034 | 0.316 ± 0.044 | - |
| create | 3 | 100 ± 0 | 97.2 ± 0.3 | 0.247 (0.127–0.413), p95 0.339 | 5.7 ± 0.8 | 310 ± 2 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.3 | 100.1 ± 1.0 | 0.246 ± 0.018 | 0.339 ± 0.032 | - |
| dispose | 3 | 100 ± 0 | 95.5 ± 0.7 | 0.253 (0.123–0.393), p95 0.338 | 5.9 ± 0.2 | 530 ± 29 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.7 ± 0.0 | 99.3 ± 0.5 | 0.252 ± 0.013 | 0.338 ± 0.019 | - |
| transfer | 3 | 100 ± 0 | 97.2 ± 0.5 | 0.247 (0.133–0.380), p95 0.328 | 6.0 ± 1.0 | 464 ± 22 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.1 | 99.5 ± 0.6 | 0.246 ± 0.023 | 0.328 ± 0.032 | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.8 ± 0.6 | 0.007 (0.000–0.010), p95 0.011 | 10.1 ± 2.8 | 416 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 101.9 ± 0.6 | 86278.9 ± 34503.5 | 1.647 ± 0.054 | 2.587 ± 0.012 | - |
| create | 3 | 100 ± 0 | 101.6 ± 0.2 | 0.010 (0.000–0.087), p95 0.022 | 9.8 ± 3.5 | 314 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 101.8 ± 0.2 | 56525.7 ± 9335.9 | 1.736 ± 0.014 | 2.679 ± 0.019 | - |
| dispose | 3 | 100 ± 0 | 102.1 ± 1.6 | 0.010 (0.000–0.027), p95 0.013 | 9.2 ± 2.6 | 424 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 102.3 ± 1.6 | 81960.4 ± 12688.9 | 1.624 ± 0.012 | 2.572 ± 0.014 | - |
| transfer | 3 | 100 ± 0 | 101.9 ± 0.9 | 0.010 (0.000–0.010), p95 0.011 | 7.4 ± 1.4 | 401 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 102.1 ± 0.8 | 72188.9 ± 14811.8 | 1.667 ± 0.039 | 2.581 ± 0.008 | - |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 65.5 ± 0.8 | 1.017 (0.133–2.213), p95 1.822 | 23.2 ± 2.9 | 789 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.9 ± 0.5 | 107.8 ± 2.0 | 1.012 ± 0.020 | 1.822 ± 0.026 | - |
| create | 3 | 100 ± 0 | 65.9 ± 0.0 | 1.000 (0.123–2.193), p95 1.802 | 21.8 ± 3.2 | 609 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.5 ± 0.2 | 110.3 ± 1.2 | 1.001 ± 0.011 | 1.802 ± 0.013 | - |
| dispose | 3 | 100 ± 0 | 65.8 ± 0.3 | 0.990 (0.127–2.183), p95 1.791 | 21.7 ± 2.5 | 823 ± 15 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.6 ± 0.5 | 111.3 ± 0.7 | 0.990 ± 0.006 | 1.791 ± 0.007 | - |
| transfer | 3 | 100 ± 0 | 65.8 ± 0.4 | 0.997 (0.120–2.207), p95 1.814 | 24.8 ± 4.5 | 738 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.8 ± 0.9 | 112.5 ± 0.9 | 0.999 ± 0.020 | 1.814 ± 0.038 | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.8 ± 0.7 | 0.007 (0.000–0.010), p95 0.009 | 52.7 ± 3.8 | 707 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 101.9 ± 0.8 | 0.0 ± 0.0 | 3.968 ± 0.010 | 5.563 ± 0.013 | - |
| create | 3 | 100 ± 0 | 101.3 ± 0.0 | 0.010 (0.000–0.087), p95 0.011 | 20.6 ± 4.0 | 587 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 101.4 ± 0.1 | 0.0 ± 0.0 | 71.181 ± 11.238 | 72.864 ± 11.243 | - |
| dispose | 3 | 100 ± 0 | 101.9 ± 1.2 | 0.010 (0.000–0.020), p95 0.012 | 22.9 ± 3.8 | 669 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 102.0 ± 1.2 | 0.0 ± 0.0 | 51.326 ± 12.211 | 53.125 ± 12.212 | - |
| transfer | 3 | 100 ± 0 | 101.5 ± 0.2 | 0.010 (0.000–0.073), p95 0.011 | 24.6 ± 1.0 | 675 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 101.6 ± 0.2 | 0.0 ± 0.0 | 40.704 ± 3.312 | 78.980 ± 6.655 | - |

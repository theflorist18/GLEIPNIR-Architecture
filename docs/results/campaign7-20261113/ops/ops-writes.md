# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 97.4 ± 0.2 | 0.227 (0.123–0.333), p95 0.303 | 5.0 ± 0.7 | 489 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.3 ± 0.2 | 100.7 ± 0.8 | 0.225 ± 0.015 | 0.303 ± 0.028 | - |
| create | 3 | 100 ± 0 | 96.8 ± 0.5 | 0.237 (0.113–0.470), p95 0.349 | 5.6 ± 1.0 | 314 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.6 ± 0.4 | 100.8 ± 1.2 | 0.237 ± 0.009 | 0.349 ± 0.050 | - |
| dispose | 3 | 100 ± 0 | 89.7 ± 12.1 | 0.453 (0.113–0.983), p95 0.880 | 5.9 ± 1.3 | 525 ± 19 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.7 ± 0.3 | 79.3 ± 33.7 | 0.451 ± 0.373 | 0.880 ± 0.967 | - |
| transfer | 3 | 100 ± 0 | 97.4 ± 0.1 | 0.227 (0.100–0.367), p95 0.312 | 6.7 ± 0.6 | 452 ± 3 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.4 | 100.2 ± 1.0 | 0.227 ± 0.013 | 0.312 ± 0.011 | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.0 ± 0.0 | 0.010 (0.000–0.013), p95 0.011 | 6.3 ± 1.2 | 426 ± 22 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 101.2 ± 0.1 | - | 1.644 ± 0.055 | 2.589 ± 0.027 | - |
| create | 3 | 100 ± 0 | 101.5 ± 1.0 | 0.010 (0.000–0.087), p95 0.021 | 8.4 ± 2.2 | 317 ± 3 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 101.7 ± 0.9 | - | 1.765 ± 0.030 | 2.703 ± 0.026 | - |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.3 | 0.010 (0.000–0.023), p95 0.011 | 7.5 ± 4.0 | 444 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 101.3 ± 0.2 | - | 1.641 ± 0.032 | 2.574 ± 0.008 | - |
| transfer | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.000–0.013), p95 0.010 | 7.9 ± 1.8 | 411 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 101.3 ± 0.1 | - | 1.646 ± 0.046 | 2.579 ± 0.010 | - |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 65.8 ± 0.3 | 1.003 (0.120–2.213), p95 1.819 | 24.4 ± 2.0 | 777 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.3 ± 0.2 | 101.3 ± 0.2 | 1.004 ± 0.016 | 1.819 ± 0.022 | - |
| create | 3 | 100 ± 0 | 65.5 ± 0.1 | 1.007 (0.137–2.210), p95 1.805 | 24.6 ± 2.2 | 591 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.2 ± 0.0 | 101.2 ± 0.0 | 1.003 ± 0.007 | 1.805 ± 0.007 | - |
| dispose | 3 | 100 ± 0 | 65.7 ± 0.8 | 0.980 (0.127–2.177), p95 1.782 | 24.1 ± 0.7 | 808 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 102.2 ± 1.5 | 102.2 ± 1.5 | 0.980 ± 0.002 | 1.782 ± 0.004 | - |
| transfer | 3 | 100 ± 0 | 66.0 ± 0.4 | 1.000 (0.127–2.197), p95 1.803 | 26.8 ± 1.7 | 741 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 102.0 ± 0.9 | 102.0 ± 0.9 | 1.001 ± 0.000 | 1.803 ± 0.005 | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.1 ± 0.0 | 0.010 (0.000–0.017), p95 0.012 | 56.8 ± 2.6 | 712 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 101.2 ± 0.0 | - | 3.956 ± 0.005 | 5.550 ± 0.004 | - |
| create | 3 | 100 ± 0 | 101.2 ± 0.2 | 0.010 (0.000–0.090), p95 0.012 | 25.0 ± 0.6 | 568 ± 15 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 101.4 ± 0.2 | - | 35.095 ± 2.884 | 36.798 ± 2.886 | - |
| dispose | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.000–0.023), p95 0.012 | 27.8 ± 3.7 | 683 ± 21 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 101.2 ± 0.1 | - | 31.388 ± 3.464 | 33.183 ± 3.431 | - |
| transfer | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.063), p95 0.012 | 25.7 ± 1.9 | 673 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 101.2 ± 0.0 | - | 21.827 ± 1.602 | 41.231 ± 3.195 | - |

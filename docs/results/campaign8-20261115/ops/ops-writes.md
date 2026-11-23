# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 97.4 ± 1.9 | 0.227 (0.117–0.327), p95 0.302 | 6.1 ± 0.5 | 483 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 102.0 ± 0.8 | 100.2 ± 0.8 | 0.229 ± 0.019 | 0.302 ± 0.021 | - |
| create | 3 | 100 ± 0 | 96.7 ± 0.3 | 0.230 (0.130–0.350), p95 0.298 | 5.8 ± 0.4 | 312 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.3 ± 0.2 | 100.1 ± 0.1 | 0.230 ± 0.018 | 0.298 ± 0.020 | - |
| dispose | 3 | 100 ± 0 | 96.9 ± 0.6 | 0.227 (0.113–0.343), p95 0.299 | 5.7 ± 0.6 | 515 ± 17 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.1 | 99.9 ± 0.6 | 0.227 ± 0.018 | 0.299 ± 0.019 | - |
| transfer | 3 | 100 ± 0 | 97.4 ± 0.3 | 0.227 (0.110–0.337), p95 0.298 | 5.6 ± 0.7 | 443 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.7 | 99.2 ± 1.1 | 0.224 ± 0.013 | 0.298 ± 0.020 | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.3 ± 0.6 | 0.010 (0.000–0.013), p95 0.011 | 7.3 ± 1.0 | 454 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.5 ± 0.6 | - | 1.696 ± 0.019 | 2.590 ± 0.019 | - |
| create | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.000–0.080), p95 0.014 | 8.5 ± 3.8 | 316 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.2 ± 0.0 | - | 1.729 ± 0.017 | 2.675 ± 0.015 | - |
| dispose | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.023), p95 0.014 | 6.5 ± 0.6 | 455 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.3 ± 0.1 | - | 1.618 ± 0.014 | 2.573 ± 0.012 | - |
| transfer | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.000–0.017), p95 0.013 | 8.0 ± 1.9 | 413 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.2 ± 0.1 | - | 1.638 ± 0.041 | 2.574 ± 0.010 | - |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 65.7 ± 0.3 | 1.000 (0.120–2.170), p95 1.808 | 25.7 ± 1.2 | 783 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.4 ± 0.0 | - | - | - | 101.4 ± 0.4 | 101.4 ± 0.4 | 1.000 ± 0.009 | 1.808 ± 0.014 | - |
| create | 3 | 100 ± 0 | 65.9 ± 0.2 | 1.003 (0.133–2.210), p95 1.809 | 27.3 ± 0.1 | 590 ± 3 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.4 ± 0.0 | - | - | - | 101.6 ± 0.1 | 101.6 ± 0.1 | 1.005 ± 0.016 | 1.809 ± 0.017 | - |
| dispose | 3 | 100 ± 0 | 65.6 ± 0.3 | 0.983 (0.123–2.170), p95 1.787 | 23.8 ± 1.1 | 807 ± 17 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.4 ± 0.0 | - | - | - | 101.4 ± 0.3 | 101.4 ± 0.3 | 0.985 ± 0.004 | 1.787 ± 0.004 | - |
| transfer | 3 | 100 ± 0 | 66.5 ± 0.5 | 1.007 (0.133–2.183), p95 1.809 | 23.9 ± 4.7 | 734 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.4 ± 0.0 | - | - | - | 102.9 ± 1.0 | 102.9 ± 1.0 | 1.008 ± 0.015 | 1.809 ± 0.020 | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.4 ± 0.4 | 0.010 (0.000–0.017), p95 0.011 | 57.1 ± 2.8 | 706 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.5 ± 0.4 | - | 3.964 ± 0.012 | 5.561 ± 0.013 | - |
| create | 3 | 100 ± 0 | 101.7 ± 0.8 | 0.010 (0.000–0.087), p95 0.013 | 26.0 ± 5.1 | 566 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.9 ± 0.8 | - | 45.084 ± 5.914 | 46.778 ± 5.919 | - |
| dispose | 3 | 100 ± 0 | 101.7 ± 0.8 | 0.010 (0.000–0.023), p95 0.011 | 23.5 ± 2.2 | 667 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.9 ± 0.8 | - | 32.725 ± 1.724 | 34.546 ± 1.708 | - |
| transfer | 3 | 100 ± 0 | 101.3 ± 0.2 | 0.010 (0.000–0.047), p95 0.011 | 28.0 ± 1.0 | 676 ± 17 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.4 ± 0.2 | - | 22.788 ± 3.427 | 43.152 ± 6.865 | - |

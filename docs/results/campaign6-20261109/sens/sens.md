# sens — sens

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

## standard

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 99.1 ± 0.2 | 0.499 (-0.130–3.227), p95 1.800 | 57.2 ± 1.3 | 646 ± 35 | 22397 ± 3 | 3 ± 3 | 0.01 ± 0.02 | 4010.0 ± 0.3 | - | 0.065 ± 0.001 | - | 100.1 ± 0.0 | 100.0 ± 0.9 | 0.499 ± 0.082 | 1.800 ± 0.282 | 0.058 ± 0.001 |
| endorse-all | 3 | 100 ± 0 | 98.3 ± 0.7 | 0.539 (0.073–3.617), p95 1.940 | 78.6 ± 0.5 | 670 ± 32 | 22399 ± 2 | 1 ± 2 | 0.00 ± 0.01 | 5101.1 ± 0.1 | - | 0.066 ± 0.002 | - | 100.1 ± 0.0 | 99.6 ± 0.2 | 0.539 ± 0.101 | 1.940 ± 0.256 | 0.059 ± 0.002 |

## anchoring

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 99.9 ± 0.3 | 0.011 (0.000–1.617), p95 0.028 | 42.4 ± 3.0 | 517 ± 7 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 88.2 ± 0.2 | 1317.1 ± 0.6 | 1.073 ± 0.012 | 1.760 ± 0.024 | 99.9 ± 0.3 | 99.9 ± 0.4 | 1.768 ± 0.026 | 3.268 ± 0.365 | 0.958 ± 0.010 |
| endorse-all | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.013 (0.000–1.493), p95 0.033 | 43.1 ± 1.3 | 517 ± 5 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 110.2 ± 0.0 | 1321.8 ± 1.6 | 1.082 ± 0.018 | 1.728 ± 0.010 | 100.2 ± 0.0 | 99.8 ± 0.2 | 1.737 ± 0.012 | 3.033 ± 0.113 | 0.966 ± 0.016 |
| idle-5s | 3 | 100 ± 0 | 100.0 ± 0.2 | 0.013 (0.000–1.637), p95 0.044 | 43.1 ± 2.8 | 516 ± 6 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 88.6 ± 0.1 | 1313.6 ± 0.5 | 1.074 ± 0.013 | 1.698 ± 0.031 | 100.0 ± 0.2 | 100.1 ± 0.2 | 1.708 ± 0.032 | 3.680 ± 0.174 | 0.959 ± 0.012 |

## parallel

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 95.1 ± 0.6 | 1.051 (0.070–4.827), p95 2.129 | 63.8 ± 3.6 | 1096 ± 12 | 22398 ± 1 | 2 ± 1 | 0.01 ± 0.01 | 4020.4 ± 0.5 | - | 0.066 ± 0.001 | - | 100.0 ± 0.2 | 99.9 ± 0.1 | 1.051 ± 0.021 | 2.129 ± 0.008 | 0.059 ± 0.001 |
| endorse-all | 3 | 100 ± 0 | 95.1 ± 0.6 | 1.041 (0.070–4.853), p95 2.121 | 87.3 ± 6.4 | 1205 ± 7 | 22398 ± 1 | 2 ± 1 | 0.01 ± 0.00 | 5112.1 ± 0.2 | - | 0.068 ± 0.001 | - | 100.1 ± 0.1 | 100.1 ± 0.3 | 1.040 ± 0.008 | 2.121 ± 0.004 | 0.061 ± 0.001 |

## parallel-anchored

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.012 (0.000–1.423), p95 0.039 | 56.2 ± 2.2 | 741 ± 5 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 111.5 ± 0.0 | 1340.8 ± 1.2 | 0.265 ± 0.008 | 9.927 ± 0.222 | 100.2 ± 0.0 | 101.0 ± 0.6 | 9.935 ± 0.221 | 33.622 ± 1.619 | 0.237 ± 0.007 |
| endorse-all | 3 | 100 ± 0 | 99.9 ± 0.1 | 0.013 (0.000–1.700), p95 0.036 | 58.2 ± 1.8 | 746 ± 7 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.9 ± 0.0 | 1347.4 ± 1.7 | 0.263 ± 0.007 | 9.869 ± 0.038 | 99.9 ± 0.1 | 100.3 ± 0.5 | 9.877 ± 0.037 | 32.951 ± 0.375 | 0.235 ± 0.006 |
| idle-5s | 3 | 100 ± 0 | 99.9 ± 0.4 | 0.012 (0.000–1.857), p95 0.040 | 58.5 ± 0.5 | 744 ± 4 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 122.6 ± 0.0 | 1333.7 ± 0.9 | 0.268 ± 0.002 | 7.647 ± 0.041 | 99.9 ± 0.4 | 100.8 ± 1.2 | 7.654 ± 0.042 | 12.986 ± 0.109 | 0.240 ± 0.002 |

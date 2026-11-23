# sens — sens

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

## standard

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 99.7 ± 0.0 | 0.225 (0.077–0.470), p95 0.303 | 56.0 ± 1.1 | 597 ± 3 | 22399 ± 0 | 1 ± 0 | 0.00 ± 0.00 | 4009.7 ± 0.1 | - | 0.071 ± 0.002 | - | 100.1 ± 0.0 | 100.0 ± 0.0 | 0.225 ± 0.005 | 0.303 ± 0.010 | 0.063 ± 0.002 |
| endorse-all | 3 | 100 ± 0 | 99.7 ± 0.1 | 0.249 (0.090–0.583), p95 0.338 | 77.4 ± 3.9 | 624 ± 21 | 22399 ± 0 | 1 ± 0 | 0.00 ± 0.00 | 5101.2 ± 0.1 | - | 0.072 ± 0.000 | - | 100.1 ± 0.0 | 100.0 ± 0.0 | 0.250 ± 0.050 | 0.338 ± 0.049 | 0.064 ± 0.000 |

## anchoring

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.010 (0.000–0.077), p95 0.011 | 41.0 ± 1.7 | 498 ± 8 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 88.7 ± 0.1 | 1317.4 ± 0.9 | 1.183 ± 0.022 | 1.657 ± 0.043 | 100.1 ± 0.0 | 100.0 ± 0.1 | 1.660 ± 0.042 | 2.569 ± 0.001 | 1.057 ± 0.020 |
| endorse-all | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.010 (0.000–0.077), p95 0.011 | 40.2 ± 1.2 | 507 ± 3 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 110.7 ± 0.1 | 1322.2 ± 0.6 | 1.181 ± 0.014 | 1.658 ± 0.035 | 100.1 ± 0.0 | 100.0 ± 0.0 | 1.661 ± 0.035 | 2.565 ± 0.009 | 1.055 ± 0.012 |
| idle-5s | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.010 (0.000–0.073), p95 0.011 | 40.1 ± 0.5 | 496 ± 4 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.2 ± 0.0 | 1314.0 ± 1.5 | 1.185 ± 0.010 | 1.545 ± 0.013 | 100.1 ± 0.0 | 100.0 ± 0.0 | 1.549 ± 0.013 | 2.573 ± 0.010 | 1.058 ± 0.009 |

## parallel

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 95.8 ± 0.0 | 0.992 (0.073–2.300), p95 2.072 | 57.6 ± 1.7 | 1075 ± 6 | 22398 ± 1 | 2 ± 1 | 0.01 ± 0.00 | 4022.1 ± 0.1 | - | 0.072 ± 0.001 | - | 100.1 ± 0.0 | 100.0 ± 0.0 | 0.992 ± 0.002 | 2.072 ± 0.005 | 0.065 ± 0.001 |
| endorse-all | 3 | 100 ± 0 | 95.8 ± 0.0 | 0.995 (0.073–2.267), p95 2.075 | 71.9 ± 1.6 | 1181 ± 5 | 22398 ± 0 | 2 ± 0 | 0.01 ± 0.00 | 5113.6 ± 0.1 | - | 0.073 ± 0.000 | - | 100.2 ± 0.0 | 100.0 ± 0.0 | 0.994 ± 0.000 | 2.075 ± 0.002 | 0.065 ± 0.000 |

## parallel-anchored

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.003 (0.000–0.077), p95 0.009 | 53.2 ± 0.6 | 746 ± 5 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 111.5 ± 0.0 | 1340.4 ± 0.6 | 0.286 ± 0.002 | 9.920 ± 0.229 | 100.1 ± 0.0 | 100.1 ± 0.0 | 9.923 ± 0.229 | 35.176 ± 1.979 | 0.255 ± 0.002 |
| endorse-all | 3 | 100 ± 0 | 100.2 ± 0.1 | 0.002 (0.000–0.080), p95 0.009 | 53.8 ± 1.5 | 739 ± 1 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.9 ± 0.0 | 1348.9 ± 1.5 | 0.287 ± 0.003 | 9.872 ± 0.185 | 100.2 ± 0.1 | 100.1 ± 0.1 | 9.874 ± 0.185 | 34.682 ± 1.527 | 0.257 ± 0.003 |
| idle-5s | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.005 (0.000–0.077), p95 0.010 | 54.0 ± 1.0 | 744 ± 5 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 122.6 ± 0.0 | 1333.1 ± 0.6 | 0.306 ± 0.028 | 7.399 ± 0.001 | 100.1 ± 0.0 | 100.1 ± 0.0 | 7.401 ± 0.001 | 12.427 ± 0.002 | 0.273 ± 0.025 |

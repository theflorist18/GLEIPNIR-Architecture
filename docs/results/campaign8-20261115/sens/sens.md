# sens — sens

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

## standard

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 99.8 ± 0.0 | 0.204 (0.077–0.513), p95 0.283 | 56.2 ± 2.6 | 627 ± 29 | 22399 ± 1 | 1 ± 1 | 0.00 ± 0.00 | 4009.6 ± 0.2 | - | 0.070 ± 0.001 | - | 100.2 ± 0.0 | 100.0 ± 0.0 | 0.204 ± 0.015 | 0.283 ± 0.014 | 0.063 ± 0.001 |
| endorse-all | 3 | 100 ± 0 | 99.7 ± 0.0 | 0.231 (0.083–0.590), p95 0.323 | 76.4 ± 2.9 | 651 ± 29 | 22399 ± 0 | 1 ± 0 | 0.00 ± 0.00 | 5101.2 ± 0.1 | - | 0.071 ± 0.002 | - | 100.1 ± 0.0 | 100.0 ± 0.0 | 0.229 ± 0.009 | 0.323 ± 0.013 | 0.063 ± 0.002 |

## anchoring

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 100.2 ± 0.1 | 0.009 (0.000–0.073), p95 0.011 | 39.9 ± 0.9 | 499 ± 7 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 88.6 ± 0.1 | 1316.1 ± 1.5 | 1.225 ± 0.097 | 1.639 ± 0.016 | 100.2 ± 0.1 | 100.0 ± 0.1 | 1.642 ± 0.016 | 2.567 ± 0.008 | 1.094 ± 0.087 |
| endorse-all | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.009 (0.000–0.073), p95 0.011 | 41.2 ± 1.5 | 511 ± 7 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 110.7 ± 0.0 | 1321.5 ± 0.5 | 1.168 ± 0.010 | 1.644 ± 0.006 | 100.1 ± 0.0 | 100.0 ± 0.1 | 1.647 ± 0.006 | 2.566 ± 0.002 | 1.043 ± 0.009 |
| idle-5s | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.010 (0.000–0.070), p95 0.011 | 40.6 ± 0.2 | 495 ± 7 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.2 ± 0.1 | 1312.9 ± 1.2 | 1.185 ± 0.024 | 1.554 ± 0.020 | 100.1 ± 0.0 | 100.0 ± 0.1 | 1.557 ± 0.020 | 2.571 ± 0.005 | 1.058 ± 0.022 |

## parallel

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 95.7 ± 0.1 | 0.995 (0.073–2.273), p95 2.073 | 59.6 ± 0.8 | 1077 ± 9 | 22399 ± 1 | 1 ± 1 | 0.01 ± 0.00 | 4022.1 ± 0.1 | - | 0.072 ± 0.000 | - | 100.1 ± 0.0 | 100.0 ± 0.0 | 0.995 ± 0.003 | 2.073 ± 0.004 | 0.064 ± 0.000 |
| endorse-all | 3 | 100 ± 0 | 95.8 ± 0.0 | 0.995 (0.080–2.287), p95 2.074 | 73.1 ± 1.4 | 1178 ± 8 | 22398 ± 1 | 2 ± 1 | 0.01 ± 0.00 | 5113.7 ± 0.1 | - | 0.076 ± 0.007 | - | 100.1 ± 0.0 | 100.0 ± 0.0 | 0.995 ± 0.003 | 2.074 ± 0.003 | 0.068 ± 0.006 |

## parallel-anchored

| sensitivity cell | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.004 (0.000–0.077), p95 0.009 | 52.5 ± 0.8 | 739 ± 4 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 111.5 ± 0.0 | 1341.3 ± 0.4 | 0.294 ± 0.003 | 10.071 ± 0.355 | 100.1 ± 0.0 | 100.1 ± 0.0 | 10.074 ± 0.355 | 36.576 ± 3.107 | 0.262 ± 0.003 |
| endorse-all | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.003 (0.000–0.080), p95 0.010 | 54.2 ± 0.6 | 744 ± 6 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.9 ± 0.0 | 1347.3 ± 1.9 | 0.284 ± 0.001 | 9.893 ± 0.269 | 100.1 ± 0.0 | 100.1 ± 0.0 | 9.896 ± 0.269 | 34.908 ± 2.180 | 0.254 ± 0.001 |
| idle-5s | 3 | 100 ± 0 | 100.1 ± 0.0 | 0.008 (0.000–0.100), p95 0.009 | 54.5 ± 1.1 | 744 ± 5 | 22400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 122.6 ± 0.0 | 1334.3 ± 0.7 | 0.288 ± 0.004 | 7.396 ± 0.002 | 100.1 ± 0.0 | 100.1 ± 0.0 | 7.399 ± 0.002 | 12.425 ± 0.001 | 0.257 ± 0.003 |

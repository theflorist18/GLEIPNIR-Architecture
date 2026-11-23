# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 87.6 ± 12.6 | 0.250 (0.050–0.870), p95 0.776 | 5.9 ± 1.0 | 471 ± 3 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| create | 3 | 100 ± 0 | 99.7 ± 0.4 | 0.113 (0.050–0.167), p95 0.161 | 5.4 ± 0.8 | 296 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| dispose | 3 | 100 ± 0 | 99.3 ± 0.3 | 0.113 (0.053–0.183), p95 0.159 | 5.7 ± 0.5 | 503 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| transfer | 3 | 100 ± 0 | 98.6 ± 1.4 | 0.140 (0.070–0.217), p95 0.199 | 5.8 ± 0.0 | 426 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.3 ± 0.3 | 0.010 (0.000–0.013), p95 0.010 | 8.1 ± 2.8 | 421 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |
| create | 3 | 100 ± 0 | 94.1 ± 6.4 | 0.033 (0.000–0.397), p95 0.146 | 8.9 ± 5.3 | 302 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.030), p95 0.013 | 7.1 ± 0.8 | 432 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |
| transfer | 3 | 100 ± 0 | 100.9 ± 0.0 | 0.010 (0.000–0.010), p95 0.011 | 7.3 ± 1.5 | 399 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 66.0 ± 0.2 | 0.920 (0.067–2.103), p95 1.724 | 23.2 ± 0.6 | 764 ± 15 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.2 | - | - | - |
| create | 3 | 100 ± 0 | 60.0 ± 6.2 | 1.023 (0.070–2.700), p95 2.146 | 23.1 ± 1.1 | 559 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.2 | - | - | - |
| dispose | 3 | 100 ± 0 | 66.0 ± 0.1 | 0.913 (0.067–2.103), p95 1.715 | 22.7 ± 1.3 | 798 ± 25 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.2 | - | - | - |
| transfer | 3 | 100 ± 0 | 63.6 ± 4.4 | 0.923 (0.067–2.357), p95 1.724 | 23.2 ± 1.0 | 722 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.2 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.010), p95 0.010 | 25.3 ± 0.7 | 773 ± 1 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |
| create | 3 | 100 ± 0 | 96.6 ± 6.8 | 0.027 (0.000–0.117), p95 0.075 | 26.1 ± 2.3 | 619 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |
| dispose | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.020), p95 0.011 | 24.9 ± 1.5 | 766 ± 23 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |
| transfer | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.037), p95 0.010 | 25.7 ± 2.0 | 733 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |

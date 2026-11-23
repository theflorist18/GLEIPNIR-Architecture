# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 97.3 ± 6.4 | 0.007 (0.000–0.010), p95 0.009 | 5.8 ± 0.2 | 510 ± 16 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| read-trail | 3 | 100 ± 0 | 97.5 ± 6.2 | 0.010 (0.000–0.260), p95 0.009 | 4.7 ± 1.5 | 503 ± 15 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.017 (0.000–0.310), p95 0.038 | 6.0 ± 0.3 | 454 ± 24 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |
| read-trail | 3 | 100 ± 0 | 94.1 ± 6.2 | 0.013 (0.000–0.260), p95 0.015 | 6.1 ± 0.1 | 450 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |
| verify-event | 3 | 100 ± 0 | 101.2 ± 0.4 | 0.010 (0.010–0.063), p95 0.016 | 5.4 ± 0.5 | 471 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.0 ± 0.6 | 1436.8 ± 3.6 | - | 1.506 ± 0.087 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.017), p95 0.009 | 22.4 ± 1.0 | 811 ± 22 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.2 | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.013), p95 0.009 | 23.5 ± 2.2 | 806 ± 28 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.2 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.000–0.010), p95 0.010 | 25.6 ± 2.2 | 809 ± 17 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.000–0.010), p95 0.009 | 24.0 ± 2.9 | 828 ± 19 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |
| verify-event | 3 | 100 ± 0 | 101.2 ± 0.3 | 0.010 (0.010–0.063), p95 0.013 | 23.8 ± 2.2 | 835 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.4 ± 4.7 | 1431.9 ± 1.9 | - | 11.778 ± 0.359 |

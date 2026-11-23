# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.5 ± 0.4 | 0.010 (0.000–0.017), p95 0.010 | 5.2 ± 0.4 | 516 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.013), p95 0.010 | 4.9 ± 1.5 | 518 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.1 ± 0.3 | 0.010 (0.000–0.013), p95 0.012 | 5.6 ± 0.5 | 426 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |
| read-trail | 3 | 100 ± 0 | 101.2 ± 0.2 | 0.010 (0.000–0.010), p95 0.011 | 5.2 ± 0.4 | 437 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |
| verify-event | 3 | 100 ± 0 | 101.4 ± 0.6 | 0.010 (0.010–0.077), p95 0.017 | 5.7 ± 0.8 | 470 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.1 ± 0.3 | 0.010 (0.000–0.017), p95 0.009 | 22.4 ± 1.4 | 806 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.2 ± 0.4 | 0.010 (0.000–0.013), p95 0.009 | 21.5 ± 2.4 | 804 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.013), p95 0.010 | 23.9 ± 2.6 | 815 ± 16 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |
| read-trail | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.000–0.010), p95 0.010 | 25.2 ± 1.1 | 823 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |
| verify-event | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.010–0.070), p95 0.015 | 26.6 ± 1.0 | 840 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |

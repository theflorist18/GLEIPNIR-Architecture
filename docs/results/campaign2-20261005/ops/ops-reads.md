# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 96.4 ± 7.9 | 0.010 (0.000–0.017), p95 0.009 | 5.4 ± 0.1 | 517 ± 19 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| read-trail | 3 | 100 ± 0 | 92.9 ± 14.7 | 0.007 (0.000–0.313), p95 0.009 | 4.8 ± 0.5 | 515 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.007 (0.000–0.013), p95 0.010 | 6.3 ± 0.8 | 426 ± 24 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.000–0.013), p95 0.010 | 5.3 ± 1.0 | 433 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |
| verify-event | 3 | 100 ± 0 | 100.8 ± 0.1 | 0.010 (0.010–0.063), p95 0.016 | 5.6 ± 0.7 | 469 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.4 ± 0.8 | 1433.8 ± 0.3 | - | 1.790 ± 0.194 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 100.1 ± 1.5 | 0.010 (0.000–0.010), p95 0.008 | 22.6 ± 1.1 | 820 ± 25 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5088.8 ± 0.9 | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.007 (0.000–0.013), p95 0.009 | 19.3 ± 2.7 | 816 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5088.8 ± 0.9 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.4 ± 0.8 | 0.007 (0.000–0.010), p95 0.009 | 23.7 ± 0.7 | 825 ± 6 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |
| read-trail | 3 | 100 ± 0 | 101.2 ± 0.1 | 0.003 (0.000–0.010), p95 0.008 | 21.8 ± 4.7 | 829 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |
| verify-event | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.010–0.060), p95 0.013 | 25.4 ± 1.5 | 836 ± 2 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 134.2 ± 6.3 | 1428.0 ± 1.6 | - | 12.761 ± 0.850 |

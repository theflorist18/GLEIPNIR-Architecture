# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.6 ± 0.6 | 0.003 (-0.230–0.017), p95 0.009 | 6.6 ± 1.0 | 512 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |
| read-trail | 3 | 100 ± 0 | 100.9 ± 0.0 | 0.010 (0.000–0.010), p95 0.011 | 5.0 ± 0.1 | 514 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.1 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 100.5 ± 1.1 | 0.007 (-0.283–0.020), p95 0.011 | 5.6 ± 0.7 | 422 ± 13 | 397 ± 5 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |
| read-trail | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.007 (-0.287–0.013), p95 0.011 | 5.9 ± 1.6 | 411 ± 16 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |
| verify-event | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.010–0.077), p95 0.017 | 5.3 ± 0.5 | 476 ± 15 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.7 ± 1.4 | 1436.6 ± 4.4 | - | 1.378 ± 0.288 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.2 ± 0.2 | 0.010 (0.000–0.013), p95 0.009 | 21.1 ± 1.8 | 799 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5092.6 ± 4.2 | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.000–0.010), p95 0.009 | 20.7 ± 1.3 | 804 ± 7 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5092.6 ± 4.2 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.2 ± 0.2 | 0.007 (0.000–0.017), p95 0.009 | 22.3 ± 3.9 | 826 ± 30 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |
| read-trail | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.010), p95 0.010 | 24.0 ± 4.4 | 815 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |
| verify-event | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.010–0.073), p95 0.014 | 24.9 ± 1.3 | 833 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 133.7 ± 3.4 | 1426.4 ± 2.1 | - | 14.291 ± 3.770 |

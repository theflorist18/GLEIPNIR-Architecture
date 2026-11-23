# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.2 ± 0.3 | 0.007 (0.000–0.023), p95 0.010 | 5.1 ± 0.3 | 517 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.8 ± 0.3 | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.5 | 0.010 (0.000–0.010), p95 0.011 | 4.8 ± 0.2 | 520 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.8 ± 0.3 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 100.2 ± 1.2 | 0.007 (-0.293–0.013), p95 0.012 | 5.9 ± 1.4 | 416 ± 29 | 397 ± 5 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |
| read-trail | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.000–0.013), p95 0.012 | 5.4 ± 0.0 | 428 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |
| verify-event | 3 | 100 ± 0 | 101.0 ± 0.3 | 0.010 (0.010–0.080), p95 0.017 | 5.3 ± 1.0 | 459 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.8 ± 1.4 | 1435.6 ± 3.5 | - | 1.504 ± 0.188 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.1 ± 0.3 | 0.010 (0.000–0.020), p95 0.009 | 21.2 ± 6.5 | 814 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5091.9 ± 2.4 | - | - | - |
| read-trail | 3 | 100 ± 0 | 100.6 ± 0.6 | 0.010 (0.000–0.017), p95 0.011 | 26.5 ± 2.8 | 807 ± 14 | 399 ± 2 | 0 ± 0 | 0.00 ± 0.00 | 5091.9 ± 2.4 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.013), p95 0.010 | 20.4 ± 1.0 | 842 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |
| read-trail | 3 | 100 ± 0 | 101.2 ± 0.4 | 0.010 (0.000–0.010), p95 0.010 | 21.0 ± 6.0 | 829 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |
| verify-event | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.010–0.077), p95 0.015 | 25.0 ± 0.7 | 843 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 139.7 ± 6.6 | 1431.4 ± 3.3 | - | 12.764 ± 1.636 |

# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.3 ± 0.1 | 0.010 (0.000–0.080), p95 0.008 | 5.5 ± 1.8 | 550 ± 33 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.4 ± 0.0 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.3 ± 0.1 | 0.010 (0.000–0.047), p95 0.009 | 6.1 ± 0.6 | 554 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.2 | - | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.2 ± 0.2 | 0.010 (0.000–0.010), p95 0.010 | 6.5 ± 0.1 | 419 ± 28 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 101.3 ± 0.2 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 102.1 ± 1.1 | 0.010 (0.000–0.013), p95 0.011 | 5.4 ± 1.7 | 425 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 102.3 ± 1.0 | - | - | - | - |
| verify-event | 3 | 100 ± 0 | 101.0 ± 0.3 | 0.010 (0.010–0.070), p95 0.017 | 6.1 ± 0.7 | 456 ± 26 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.7 ± 0.6 | 1435.1 ± 2.0 | - | 1.542 ± 0.113 | 101.3 ± 0.3 | - | - | - | - |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.5 ± 0.7 | 0.007 (0.000–0.037), p95 0.008 | 22.0 ± 6.1 | 829 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.6 ± 0.7 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.2 ± 0.4 | 0.003 (0.000–0.010), p95 0.008 | 22.7 ± 1.8 | 824 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.4 ± 0.3 | - | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.4 ± 0.1 | 0.003 (0.000–0.010), p95 0.008 | 23.9 ± 2.1 | 736 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 101.5 ± 0.1 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.3 ± 0.3 | 0.010 (0.000–0.010), p95 0.008 | 23.1 ± 2.1 | 727 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 101.4 ± 0.2 | - | - | - | - |
| verify-event | 3 | 100 ± 0 | 101.2 ± 0.2 | 0.010 (0.010–0.070), p95 0.015 | 22.7 ± 1.4 | 738 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 161.1 ± 9.0 | 1431.4 ± 2.4 | - | 25.461 ± 1.483 | 101.5 ± 0.1 | - | - | - | - |

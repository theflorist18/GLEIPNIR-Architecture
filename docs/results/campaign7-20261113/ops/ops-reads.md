# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.000–0.013), p95 0.010 | 6.7 ± 0.2 | 534 ± 18 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.2 ± 0.1 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.3 ± 0.4 | 0.010 (0.000–0.010), p95 0.009 | 4.7 ± 0.7 | 536 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.5 ± 0.4 | - | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.2 ± 0.4 | 0.007 (0.000–0.010), p95 0.010 | 5.3 ± 1.4 | 443 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 101.4 ± 0.3 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.010), p95 0.010 | 6.3 ± 1.7 | 438 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 101.3 ± 0.2 | - | - | - | - |
| verify-event | 3 | 100 ± 0 | 102.6 ± 2.2 | 0.013 (0.010–0.113), p95 0.060 | 5.5 ± 1.2 | 481 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 90.0 ± 0.7 | 1435.3 ± 0.8 | - | 1.798 ± 0.092 | 102.9 ± 2.2 | - | - | - | - |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.3 ± 0.3 | 0.010 (0.000–0.010), p95 0.009 | 22.9 ± 3.8 | 809 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.4 ± 0.3 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.4 ± 0.6 | 0.010 (0.000–0.010), p95 0.009 | 22.7 ± 5.2 | 807 ± 16 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - | 101.5 ± 0.7 | - | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.6 ± 0.6 | 0.010 (0.000–0.010), p95 0.010 | 23.7 ± 2.2 | 742 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 101.8 ± 0.5 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 102.8 ± 2.1 | 0.010 (0.000–0.010), p95 0.010 | 25.2 ± 2.1 | 746 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 102.8 ± 2.1 | - | - | - | - |
| verify-event | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.010 (0.010–0.070), p95 0.015 | 24.7 ± 1.5 | 741 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 166.3 ± 7.3 | 1428.9 ± 2.5 | - | 15.963 ± 1.045 | 101.4 ± 0.2 | - | - | - | - |

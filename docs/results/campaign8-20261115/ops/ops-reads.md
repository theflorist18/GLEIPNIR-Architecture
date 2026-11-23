# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.5 ± 1.0 | 0.010 (0.000–0.013), p95 0.010 | 6.1 ± 0.6 | 524 ± 9 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.7 ± 1.0 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.4 | 0.010 (0.000–0.010), p95 0.011 | 5.4 ± 1.2 | 525 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - | 101.3 ± 0.3 | - | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.000–0.010), p95 0.012 | 6.7 ± 1.1 | 444 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.3 ± 0.2 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.3 | 0.010 (0.000–0.013), p95 0.011 | 6.5 ± 0.6 | 445 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.3 ± 0.2 | - | - | - | - |
| verify-event | 3 | 100 ± 0 | 101.5 ± 1.0 | 0.010 (0.010–0.073), p95 0.018 | 6.4 ± 0.4 | 487 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 91.1 ± 1.5 | 1435.3 ± 3.1 | - | 1.641 ± 0.096 | 101.8 ± 1.1 | - | - | - | - |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.3 ± 0.2 | 0.010 (0.000–0.013), p95 0.009 | 24.0 ± 1.2 | 815 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.4 ± 0.0 | - | - | - | 101.4 ± 0.2 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.1 ± 0.2 | 0.007 (0.000–0.010), p95 0.009 | 24.6 ± 2.4 | 819 ± 13 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.4 ± 0.0 | - | - | - | 101.2 ± 0.1 | - | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.000–0.010), p95 0.011 | 24.9 ± 1.4 | 744 ± 14 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.2 ± 0.2 | - | - | - | - |
| read-trail | 3 | 100 ± 0 | 101.4 ± 0.4 | 0.007 (0.000–0.010), p95 0.009 | 24.8 ± 2.4 | 737 ± 17 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.5 ± 0.4 | - | - | - | - |
| verify-event | 3 | 100 ± 0 | 100.9 ± 0.1 | 0.010 (0.010–0.067), p95 0.016 | 27.2 ± 0.2 | 735 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 159.7 ± 6.8 | 1431.2 ± 4.7 | - | 17.338 ± 1.167 | 101.2 ± 0.0 | - | - | - | - |

# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 1 | 100 | 94.9 | 0.230 (0.110–0.460), p95 0.349 | 6.1 | 496 | 400 | 0 | 0.00 | 4572.6 | - | - | - | 101.1 | 99.1 | 0.235 | 0.349 | - |
| create | 1 | 100 | 97.1 | 0.220 (0.110–0.310), p95 0.292 | 5.8 | 318 | 400 | 0 | 0.00 | 4572.6 | - | - | - | 101.2 | 100.2 | 0.221 | 0.292 | - |
| dispose | 1 | 100 | 97.1 | 0.220 (0.110–0.420), p95 0.297 | 6.7 | 528 | 400 | 0 | 0.00 | 4572.6 | - | - | - | 101.2 | 100.8 | 0.222 | 0.297 | - |
| transfer | 1 | 100 | 99.8 | 0.220 (0.120–0.310), p95 0.295 | 7.1 | 450 | 400 | 0 | 0.00 | 4572.6 | - | - | - | 104.2 | 100.3 | 0.224 | 0.295 | - |

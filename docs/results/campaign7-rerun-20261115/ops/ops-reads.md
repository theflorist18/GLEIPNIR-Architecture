# ops — ops-reads

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s), audit time per event (ms) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) | measured send rate (tx/s) | finalized throughput (TPS) | finalization latency avg (s) | finalization latency p95 (s) | audit time per event (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| read-evidence | 1 | 100 | 101.1 | 0.010 (0.000–0.010), p95 0.008 | 5.3 | 527 | 400 | 0 | 0.00 | 4572.6 | - | - | - | 101.2 | - | - | - | - |
| read-trail | 1 | 100 | 100.9 | 0.010 (0.000–0.020), p95 0.011 | 6.3 | 531 | 400 | 0 | 0.00 | 4572.6 | - | - | - | 101.1 | - | - | - | - |

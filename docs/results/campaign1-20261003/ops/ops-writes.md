# ops — ops-writes

mean ± SD over repetitions; throughput is successful-only; latency avg/min/max are Caliper's, p95 from per-transaction logs (mean of per-round p95); the latency column shows means only — the SDs are in the CSV.

One row per round. on-chain bytes/event (B), off-chain bytes/event (B), audit time per case (s), anchoring delay (s) are measured once per RUN, so the same value repeats on every row of a run — they are not per-row measurements.

## standard

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 99.5 ± 0.3 | 0.120 (0.060–0.193), p95 0.166 | 5.6 ± 0.3 | 475 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - |
| create | 3 | 100 ± 0 | 99.5 ± 0.4 | 0.123 (0.057–0.183), p95 0.169 | 5.4 ± 0.3 | 301 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - |
| dispose | 3 | 100 ± 0 | 99.5 ± 0.4 | 0.120 (0.060–0.197), p95 0.172 | 5.2 ± 0.9 | 507 ± 1 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - |
| transfer | 3 | 100 ± 0 | 99.2 ± 0.1 | 0.120 (0.057–0.200), p95 0.168 | 5.0 ± 0.5 | 432 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 4572.5 ± 0.0 | - | - | - |

## anchoring

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.010), p95 0.011 | 7.8 ± 2.9 | 423 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |
| create | 3 | 100 ± 0 | 101.5 ± 0.6 | 0.010 (0.000–0.083), p95 0.018 | 10.4 ± 4.2 | 306 ± 8 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.2 | 0.010 (0.000–0.027), p95 0.013 | 7.9 ± 2.5 | 441 ± 10 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |
| transfer | 3 | 100 ± 0 | 101.1 ± 0.3 | 0.010 (0.000–0.010), p95 0.011 | 5.7 ± 0.7 | 392 ± 5 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 89.6 ± 1.4 | 1439.0 ± 2.2 | - | 1.657 ± 0.101 |

## parallel

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 65.8 ± 0.6 | 0.927 (0.070–2.130), p95 1.731 | 20.8 ± 4.2 | 770 ± 4 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - |
| create | 3 | 100 ± 0 | 66.1 ± 0.2 | 0.927 (0.077–2.153), p95 1.725 | 23.1 ± 0.9 | 575 ± 3 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - |
| dispose | 3 | 100 ± 0 | 66.1 ± 0.3 | 0.920 (0.067–2.103), p95 1.725 | 20.8 ± 0.9 | 797 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - |
| transfer | 3 | 100 ± 0 | 65.9 ± 0.4 | 0.920 (0.070–2.120), p95 1.724 | 22.1 ± 1.8 | 730 ± 1 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 5089.3 ± 0.0 | - | - | - |

## parallel-anchored

| operation | reps (n) | send rate (tx/s) | throughput (TPS) | latency (s): avg (min–max), p95 | CPU (%, sum of container avgs) | memory (MB, sum of container avgs) | success (n) | failure (n) | failure rate (%) | on-chain bytes/event (B) | off-chain bytes/event (B) | audit time per case (s) | anchoring delay (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| access | 3 | 100 ± 0 | 101.1 ± 0.1 | 0.010 (0.000–0.013), p95 0.011 | 27.2 ± 1.1 | 774 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |
| create | 3 | 100 ± 0 | 101.6 ± 0.7 | 0.010 (0.000–0.090), p95 0.013 | 25.1 ± 3.9 | 625 ± 12 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |
| dispose | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.023), p95 0.012 | 26.3 ± 3.0 | 743 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |
| transfer | 3 | 100 ± 0 | 101.0 ± 0.1 | 0.010 (0.000–0.043), p95 0.011 | 25.2 ± 4.2 | 729 ± 11 | 400 ± 0 | 0 ± 0 | 0.00 ± 0.00 | 137.0 ± 1.8 | 1433.3 ± 2.2 | - | 12.418 ± 0.542 |

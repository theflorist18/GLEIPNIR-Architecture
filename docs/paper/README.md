# Paper supplement

This folder supplements the paper *GLEIPNIR: Storage, Audit, and Finalization Trade-offs in Four Hyperledger
Fabric Chain-of-Custody Architectures*. It holds the details that the paper only summarizes.

| File | Contents | Paper section |
|---|---|---|
| [`experiment-configuration.md`](experiment-configuration.md) | Every setting of the 738 analyzed runs: host and software, network, load generator, workload, stages, campaigns, archives, run counts, and the clock condition of each stage | Methodology |
| [`statistics.md`](statistics.md) | How means, spreads, confidence intervals and the comparisons between variants are computed, with the baseline comparisons and the variance components | Statistical analysis, results at the baseline |
| [`clock-sensitivity.md`](clock-sensitivity.md) | The guest clock disturbance of campaign 6, the time source of every metric, and the timing results without the affected runs | Experimental environment, statistical analysis, reproducibility |
| [`tables/`](tables/) | The tables behind these documents, as CSV and Markdown | — |
| [`scripts/`](scripts/) | The scripts that compute every table and figure of the paper from the raw data | — |

## Tables

| Table | Contents |
|---|---|
| `baseline-cells` | The four variants at the baseline operating point (20 cases, 100 tx/s, N = 50): mean, SD, 95% CI and the three campaign means of each metric |
| `ratios` | The four comparisons A/S, P/S, PA/A and PA/P at the baseline, paired by campaign, with 95% CIs and the per-campaign values |
| `finalization-success` | Submitted, accepted, finalized and never-finalized events, MVCC-invalid and other failures, and the finalization success rate of every cell of every experiment |
| `finalization-outcomes` | The outcome of every submitted event of every cell: finalized inside or after the send window, rejected, failed validation, commit status unknown, accepted but never finalized, or unclassified (failures without a complete Caliper log line), as pooled counts and as the mean and SD of the shares of the submitted events |
| `clock-sensitivity` | Every timing cell that changes without the clock-disturbed runs: the all-run mean, the mean without those runs, and the change |
| `run-counts` | The 738 analyzed runs by experiment and archive, the replaced and unused runs, and the runs outside the analysis |
| `variance-components` | The campaign, campaign × variant and run components of each baseline metric, with the F test |

Abbreviations: S Standard, A Anchoring, P Parallel, PA Parallel-Anchored. Metric names in the CSV files are the
keys of the run manifests: `finalizationAvgS` and `finalizationP95S` (finalization latency, s), `latencyAvgS`
and `latencyP95S` (client latency, s), `finalizedTps`, `onChainBytesPerEvent`, `totalBytes` (on- plus off-chain
bytes per event), `auditMsPerEvent`, `memMb` and `cpuPct`. The columns `C6`, `C7` and `C8` hold the campaign
means.

The per-campaign result tables and charts are in [`docs/results/`](../results/).

## Raw data

The raw data of the 738 analyzed runs are attached to the release
[`paper-data-v1`](https://github.com/theflorist18/GLEIPNIR-Architecture/releases/tag/paper-data-v1) of this
repository, one zip file per campaign archive (888 MB in all, with `SHA256SUMS.txt`). Each run folder holds the
files as the benchmark wrote them, with the absolute path of the local checkout replaced by `<repo>`: the run manifest, the per-transaction logs with Caliper's submission and
completion timestamps, the per-batch enqueue, close and root-commit timestamps of the merkle-batcher, Caliper's
logs, the audit times (except in the per-operation runs) and the storage checkpoints. Each archive also holds the
clock probes of its campaign.
[`scripts/README.md`](scripts/README.md) explains how to recompute every table and figure from them.

The records of the superseded runs, of the earlier design (campaigns 1 to 5), of the smoke test, the pilots, and
the crash and tamper tests are available from the authors on reasonable request.

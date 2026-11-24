# Experiment configuration

## 1. Purpose

This document supplements the method section of the paper. It lists every setting of the 738 benchmark
runs that the paper analyzes: the host and software, the Fabric network, the load generator, the workload,
the experiment stages, the campaigns and their archives, and the clock condition of each stage. Each value
names the file that sets or records it. All paths are relative to the repository root. The result tables
and charts of each campaign archive are in `docs/results/<archive>/<stage>/`, for example
`docs/results/campaign8-20261115/e1/e1.md`. Section 7 lists which archive feeds which stage. The
statistical method is in [statistics.md](statistics.md). The analysis of the runs with a disturbed clock is
in [clock-sensitivity.md](clock-sensitivity.md).

The run folders (`benchmark/results/`) are not committed. They hold the run manifests, the per-transaction
logs and the Caliper logs, and `orchestration/report.py` builds the tables in `docs/results/` from them. The run
folders of the 738 analyzed runs are attached to the release `paper-data-v1` of this repository (see
[README.md](README.md)). The Git commits recorded in the manifests are from the development history; the files
of this repository match commit 7cf8620, and the blob hashes in the manifests' `provenance.configShas` equal those
of the network files, the compose files and `benchmark/sweeps.yaml` here.
Every run manifest records the Git commit, the blob hashes of the network files, the hash of
`benchmark/sweeps.yaml`, the Caliper version, binding and connector, the Fabric image tag, the host's core
count and memory, the run's controls and, for the stages that replay a trace, the trace hash and
parameters.

Abbreviations: S = Standard, A = Anchoring, P = Parallel, PA = Parallel-Anchored. N = events per Merkle
batch. r0, r1 and r2 are the three repetitions of a cell in one campaign. Times are the host's local time
(UTC+7). The run manifests record `startedAt` and `finishedAt` in UTC.

## 2. Host and software

All runs used one laptop. Docker Desktop ran the containers in a WSL2 virtual machine (VM), and the
benchmark tools ran in the Ubuntu distribution of the same VM. The campaign driver recorded the environment
at the start of every session and once after the last session of each archive: 22 records for the six
archives of Section 7. Every value in the table below that comes from these records is the same in all 22
of them.

| Item | Value | Source |
|---|---|---|
| Host | Lenovo Legion Pro 5 16IRX8 laptop | host system information |
| Processor | Intel Core i9-13900HX, 24 cores, 32 threads | host system information |
| Host memory | 16 GiB | host system information |
| Host system | Windows 11 Home Single Language, version 26H2, build 26300.9711 | environment records |
| Virtual machine | WSL 2.4.12 (WSL2), kernel 5.15.167.4-microsoft-standard-WSL2, memory limit 10 GB (`.wslconfig`: `memory=10GB`), clock source TSC | environment records |
| Resources seen by the runs | 32 virtual processors, 9.7 GiB memory | `provenance.host` of every run manifest (`cores: 32`, `memGb: 9.7`) |
| Guest system | Ubuntu 22.04.5 LTS | environment records |
| Containers | Docker Desktop 4.38.0, Docker Engine 27.5.1, Compose 2.32.4 | environment records (Engine, Compose); installed Docker Desktop |
| Blockchain | Hyperledger Fabric 2.5.15 (peer, orderer and tools images), Fabric CA 1.5.19 | `network/compose/.env` (`FABRIC_TAG`, `TOOLS_TAG`, `CA_TAG`); environment records |
| Ordering, state | Raft with three orderers, GoLevelDB | `network/configtx/configtx.yaml`, `network/core.yaml` |
| Chaincode | Go, built with the `golang:1.25.5` image, run as a service | `chaincode/evidence/Dockerfile`, `network/core.yaml` |
| API gateway client library | `@hyperledger/fabric-gateway` 1.11.0, `@grpc/grpc-js` 1.14.4 | `gateway/package.json`, `gateway/package-lock.json` |
| Load generator | Hyperledger Caliper 0.6.0 (`caliper-cli`, `caliper-core`, `caliper-fabric`); the binding installs `@hyperledger/fabric-gateway` 1.5.0 and `@grpc/grpc-js` 1.10.3 | `benchmark/package.json`, `benchmark/README.md`, environment records |
| Node.js | 20.19 in the service images (`node:20.19-alpine`; `node:20.19-slim` for the case registry); 20.19.6 with npm 10.8.2 in the guest, for Caliper and the audit harness | service Dockerfiles; environment records |
| Python | 3.10.12 in the guest, for `orchestration/experiment.py`, `collect.py` and `report.py`; 3.11 on the Windows host, for the campaign driver | environment records; campaign driver |
| Fabric CA client | 1.5.19 in the guest | environment records |

The root README lists Docker Engine 29.5.2 as its tested version. Every analyzed run used Engine 27.5.1.

Every analyzed run used the same images. The image IDs recorded at the start of campaign 6 are the same in
all 22 environment records:

| Image | ID |
|---|---|
| `hyperledger/fabric-peer:2.5.15` | `c48323777139` |
| `hyperledger/fabric-orderer:2.5.15` | `72697d099f45` |
| `hyperledger/fabric-tools:2.5.15` | `07e585dff06b` |
| `hyperledger/fabric-ca:1.5.19` | `344c5ba9393b` |
| `gleipnir-ccaas-evidence:latest` (chaincode server) | `cc63bb811ae2` |
| `gleipnir-gateway:latest` (API gateway) | `2f40545742b8` |
| `gleipnir-merkle-batcher:latest` | `bf6da3b7f49a` |
| `gleipnir-receipt-store:latest` | `152f65dfd4a4` |
| `gleipnir-verification:latest` | `e61cdae4091f` |

## 3. Network under test

### 3.1 Topology and variants

All four variants run on one Fabric network (`network/compose/compose-net.yaml`). Two peer organizations,
Org1MSP and Org2MSP, run one peer each (`peer0.org1.example.com`, `peer0.org2.example.com`). Three orderers
of a third organization, OrdererMSP, run Raft (`orderer0`, `orderer1`, `orderer2`). Each organization has
one Fabric CA, used only to enroll the crypto material (`network/compose/compose-ca.yaml`,
`network/crypto/registerEnroll.sh`). One chaincode server container, `ccaas-evidence`, serves both peers.
TLS is on for every peer and orderer. The containers have no CPU or memory limits of their own.

| Variant | Channels | Write path of a custody event | Batch scope |
|---|---|---|---|
| Standard | one shared channel, `coc-main` | one transaction per event, from Caliper's Fabric connector to `peer0.org1` | none |
| Anchoring | `coc-main` | Caliper's REST connector to the API gateway, which queues the event in the merkle-batcher; one `CommitAnchorRoot` transaction per batch, on `coc-main` | one shared queue |
| Parallel | one channel per case (`case-001`, `case-002`, ...) | as Standard, on the channel of the case | none |
| Parallel-Anchored | one channel per case | as Anchoring, with one queue per case; each root on the channel of its case | one queue per case |

On Standard and Anchoring, all cases share `coc-main`. On Parallel and Parallel-Anchored, the case count of
a cell is also its channel count. Every transaction and every ledger read enters the network at
`peer0.org1`. Caliper's Fabric
connector and the API gateway both connect to it as `User1` of Org1MSP
(`benchmark/networks/connection-org1.yaml`; `PEER_ENDPOINT` and `CRYPTO_PATH` in
`network/compose/compose-services.yaml`).

### 3.2 Channel and chaincode setup

Every run starts on a fresh ledger. Before each run, `orchestration/reset-network.sh` removes the ledger,
receipt-store and verification-metric volumes, starts the stack for the variant, creates the run's
channels and commits the chaincode with the run's endorsement policy. Each channel goes through these steps
(`orchestration/lib.sh`):

1. `configtxgen -outputBlock` writes the genesis block from the `AppChannel` profile.
2. `osnadmin channel join` adds the channel on the admin endpoint of each of the three orderers, through
   the channel participation API. The script requires HTTP 201 from each orderer. There is no system
   channel, and the orderers start with `BootstrapMethod: none` (`network/orderer.yaml`).
3. `peer channel join` adds both peers.
4. The script waits until the channel's Raft cluster has a leader.
5. Both organizations approve the chaincode, and Org1 commits it with the run's endorsement policy.

The chaincode is `evidence`, version 1.0, sequence 1 (`orchestration/lib.sh`). It has four custody
operations: `CreateEvidence`, `TransferCustody`, `AccessLog` and `DisposeEvidence`. `CommitAnchorRoot`
writes one Merkle root and its leaf count for each batch of the anchored variants. `ReadEvidence`,
`GetAuditTrail` and `ReadAnchorRoot` are the reads (`chaincode/evidence/contract.go`).

### 3.3 Settings and limits

| Setting | Value | File and key |
|---|---|---|
| Orderer type | `etcdraft`, three consenters (`orderer0:7050`, `orderer1:8050`, `orderer2:9050`) | `network/configtx/configtx.yaml`: `Orderer.OrdererType`, `Profiles.AppChannel.Orderer.EtcdRaft` |
| Block cutting, every channel | `BatchTimeout` 2 s, `MaxMessageCount` 10, `AbsoluteMaxBytes` 99 MB, `PreferredMaxBytes` 512 KB | `network/configtx/configtx.yaml`: `Orderer.BatchTimeout`, `Orderer.BatchSize` |
| Capabilities | Channel V2_0, Orderer V2_0, Application V2_5 | `network/configtx/configtx.yaml`: `Capabilities` |
| Anchor peers | `peer0.org1.example.com:7051` and `peer0.org2.example.com:9051` in every channel's genesis block, so that a peer's gateway can find the other organization's peer | `network/configtx/configtx.yaml`: `Organizations[].AnchorPeers` |
| Channel participation | enabled on every orderer | `network/compose/compose-net.yaml`: `ORDERER_CHANNELPARTICIPATION_ENABLED` |
| World state | GoLevelDB | `network/core.yaml`: `ledger.state.stateDatabase`; `network/compose/compose-net.yaml`: `CORE_LEDGER_STATE_STATEDATABASE` |
| Chaincode runtime | chaincode as a service through `ccaas_builder`; the peers dial `ccaas-evidence:9999` with a 10 s dial timeout and without TLS | `network/core.yaml`: `chaincode.externalBuilders`; `orchestration/lib.sh`: `package_ccaas` |
| Chaincode execute timeout | 300 s | `network/compose/compose-net.yaml`: `CORE_CHAINCODE_EXECUTETIMEOUT` (overrides the 30 s of `network/core.yaml`) |
| Endorsement policy | 1-of-any, `OR('Org1MSP.peer','Org2MSP.peer')`, in every run except the 2-of-2 sensitivity cell, which uses `AND('Org1MSP.peer','Org2MSP.peer')`; set when the chaincode is committed on each channel | `orchestration/lib.sh`: `endorsement_policy`; `benchmark/sweeps.yaml`: `endorsement.policy`, `sensitivity.endorse-all` |
| Peer gateway concurrency limit | 3250 requests in flight at code 7cf8620; 500 (the value of the Fabric 2.5.15 sample `core.yaml`) at code 931dbd8, which ran the campaign 6 stages that were not repeated (E1, ops, E3b, sensitivity) | `network/core.yaml`: `peer.limits.concurrency.gatewayService` |
| Other peer limits | `endorserService` 2500 and `deliverService` 2500 concurrent requests; gateway `endorsementTimeout` 30 s, `broadcastTimeout` 30 s, `dialTimeout` 2 min; gRPC messages up to 100 MB | `network/core.yaml`: `peer.limits.concurrency`, `peer.gateway`, `peer.maxRecvMsgSize`, `peer.maxSendMsgSize` |
| Orderer limits | cluster `SendBufferSize` 100; gRPC messages up to 100 MB | `network/orderer.yaml`: `General.Cluster.SendBufferSize`, `General.MaxRecvMsgSize`, `General.MaxSendMsgSize` |
| API gateway deadlines, for its own Fabric calls (the anchored variants' root commits and the reads it serves) | evaluate 5 s, endorse 15 s, submit 5 s, commit status 60 s | `gateway/src/fabric.js` |

None of the Caliper logs of campaign 6's E1, ops, E3b and sensitivity stages shows a refusal by the peer
gateway's concurrency limit, which was 500 in those stages.

### 3.4 Off-chain services

The API gateway runs for every variant. The merkle-batcher, the receipt store and the verification service
run only for Anchoring and Parallel-Anchored (Compose profiles in `network/compose/compose-services.yaml`).

| Service | Behavior during the runs | Source |
|---|---|---|
| API gateway (`gleipnir-gateway`) | REST entry point of the anchored variants. It answers HTTP 202 once the merkle-batcher has queued an event, and it commits each root sent by the merkle-batcher with `CommitAnchorRoot` | `gateway/src/`, `network/compose/compose-services.yaml` |
| merkle-batcher | Keeps the open batch of each scope in process memory only. It closes a batch at N events (`BATCH_SIZE`), at the idle timer (`BATCH_IDLE_MS`, 0 = off), at the age timer (`BATCH_FLUSH_MS`, 0 = off) or at the flush after the run's last round. The age timer is off in every run, and the idle timer is off except in the idle-5s cell. A closed batch's receipts are written to the receipt store (each write retried once), and its root is sent to the API gateway once, without a retry | `services/merkle-batcher/src/index.js`; `orchestration/experiment.py` sets `BATCH_SIZE`, `BATCH_FLUSH_MS`, `BATCH_IDLE_MS` and a fresh `BATCH_EPOCH` per run |
| Receipt store | One JSON file per event: leaf hash, sibling path, batch reference and a copy of the event. It is deliberately not hardened | `services/receipt-store/src/`, volume `receipt-data` |
| Verification service | Verifies one event against its on-chain root. The ops stage uses it in the `verify-event` round | `services/verification/src/` |

### 3.5 Recorded configuration hashes

Each run manifest records the Git blob hash of six network files and of `benchmark/sweeps.yaml`. The 738
analyzed runs used two sets:

| File | Code 931dbd8 (150 runs) | Code 7cf8620 (588 runs) |
|---|---|---|
| `network/configtx/configtx.yaml` | `d3d4a78` | `d3d4a78` |
| `network/core.yaml` | `ddc0795` | `996dc4a` |
| `network/orderer.yaml` | `d9b08c2` | `d9b08c2` |
| `network/compose/compose-net.yaml` | `1b94fdd` | `1b94fdd` |
| `network/compose/compose-ca.yaml` | `c8519cb` | `c8519cb` |
| `network/compose/compose-services.yaml` | `216a2cf` | `216a2cf` |
| `benchmark/sweeps.yaml` | `0d0cfd4` | `ff4fe2f` |

## 4. Load generator

| Setting | Value | Source |
|---|---|---|
| Tool | Hyperledger Caliper 0.6.0 | `benchmark/package.json`; `provenance.caliper.version` in every manifest |
| Binding | `npx caliper bind --caliper-bind-sut fabric:fabric-gateway` (`npm run bind`), Caliper's peer-gateway connector | `benchmark/README.md`, `benchmark/package.json`; `provenance.caliper.binding` |
| Launch | one `npx caliper launch manager` per round, with the round's rendered benchmark configuration (`bench.yaml`) and network configuration | `orchestration/experiment.py`, `orchestration/rounds.py` |
| Rate controller | `fixed-rate`, with `tps` set to the configured send rate of the round; a worker does not wait for a commit before its next submission | `orchestration/rounds.py`; `benchmark/README.md` |
| Workers | 4 local worker processes; 16 in E3a | `benchmark/sweeps.yaml`: `workers`, `e3a.workers`; `controls.workers` in every manifest |
| Connector for Standard and Parallel | Caliper's Fabric connector, identity `User1` of Org1MSP, peer `grpcs://localhost:7051` (`peer0.org1`); network configuration `benchmark/networks/coc-main.yaml` for Standard, and a rendered configuration with the case channels for Parallel | `benchmark/networks/`, `orchestration/rounds.py`; `provenance.caliper.connector: fabric` |
| Connector for Anchoring and Parallel-Anchored | the REST connector `benchmark/connectors/rest/index.js`, one HTTP request per event to the API gateway at `http://localhost:3000`; a write counts as successful at HTTP 202 | `benchmark/networks/rest-gateway.yaml`; `provenance.caliper.connector: rest` |
| Transaction deadline of the Fabric connector | 60 s for each call (endorse, submit, commit status, evaluate), Caliper's default `caliper-fabric-timeout-invokeorquery`, not changed | Caliper 0.6.0 default configuration |
| Resource monitor | Caliper's docker monitor, sampling every 5 s: the three orderers, the two peers, `ccaas-evidence` and `gleipnir-gateway`, plus `gleipnir-merkle-batcher`, `gleipnir-receipt-store` and `gleipnir-verification` on the anchored variants | `benchmark/sweeps.yaml`: `monitor.interval_s`; `orchestration/rounds.py` |
| Per-transaction log | one JSON line per transaction, with Caliper's own create and final timestamps | `benchmark/workload/lib/txlog.js` |

## 5. Workload

The workload is a synthetic chain-of-custody trace. `benchmark/trace/generate.js` writes it from fixed
parameters with a seeded mulberry32 generator. The output is a pure function of the parameters, and every
run manifest records the trace hash and parameters. At each level, all four variants replay the same
trace. The one-channel trace (Standard, Anchoring) and the per-case-channel trace (Parallel,
Parallel-Anchored) of a level differ only in `caseId`, the channel routing key. We checked this item by
item for six trace shapes, from 5 to 100 cases and including both E3a shapes.

| Setting | Value | Source |
|---|---|---|
| Seed | 20260922 | `benchmark/sweeps.yaml`: `seed` |
| Evidence items per case | 20 | `workload.evidence_per_case` |
| Write events per case and round | 224 in E1, E3b, E3c and the sensitivity cells; 1,500 in E3a's base ladder (100 to 1000 tx/s); 3,752 in E3a's climb (1250 to 2500 tx/s) | `workload.events_per_case_per_round`, `e3a.events_per_case_per_round`, `e3a.climb.min_send_s`; `trace.params` in every manifest |
| Rounds per run | 5 in E1, E3b, E3c and the sensitivity cells; 8 in an E3a base-ladder run; 6 in an E3a climb run | `workload.rounds`; `e3a.send_rates_tps`, `e3a.climb.send_rates_tps` |
| Operation mix | one CreateEvidence per item, all in the first round; then TransferCustody and AccessLog drawn at weights 0.15 and 0.85; DisposeEvidence ends half of the items (`dispose_fraction` 0.5), all in the last round | `workload.mix`; `benchmark/README.md` |
| Payload | 256 B of deterministic filler on CreateEvidence; its SHA-256 becomes the record's integrity proof, and the filler itself never reaches the ledger | `workload.payload_bytes`; `benchmark/README.md` |
| Head-operation spacing | inside a round, a TransferCustody or DisposeEvidence sits at least 110 items after the same item's previous CreateEvidence or TransferCustody in its worker's sequence (7 in the E0 smoke trace) | `HEAD_GAP` in `benchmark/trace/generate.js`; `trace.params.headGap` |
| Cases audited | every case of the run (`min(audit_cases, cases)`; `audit_cases` is 100 at code 7cf8620 and 50 at code 931dbd8, never below the case count of a run) | `workload.audit_cases`; `controls.auditCases` in every manifest |

The reason for 224 events per case and round: 224 is a multiple of 4, so every case count of the grids
divides evenly among the 4 workers (the generator requires `cases × events per case and round ÷ workers`
to be a whole number). A round is then also long enough that the 2 s block timer at its end does not read
as saturation (`benchmark/sweeps.yaml`, comments on `workload.events_per_case_per_round` and
`ramp.events_per_case_per_round`). With five rounds, a case receives 1,120 write events per run on
average, and the least-loaded channel of every analyzed run still received more than the steady-state
floor of 1,000 (Section 6.2).

E3a uses larger rounds. A base-ladder round holds 30,000 transactions at 20 cases: 300 s of sending at
100 tx/s and 30 s at 1000 tx/s. A climb round holds at least 30 s of sending at the top rate of
2500 tx/s (`e3a.climb.min_send_s` = 30). That is 3,750 events per case, rounded up to 3,752 so that each
of the 16 workers gets a whole slice (`20 × 3,752 ÷ 16` = 4,690; `orchestration/experiment.py`).

Operation counts of the traces (from the trace files):

| Trace | Transactions | CreateEvidence | TransferCustody | AccessLog | DisposeEvidence |
|---|---|---|---|---|---|
| 20 cases, 5 rounds of 224 events per case, 4 workers (E1, E3b, sensitivity) | 22,400 | 400 | 3,344 | 18,456 | 200 |
| 20 cases, 8 rounds of 1,500, 16 workers (E3a base ladder) | 240,000 | 400 | 36,187 | 203,205 | 208 |
| 20 cases, 6 rounds of 3,752, 16 workers (E3a climb) | 450,240 | 400 | 67,701 | 381,931 | 208 |

With 16 workers, each worker owns 25 items and ends 13 of them, so 208 items are disposed.

## 6. Stages

### 6.1 Overview

| Stage | Variants | Swept levels | Fixed settings | Runs per campaign | Regime |
|---|---|---|---|---|---|
| E0 smoke test | all four | none | 10 cases, 2 evidence items per case, 10 to 25 access logs per case, 5 tx/s | 4, once before campaign 6 | smoke |
| E1 batch size | A and PA; S and P as references | N = 10, 25, 50, 100, 200 events | 20 cases, 100 tx/s, 5 rounds | 36 | steady |
| E3a send rate | all four | 100, 150, 200, 300, 400, 600, 800, 1000 tx/s (base ladder), then 1250 to 2500 tx/s in steps of 250 (climb) | 20 cases, N = 50, one round per rate, 16 workers | 24 (12 base ladders and 12 climbs) | steady |
| E3b, Scenario A: fixed aggregate load | all four | 5, 10, 20, 30, 40, 50 cases | 100 tx/s in total, N = 50, 5 rounds | 72 | steady |
| E3c, Scenario B: fixed per-case load | all four | 5, 10, 30, 40, 50, 100 cases | 5 tx/s per case (25 to 500 tx/s), N = 50, 5 rounds | 72 | steady |
| Sensitivity | baseline and 2-of-2: all four; idle timer: A and PA | 1-of-any or 2-of-2 endorsement; 5 s idle batch timer | 20 cases, 100 tx/s, N = 50, 5 rounds | 30 | steady |
| ops | all four | six operation types, seven on A and PA | 20 cases, 100 tx/s, N = 50, 400 transactions per round | 12 | sub-floor |
| **Total per campaign** | | | | **246** | |

The baseline operating point is 20 cases, 100 tx/s and N = 50. These three constants come from campaign 1
of the earlier design (Section 7.1). The `baseline` block of `benchmark/sweeps.yaml` holds them, with a
comment on how each was set.

### 6.2 Settings common to every stage, and the run procedure

Unless a stage table says otherwise, every run has: seed 20260922, 20 evidence items per case, a 256 B
payload, 1-of-any endorsement, both batch timers off (size-only batching, with the open batches flushed
after the last round), 4 Caliper workers, the docker monitor every 5 s, and an audit of every case after
the last round. These values are in the `controls` block of every run manifest.

The three regime labels (`benchmark/sweeps.yaml`: `regimes`):

- **smoke**: E0 only, a functional check that never enters a result.
- **steady**: every channel or batch scope of the run receives at least 1,000 write events
  (`regimes.steady.min_events_per_channel`). `orchestration/experiment.py` checks the trace's least-loaded
  channel before the run. The lowest values among the analyzed runs are 1,061 (E1 and sensitivity,
  20 channels), 1,046 (E3b, 50 channels) and 1,030 (E3c, 100 channels).
- **sub-floor**: below that floor by design (ops, 400 transactions per round).

Each run follows the same procedure (`orchestration/experiment.py`):

1. Write the run's identity, controls and provenance (`run.json`).
2. Anchored variants: set N, the batch timers and a fresh batch epoch for the merkle-batcher.
3. Generate the trace, or reuse the file with the same hash, and check the steady floor on it.
4. Reset the network (Section 3.2), and recreate the merkle-batcher on the anchored variants.
5. Take storage checkpoint t0 (`orchestration/checkpoint.py`, `du -sb` on named Docker volumes).
6. For each round: render `bench.yaml` and run Caliper. On the anchored variants, wait until the
   merkle-batcher has no pending root; after the last round, flush the open batches instead and save the
   batch records (`anchoring.json`). Then take the next checkpoint (t1, t2, and so on).
7. Rebuild every case with the audit harness (`benchmark/audit/reconstruct.js`).
8. Collect the run manifest (`orchestration/collect.py`).

The load stops between two rounds while `orchestration/experiment.py` takes a checkpoint and starts
Caliper again. This pause is not a setting. Measured from the per-transaction logs of the 20-case cells of E1, Scenario A and the sensitivity cells and of
the 10-case cells of Scenario B, its median was 31 to 53 s per campaign and stage, with single pauses from 21 to
185 s. Per variant and campaign, the medians in E1, Scenario A and the sensitivity cells span 27.5 to 65 s. On the anchored variants, events in a batch that is still open
at the end of a round wait through this pause.

### 6.3 E0 smoke test

| Item | Setting |
|---|---|
| Purpose | functional check of every variant and operation, never a performance result |
| Runs | 4, one per variant, on 2026-11-06 before campaign 6, code 931dbd8 |
| Cases | 10 (10 channels on P and PA) |
| Evidence items per case | 2 |
| Send rate | 5 tx/s |
| N | 50 |
| Rounds | `smoke-create`: 20 CreateEvidence. `smoke-logs`: access logs, 25 per case requested (250; the 4 workers sent 248). `smoke-trace`: one replayed trace slice of 24 events per case (240). Standard adds `smoke-access-shared-gate` (100 access logs on one item); A and PA add `smoke-verify` (100 verifications) |
| Regime | smoke |
| Source | `benchmark/sweeps.yaml`: `regimes.smoke`; `orchestration/rounds.py`: `smoke_rounds` |

### 6.4 E1 batch size

| Item | Setting |
|---|---|
| Variants | A and PA at each N; S and P reference runs without batches |
| Swept | N = 10, 25, 50, 100, 200 events per batch, one grid for both anchored variants (`batch_sizes`) |
| Fixed | 20 cases (one channel on S and A, 20 on P and PA), 100 tx/s, 4 workers, 1-of-any |
| Rounds | 5 rounds of 4,480 transactions (20 cases × 224), 44.8 s of sending each |
| Runs per campaign | 36: 5 levels × 2 anchored variants × 3, plus 2 references × 3 |
| Order | A at N = 10 to 200, then PA at N = 10 to 200, then the S reference, then the P reference; the three repetitions of a cell back to back |
| Session | 1, before ops |
| Regime | steady |

### 6.5 E3a send rate

| Item | Setting |
|---|---|
| Variants | all four |
| Swept | 14 send rates. Base ladder: 100, 150, 200, 300, 400, 600, 800, 1000 tx/s (`e3a.send_rates_tps`). Climb: 1250, 1500, 1750, 2000, 2250, 2500 tx/s (`e3a.climb.send_rates_tps`), run by every variant |
| Fixed | 20 cases, N = 50, 16 Caliper workers, 1-of-any |
| Runs | per repetition, a base-ladder run (8 rounds of 30,000 transactions, one per rate, ascending) and a climb run (6 rounds of 75,040 transactions); each run starts on a fresh ledger |
| Runs per campaign | 24: 4 variants × 3 repetitions × (1 base ladder + 1 climb) |
| Cell | one send rate, so a cell has one round from each of 9 runs |
| Saturation rule | Per variant, walk up the 14 rates with the mean over the repetitions at each rate. If the mean measured send rate is below 0.95 × the configured rate, the load generator is the limit: the walk ends, and that rate is not judged. Otherwise, if the mean finalized throughput is below 0.9 × the configured rate, or a repetition has no measurable finalized throughput, the variant saturated at that rate, and the walk ends. Otherwise the variant kept up at that rate. Rates above the end of the walk are measured but not judged |
| Rule source | `orchestration/report.py`: `e3a_verdict`; `benchmark/sweeps.yaml`: `e3a.saturation_ratio` (0.9), `e3a.generator_ratio` (0.95) |
| Verdicts | `docs/results/<archive>/e3a/e3a-saturation.json` |
| Order | base ladders of S, A, P, PA (three repetitions each), then the climbs in the same order |
| Session | 4, after the sensitivity cells |
| Regime | steady (at least 11,814 write events per channel in a run) |

### 6.6 E3b, Scenario A: fixed aggregate load

| Item | Setting |
|---|---|
| Variants | all four |
| Swept | 5, 10, 20, 30, 40, 50 cases (`case_counts`); on P and PA, as many channels |
| Fixed | 100 tx/s in total at every level, N = 50, 4 workers, 1-of-any |
| Rounds | 5 rounds of cases × 224 transactions: 1,120 to 11,200 per round, 11.2 to 112 s of sending |
| Runs per campaign | 72: 6 levels × 4 variants × 3 |
| Order | ascending case count; at each level S, A, P, PA, with the three repetitions back to back |
| Session | 2 |
| Regime | steady |

### 6.7 E3c, Scenario B: fixed per-case load

| Item | Setting |
|---|---|
| Variants | all four |
| Swept | 5, 10, 30, 40, 50, 100 cases (`e3c.case_counts`) |
| Fixed | 5 tx/s per case (`e3c.send_rate_per_case_tps`), so 25, 50, 150, 200, 250 and 500 tx/s; N = 50, 4 workers, 1-of-any |
| Rounds | 5 rounds of cases × 224 transactions: 1,120 to 22,400 per round, 44.8 s of sending at every level |
| 20-case point | E3c has no 20-case level of its own. 20 cases at 5 tx/s each is the baseline operating point, which E1 and the sensitivity baseline cell measure in the same campaign. As the 20-case point of Scenario B, the paper uses E1's baseline cell (N = 50 and the reference runs) |
| Runs per campaign | 72: 6 levels × 4 variants × 3 |
| Order | ascending case count; at each level S, A, P, PA, with the three repetitions back to back |
| Session | 3 |
| Regime | steady |

### 6.8 Sensitivity cells

| Item | Setting |
|---|---|
| Cells | `baseline`: 1-of-any, no batch timer, all four variants. `endorse-all`: 2-of-2 endorsement, `AND('Org1MSP.peer','Org2MSP.peer')`, all four. `idle-5s`: an idle timer that closes a batch 5 s after its last event, with no cap, on A and PA only (`benchmark/sweeps.yaml`: `sensitivity`) |
| Fixed | 20 cases, 100 tx/s, N = 50, 4 workers |
| Rounds | 5 rounds of 4,480 transactions |
| Runs per campaign | 30: (4 + 4 + 2) cell-variant pairs × 3 |
| Order | repetition by repetition: baseline S, A, P, PA; 2-of-2 S, A, P, PA; idle timer A, PA; then the next repetition |
| Session | 4, before E3a |
| Regime | steady |

### 6.9 ops: one round per operation type

| Item | Setting |
|---|---|
| Variants | all four |
| Rounds | `create`, `transfer`, `access`, `dispose` (writes), `read-evidence` (ReadEvidence), `read-trail` (GetAuditTrail), and on A and PA `verify-event` (verification of one event against its root) |
| Transactions per round | 400 (20 evidence items × 20 cases) at 100 tx/s |
| Seeding | the transfer, access, dispose and read rounds first seed an untimed pool of 100 items per worker; `verify-event` first seeds 100 events per worker and flushes the merkle-batcher. The seeds are ledger writes: they count for storage, but not for timing or failures |
| Fixed | 20 cases, N = 50, 4 workers, 1-of-any |
| Runs per campaign | 12: 4 variants × 3 |
| Order | S, A, P, PA, with the three repetitions back to back |
| Session | 1, after E1 |
| Regime | sub-floor |
| Source | `orchestration/rounds.py`: `ops_rounds` |

## 7. Campaigns and sources

### 7.1 Campaigns and sessions

The paper analyzes three campaigns. They are numbered 6, 7 and 8, because campaigns 1 to 5 (2026-10-01 to
2026-10-16, 750 runs) used an earlier design. In that design, Parallel-Anchored committed its roots to a
separate anchor channel (`network/README.md`), and every campaign also ran a channel-count calibration
(E2); campaign 1 also ran a send-rate ramp. The baseline constants of Section 6.1 come from campaign 1 of
that design.

A campaign runs every stage once, in four sessions. At the start of each session, the campaign driver
stopped Docker Desktop, shut WSL down and started Docker Desktop again, so each session ran on a new VM
boot. Each stage runs `orchestration/experiment.py --exp <stage>` in the guest, with the settings of
`benchmark/sweeps.yaml` and 3 repetitions. After the stop described below, campaign 7's E3a continued
with `--resume`, which skips the complete runs. The repeats ran in sessions of their own, also on a new VM
boot each. The campaign driver is not part of this repository. It sets no run setting: the `overrides`
block of every run manifest is empty, except for the changes of the two sensitivity cells.

| Campaign | Session | Stages | Start and end (local time) | Archive | Code |
|---|---|---|---|---|---|
| 6 | 1 | E1, then ops | 2026-11-07 12:16 to 23:12 | `campaign6-20261109` | 931dbd8 |
| 6 | 2 | E3b | 2026-11-07 23:19 to 11-08 15:38 | `campaign6-20261109` | 931dbd8 |
| 6 | 3 | E3c (replaced) | 2026-11-08 15:45 to 11-09 04:18 | `campaign6-20261109` | 931dbd8 |
| 6 | 4 | sensitivity, then E3a (replaced) | 2026-11-09 04:21 to 16:21 | `campaign6-20261109` | 931dbd8 |
| 6 | repeat | E3a | 2026-11-10 03:37 to 14:45 | `campaign6-e3a-20261110` | 7cf8620 |
| 6 | repeat | E3c | 2026-11-10 14:51 to 11-11 05:27 | `campaign6-e3c-20261111` | 7cf8620 |
| 7 | 1 | E1, then ops | 2026-11-11 05:28 to 14:42 | `campaign7-20261113` | 7cf8620 |
| 7 | 2 | E3b | 2026-11-11 14:43 to 11-12 04:27 | `campaign7-20261113` | 7cf8620 |
| 7 | 3 | E3c | 2026-11-12 04:28 to 19:09 | `campaign7-20261113` | 7cf8620 |
| 7 | 4 | sensitivity, then E3a | 2026-11-12 19:10 to 11-13 15:08, on two VM boots | `campaign7-20261113` | 7cf8620 |
| 8 | 1 | E1, then ops | 2026-11-13 15:12 to 11-14 00:14 | `campaign8-20261115` | 7cf8620 |
| 8 | 2 | E3b | 2026-11-14 00:20 to 14:33 | `campaign8-20261115` | 7cf8620 |
| 8 | 3 | E3c | 2026-11-14 14:39 to 11-15 05:01 | `campaign8-20261115` | 7cf8620 |
| 8 | 4 | sensitivity, then E3a | 2026-11-15 05:02 to 21:05 | `campaign8-20261115` | 7cf8620 |
| 7 | repeat | ops (S r0); E3a (S r0 and P r2 base ladders, and two climbs that are not used) | 2026-11-15 21:42 to 23:59 | `campaign7-rerun-20261115` | 7cf8620 |

The campaign driver stopped unexpectedly during campaign 7's E3a, at the start of the P r2 base ladder
(after 04:34 on 2026-11-13). It resumed at 08:15 on a new VM boot and ran the interrupted run again from
its start. On the first boot of that session, 8 E3a base ladders ran (S r0 to r2, A r0 to r2, P r0 and
r1). On the second boot, the P r2 and PA base ladders and all 12 climbs ran.

### 7.2 Code commits

Campaign 6 ran on commit `931dbd8`. The repeats of campaign 6 and campaigns 7 and 8 ran on commit
`7cf8620`. The manifests record the commit of every run (`provenance.gitCommit`): 150 analyzed runs on
931dbd8 (campaign 6's E1, ops, E3b and sensitivity) and 588 on 7cf8620.

Between the two commits, the peer gateway's concurrency limit rose from 500 to 3250 (`network/core.yaml`).
E3a changed to 16 Caliper workers and to one set of climb rates for every variant, and E3c gained its
100-case level (`benchmark/sweeps.yaml`). The finalized-throughput rule also changed: at 7cf8620 it is
capped at the round's accepted rate and left blank when the finalizations inside the send window span
less than 40 % of it (`orchestration/collect.py`). `orchestration/experiment.py` and
`orchestration/report.py` changed with the new E3a plan. The chaincode, the API gateway, the off-chain services,
the workload modules, the connectors, the audit harness, `configtx.yaml`, `orderer.yaml` and the Compose
files are the same in both commits. The trace generator changed only in a comment, and the traces have the
same hashes.

### 7.3 Which archive feeds which stage

| Stage | Campaign 6 | Campaign 7 | Campaign 8 |
|---|---|---|---|
| E1 | `campaign6-20261109` | `campaign7-20261113` | `campaign8-20261115` |
| E3a | `campaign6-e3a-20261110` | `campaign7-20261113`, with the S r0 and P r2 base ladders from `campaign7-rerun-20261115` | `campaign8-20261115` |
| E3b | `campaign6-20261109` | `campaign7-20261113` | `campaign8-20261115` |
| E3c | `campaign6-e3c-20261111` | `campaign7-20261113` | `campaign8-20261115` |
| Sensitivity | `campaign6-20261109` | `campaign7-20261113` | `campaign8-20261115` |
| ops | `campaign6-20261109` | `campaign7-20261113`, with S r0 from `campaign7-rerun-20261115` | `campaign8-20261115` |

- `campaign6-e3a-20261110` and `campaign6-e3c-20261111` repeat campaign 6's E3a and E3c on code 7cf8620.
  They replace campaign 6's own E3a (24 runs, gateway limit 500, 4 workers, a climb with rates of its own
  per variant) and E3c (60 runs, without the 100-case level). The repeated E3c has 72 runs, because it adds the
  100-case level.
- Three runs of campaign 7 are replaced by the repeats in `campaign7-rerun-20261115`, where each is
  labeled r0 and stands in for the replaced repetition:
  - ops, S r0: its `dispose` round contained a host clock step of +1.82 s (Section 8);
  - E3a, S r0 base ladder: its 100 tx/s round had a finalization p95 of 1.02 s, against 0.34 to 0.36 s in
    the other runs at that rate;
  - E3a, P r2 base ladder: at 1000 tx/s it finalized 797 TPS with 3,350 failures, against 983 to 994 TPS
    in the other runs at that rate.

  These repeats were decided after the campaign, without a rule set in advance. The climbs of campaign 7
  stay in use. The two climbs of `campaign7-rerun-20261115` are not used.
- The tables in `docs/results/campaign6-20261109/e3a/` and `docs/results/campaign6-20261109/e3c/` show the
  replaced stages. The tables in `docs/results/campaign7-20261113/` still include the three replaced runs;
  their repeats have their own tables in `docs/results/campaign7-rerun-20261115/`.

### 7.4 Run counts

| Stage | Campaign 6 | Campaign 7 | Campaign 8 | Total |
|---|---|---|---|---|
| E1 | 36 | 36 | 36 | 108 |
| E3a | 24 | 22 + 2 repeats | 24 | 72 (36 base ladders, 36 climbs) |
| E3b | 72 | 72 | 72 | 216 |
| E3c | 72 | 72 | 72 | 216 |
| ops | 12 | 11 + 1 repeat | 12 | 36 |
| Sensitivity | 30 | 30 | 30 | 90 (36 at 1-of-any, 36 at 2-of-2, 18 with the idle timer) |
| **Total** | **246** | **246** | **246** | **738** |

- The 738 analyzed runs are 648 primary runs (E1, E3a, E3b, E3c, ops) and 90 sensitivity runs. Every cell
  has 9 runs, 3 in each campaign.
- 99 of the 738 are repeats: 24 in `campaign6-e3a-20261110`, 72 in `campaign6-e3c-20261111` and 3 in
  `campaign7-rerun-20261115`. They replaced 87 runs: campaign 6's own E3a (24) and E3c (60) and the three
  runs of campaign 7. The two climbs of `campaign7-rerun-20261115` are not used either. The six archives
  therefore hold 827 runs: 738 analyzed and 89 not used.
- Outside the 738 analyzed runs, and outside every table and figure of the paper. The paper reports the smoke
  test, the crash and tamper tests, the 2-of-2 pilot and the A/B pilot in its text, and it uses campaigns 1 to 5
  as a check:
  - the E0 smoke test, 4 runs (Section 6.3);
  - 31 pilot runs. On 2026-11-06 and 11-07, before campaign 6: four runs with 2-of-2 endorsement (one per
    variant), one run of PA at 50 cases, and 9 E3a runs. On 2026-11-09 and 11-10, between campaign 6 and
    the repeats: 3 E3a runs of P with 16 workers, 4 E3a runs of P and PA with the gateway limit of 3250,
    2 runs of P and PA at 100 cases and 500 tx/s, and 8 runs of S that compared the code of the earlier
    design with the final code on this host;
  - the crash test and the tamper test, one of each per anchored variant, on 2026-11-06
    (`orchestration/crash-test.sh`, `orchestration/tamper-test.sh`);
  - the 750 runs of campaigns 1 to 5 (150 per campaign). Their archives also hold a 4-run ramp in
    campaign 1 and 4 superseded E3b runs in campaign 4.

## 8. Clock condition per stage

Every latency and throughput metric is a difference of wall-clock timestamps of the guest VM (Section 9).
During campaign 6, the guest's network time client, systemd-timesyncd, was active, and the guest's wall
clock was corrected about every 30 s. It was disabled on 2026-11-09 at 23:03, before the repeats. Every
later session records `"timesyncd": "inactive"` at its start (the `history` of each archive's
`campaign.json`). The rate error below is `1 − Δ(VM uptime) ÷ Δ(Windows time)` between the driver's clock
probes at the start and end of a stage (`clock.jsonl`); a positive value means the VM clock ran slow. The
corrections are the deviations of at least 0.03 s from the 5 s spacing of Caliper's progress lines in the
stage log. This check is blind in rounds shorter than 10 s, such as the ops rounds.

| Campaign | Stage | systemd-timesyncd | VM clock rate error | Wall-clock corrections in the stage | Host time steps of 1 s or more in a used round |
|---|---|---|---|---|---|
| 6 | E1 | active | 0.098 % slow | 133 in 1,620 intervals; forward median 0.062 s, maximum 0.113 s; 10 backward, down to −0.078 s | none |
| 6 | ops | active | 0.392 % slow | 7 in 78 intervals; forward median 0.121 s, maximum 0.145 s | none |
| 6 | E3b | active | 3.714 % slow | 693 in 3,947 intervals; forward median 1.235 s, maximum 1.836 s; 1 backward (−0.131 s) | none |
| 6 | Sensitivity | active | 7.875 % slow | 228 in 1,218 intervals; forward median 2.630 s, maximum 2.870 s; a backward step of at least 0.534 s early in the stage (latencies down to −534 ms) | none |
| 6, repeats | E3a, E3c | inactive | within ±0.01 % | E3a: one progress line 0.035 s late (+0.036 s, then −0.034 s); E3c: none | none |
| 7 | E1, E3b, E3c | inactive | within ±0.01 % | none | none |
| 7 | ops | inactive | within ±0.01 % | none in the progress lines | +1.820 s at 2026-11-11 11:41:33, in the `dispose` round of S r0 (send gap 1.856 s); this run is replaced by its repeat |
| 7 | Sensitivity | inactive | within ±0.01 % | one, +0.050 s | none |
| 7 | E3a | inactive | within ±0.01 % | one, +1.776 s, the host step | +1.779 s at 2026-11-13 12:17:04, in the 2250 tx/s climb round of A r1, 9 s after the round's last submission, while answers and root commits of the round were still pending (the last HTTP 202 came at 12:18:36) |
| 7, repeat | ops, E3a | inactive | within ±0.01 % | none | none |
| 8 | E1, ops, E3c, sensitivity | inactive | within ±0.01 % | none | none |
| 8 | E3b | inactive | within ±0.01 % | one, −0.035 s | none |
| 8 | E3a | inactive | within ±0.01 % | one, +1.885 s, the host step | +1.885 s at 2026-11-15 12:17:01, in the 100 tx/s base-ladder round of A r1 (send gap 2.039 s) |

The host steps come from the Windows System log (Kernel-General event 1). They also appear in the
per-transaction logs of the hit rounds as a gap in the submissions, or, for the climb round, in the
progress lines. All other host clock changes from 2026-11-09 23:03 to the end of the campaigns were below
0.01 s. During campaign 6, the host clock stepped by +0.002 s (2026-11-08 02:41, during E3b) and by
+1.830 s (2026-11-09 12:17, during the replaced E3a). The host neither slept nor resumed during the
campaigns. The progress-line counts above leave out intervals of about 10 s, where Caliper skipped one
progress line; they are not clock corrections.

The primary results use all 738 runs. [clock-sensitivity.md](clock-sensitivity.md) repeats the timing
results without the 150 campaign 6 runs that ran with systemd-timesyncd active (E1, ops, E3b and
sensitivity) and without the two E3a rounds hit by a host step (campaign 7, A r1 at 2250 tx/s; campaign 8,
A r1 at 100 tx/s). Storage, counts and success rates read no clock, so they keep all runs.

## 9. Metrics

All latencies and throughputs are differences of wall-clock timestamps (`Date.now()` in Caliper and in
the merkle-batcher). Caliper and the containers run in the same WSL2 VM and read its clock. Only the audit
time uses a monotonic clock. The value of a run is the mean of its round values, also for a
percentile. In E3a and ops, one round is one data point: one send rate, or one operation type. [statistics.md](statistics.md) gives the statistics
of a cell (mean ± SD of its nine runs, and a 95 % CI over its three campaign means) and the four
comparisons paired by campaign: Anchoring/Standard, Parallel/Standard, Parallel-Anchored/Anchoring and
Parallel-Anchored/Parallel, as ratios, and as paired differences for memory and CPU.

| Metric | Definition | Computed in |
|---|---|---|
| Finalization latency | From an event's submission (Caliper's create timestamp) to the commit of the ledger record that protects it: the event's own transaction on S and P, the Merkle root of its batch on A and PA (the merkle-batcher's commit timestamp, joined through the batch named in the HTTP 202 answer). Only finalized events enter it. Per round: mean, p50, p95 and p99 | `orchestration/collect.py`: `finalization_metrics` |
| Finalization success rate | Finalized write events ÷ submitted timed write events (`finalization.finalized` ÷ the CreateEvidence, TransferCustody, AccessLog and DisposeEvidence counts of `txlog.perOp`). A failed submission and an accepted event that was never finalized both count against it | run manifest fields |
| Finalized throughput | Least-squares slope of the cumulative finalized events over the round's send window, from the first finalization after the first submission to the last submission. On A and PA, each root committed in the window counts with its leaf count. At most the round's accepted rate, and blank when the finalizations in the window span less than 40 % of it. The 150 runs collected by code 931dbd8 have neither the cap nor the 40 % rule | `orchestration/collect.py` |
| Client throughput | Successful transactions per second in Caliper's round window: Caliper's reported throughput × successes ÷ (successes + failures). On A and PA, a success is the HTTP 202 answer | `orchestration/collect.py` |
| Acceptance latency (A and PA) | From submission to the HTTP 202 answer of the API gateway; it shows only that the event was queued | Caliper, `benchmark/workload/lib/txlog.js` |
| On-chain bytes per event | Least-squares slope of the block-store bytes of all of the run's channels on `peer0.org1` (`du -sb` at checkpoints t0 to tN) against the cumulative successful ledger write events, the untimed seeding writes included. The world state is not included | `orchestration/checkpoint.py`; `orchestration/collect.py`: `storage_metrics` |
| Off-chain bytes per event | Growth of the receipt store's data volume from t0 to tN ÷ the same write events (A and PA) | `orchestration/collect.py`: `storage_metrics` |
| Audit time | After the last round, the audit harness rebuilds every case through the API gateway: it fetches every evidence trail, verifies every anchored event's Merkle path, and reads each distinct root once per case. Each case is timed with `process.hrtime` (a monotonic clock). Reported per case (mean) and per event (total time ÷ total events) | `benchmark/audit/reconstruct.js` |
| CPU and memory | Caliper's docker monitor samples each container every 5 s. For each round, the containers' averages are summed over the Fabric and off-chain containers: three orderers, two peers, `ccaas-evidence` and the API gateway, plus the merkle-batcher, receipt store and verification service on A and PA. The load generator is not included. 100 % CPU is one core | `orchestration/collect.py`, `orchestration/report.py` |
| Failures | Success and failure counts per round, with the classes `MVCC_READ_CONFLICT`, `ENDORSEMENT_POLICY_FAILURE`, `TIMEOUT`, `HTTP_4XX`, `HTTP_5XX` and `OTHER` | `orchestration/collect.py` |

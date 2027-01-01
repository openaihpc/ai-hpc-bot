# 上游发布雷达 · 7 天窗口

2027-01-01 21:52 +0000 生成 · tier=core · 覆盖 18 个仓库 · 新增发布 2 个仓库 / 共 5 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **SchedMD/slurm** ★4.6k · 站点提及 1000 次 · 07-cloud — 新增 4 个版本
  - `slurm-26-11-2-1` 2026-12-29 — Changes in 26.11.2 * Fix a connection leak in slurmctld when a persistent connection is rejected, such as a federation sibling connecting before the cluster has joined the federation. With TLSType=tls `removed`
  - `slurm-26-05-7-1` 2026-12-29 — Changes in 26.05.7 * gpu/nvml - Fix out-of-bounds write when only one of gres/gpumem or gres/gpuutil is in AccountingStorageTRES. * gpu/nvml - --gpu-freq and GpuFreqDef cap GPU clocks at the requested `deprecat/removed`
  - `slurm-25-11-10-1` 2026-12-29 — Changes in 25.11.10 * Fix slurmctld deadlock when a user who is not an operator runs "scancel --ctld" on another user's job with no accounting storage. CVE-2026-147771. * Reject --mail-user values tha
  - `slurm-25-05-10-1` 2026-12-29 — Changes in 25.05.10 * runtime/oci - Fix commands failing or being mis-parsed by the shell when an argument contains a single quote. * Fix slurmctld deadlock when a user who is not an operator runs "sc
- **kubernetes/kubernetes** ★128.1k · 站点提及 350 次 · 07-cloud — 无新版，16 次提交，最新 `v1.38.0`（2026-12-16）
  - 2026-12-30 `61b6735d` controlplane/leaderelection: shut down queue if NewController fails
  - 2026-12-27 `6599810f` kubeadm: delete only the temporary dry run folder
  - 2026-12-30 `e1faa706` Use configured renew deadline for CLE lease client
- **containerd/containerd** ★21.7k · 站点提及 329 次 · 07-cloud — 无新版，28 次提交，最新 `v2.4.4`（2026-12-22）
  - 2026-12-28 `9fa87205` metadata: store what a sandbox update returns
  - 2026-11-25 `c6d9f696` deprecate WithSandboxSpec, LoadBundle and ShimInstance.Bundle
  - 2026-11-25 `a62cdf4e` runtime/v2: stop creating bundles for sandbox shims

## 网络与通信

- **NVIDIA/nccl** ★5.3k · 站点提及 673 次 · 03-cluster — 窗口内无动静，最新 `v2.32.7-1`（2026-11-24）
- **linux-rdma/rdma-core** ★2.5k · 站点提及 985 次 · 03-cluster — 无新版，50+ 次提交，最新 `v66.0`（2026-11-09）
  - 2026-12-30 `e33264e7` buildlib: Remove unused i386 container from Azure Pipelines
  - 2026-12-30 `e3a941c6` github: Build CentOS Stream 8 RPMs in GitHub Actions
  - 2026-12-30 `8bed669c` buildlib: Label cbuild make bind mounts for SELinux
- **linux-rdma/perftest** ★1.1k · 站点提及 23 次 · 03-cluster — 无新版，15 次提交，最新 `26.10.10`（2026-12-06）
  - 2026-12-24 `d45f2af1` perftest: add SUPA to the Scatter2CQE send check and unify device-memory checks
  - 2026-12-29 `e236ae3f` Perftest: Fix host validation SIMD selection on Hygon CPUs
  - 2026-12-23 `4aa9c782` perftest: fix ROCm validation reset ordering and a lost error record
- **open-mpi/ompi** ★2.7k · 站点提及 650 次 · 03-cluster — 无新版，8 次提交
  - 2026-12-26 `01b0af39` Update the OAC submodule
  - 2026-12-22 `ef2d6559` opal/mca: do not fail if HOME is not set
  - 2026-12-28 `4cea8637` Merge pull request 14947 from hppritcha/error_class_fix

## 推理引擎

- **vllm-project/vllm** ★100.0k · 站点提及 496 次 · 13-inference — 无新版，50+ 次提交，最新 `v0.36.0`（2026-12-25）
  - 2027-01-01 `deac4a4f` [Dependency] Upgrade FlashInfer to 0.7.8.post1 ( 78717)
  - 2027-01-01 `1e4a4a21` [Bugfix][Core] Skip the decode step in admission when prefill ends the request ( 77406)
  - 2027-01-01 `94206942` [Bugfix][KVConnector] Let keep pauses drop the KV cache while KV loads are pending ( 77969)
- **NVIDIA/TensorRT-LLM** ★15.4k · 站点提及 90 次 · 13-inference — 无新版，50+ 次提交，最新 `v1.4.0rc8`（2026-12-21）
  - 2027-01-01 `700486b4` [https://nvbugs/7091008][perf] Keep one row per request after the first Qwen MTP context attention pass ( 24957)
  - 2027-01-01 `27437dd3` [None][perf] Add KV-Cache V2 cold-prefix resume preflight ( 25033)
  - 2027-01-01 `7f69a132` [https://nvbugs/7371294][fix] Route MlaDecodeTask staged task-cache accesses through @cute.jit helpers ( 25080)

## 训练与框架

- **pytorch/pytorch** ★106.6k · 站点提及 443 次 · 09-framework — 无新版，50+ 次提交，最新 `v2.16.0`（2026-12-17）
  - 2027-01-01 `a8580d8a` [dynamo] Move the unpacking of tuple and list outputs out of handle_traced_output ( 212267)
  - 2027-01-01 `9e20f4be` [dynamo] Move the shape-spec and specialized-int cases of VariableBuilder.wrap_literal into methods ( 212265)
  - 2027-01-01 `31fad5be` [dynamo] Move the bound method branch of SourcelessBuilder.create into a method ( 212264)
- **NVIDIA/Megatron-LM** ★19.0k · 站点提及 237 次 · 12-training — 无新版，15 次提交，最新 `core_v0.21.0`（2026-12-17）
  - 2027-01-01 `ff7fe98d` Fix implicit dtype casts on unquantized ModelOpt exports ( 11132)
  - 2026-12-31 `9df4f8db` [perf] Add whole_matrix GTP routed-expert placement for comm-free Muon step ( 10939)
  - 2026-12-30 `76c5e132` Add format-neutral TE custom recipe support (--custom-recipe) ( 7176)
- **Dao-AILab/flash-attention** ★25.5k · 站点提及 194 次 · 12-training — 新增 1 个版本
  - `fa4-v4.0.0.beta46` (pre) 2026-12-30 — What's Changed * [CuTe, SM90] Skip redundant V descriptor updates in local forward by @YYuJLiu in https://github.com/Dao-AILab/flash-attention/pull/3249 * [CuTe, SM120] Add head_dim=512 forward and (1

## 编译器与算子

- **triton-lang/triton** ★20.9k · 站点提及 389 次 · 08-compiler — 无新版，3 次提交，最新 `v3.9.0`（2026-10-27）
  - 2026-12-31 `8a02dd2b` [CI] Remove obsolete expand-yaml-anchors pre-commit hook ( 13446)
  - 2026-12-31 `fe69c025` [AMD] Fix round-tripping of single-warp and batched WMMA layouts ( 13433)
  - 2026-12-26 `7b35e54a` [AMD] Allow TDM copies with block dimensions above 65535 ( 13295)

## 存储

- **ThinkParQ/beegfs** ★0.2k · 站点提及 235 次 · 05-storage — 窗口内无动静，最新 `8.5.0`（2026-12-18）

## 装机与系统

- **xcat2/xcat-core** ★0.4k · 站点提及 202 次 · 06-os — 无新版，5 次提交，最新 `2.20.1`（2026-12-15）
  - 2026-12-28 `cc240445` Merge pull request 8132 from VersatusHPC/fix/postscript-log-nc-no-timeout-upstream
  - 2026-12-28 `9444c810` Merge pull request 8133 from VersatusHPC/fix/setupntp-chrony-absent-files-upstream
  - 2026-12-28 `a3ba9b2d` Merge pull request 8134 from VersatusHPC/fix/nmcli-vlan-without-ip-runs-dhcp-upstream
- **apptainer/apptainer** ★2.1k · 站点提及 158 次 · 07-cloud — 无新版，14 次提交，最新 `v1.6.1`（2026-12-15）
  - 2027-01-01 `967b26a9` seccomp: add e2e test, changelog, and contributor entry for riscv64 fix
  - 2026-12-29 `b7b8ba1b` seccomp: add ArchRISCV64 to scmpArchMap and allow riscv_hwprobe
  - 2027-01-01 `de5c6d9c` Merge pull request 4039 from carlosqwqqwq/fix-seccomp-riscv64-arch-hwprobe

## 可观测性

- **NVIDIA/dcgm-exporter** ★2.0k · 站点提及 164 次 · 04-benchmark — 窗口内无动静，最新 `4.10.0`（2026-11-30）

## 检索与智能体（openaichat.cn）

- **qdrant/qdrant** ★36.3k · 站点提及 23 次 · 04-rag — 窗口内无动静，最新 `v1.21.0`（2026-12-21）

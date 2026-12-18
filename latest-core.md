# 上游发布雷达 · 7 天窗口

2026-12-18 20:12 +0000 生成 · tier=core · 覆盖 18 个仓库 · 新增发布 9 个仓库 / 共 9 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **SchedMD/slurm** ★4.6k · 站点提及 1000 次 · 07-cloud — 新增 1 个版本
  - `slurm-26-11-1-1` 2026-12-15 — Changes in 26.11.1 * slurmdbd - Fix a memory leak of the TRES list of every reservation record returned with usage. * slurmctld - Fix jobs submitted to multiple hidden partitions being shown in job li `no longer`
- **kubernetes/kubernetes** ★127.8k · 站点提及 350 次 · 07-cloud — 新增 1 个版本
  - `v1.38.0` 2026-12-16 — See kubernetes-announce@. Additional binary downloads are linked in the CHANGELOG. See the CHANGELOG for more details.
- **containerd/containerd** ★21.6k · 站点提及 329 次 · 07-cloud — 无新版，50+ 次提交，最新 `v2.4.3`（2026-12-03）
  - 2026-12-18 `7c755287` update runc binary to v1.6.1
  - 2026-12-18 `6b41ec9b` Update k8s dependencies to v0.38.0
  - 2026-12-06 `c5206bd8` integration/chaos/fault: init fault pkg

## 网络与通信

- **NVIDIA/nccl** ★5.3k · 站点提及 673 次 · 03-cluster — 窗口内无动静，最新 `v2.32.7-1`（2026-11-24）
- **linux-rdma/rdma-core** ★2.5k · 站点提及 985 次 · 03-cluster — 窗口内无动静，最新 `v66.0`（2026-11-09）
- **linux-rdma/perftest** ★1.1k · 站点提及 23 次 · 03-cluster — 无新版，3 次提交，最新 `26.10.10`（2026-12-06）
  - 2026-12-14 `820c1530` Merge pull request 449 from paklui/for-upstream/rocm_dmabuf_autodetect
  - 2026-12-14 `54d4af6e` Merge pull request 450 from paklui/for-upstream/rocm_check_return
  - 2026-12-14 `43a3cbe7` Merge pull request 448 from paklui/for-upstream/use_rocm_bus_id
- **open-mpi/ompi** ★2.7k · 站点提及 650 次 · 03-cluster — 无新版，50+ 次提交
  - 2026-12-10 `02f7fb93` datatype: fix pack of the last fragment of contiguous-with-gaps types
  - 2026-12-14 `bbdd9c16` opal/util: put the help text of all projects in show_help_content.c
  - 2026-12-14 `aaf7929c` Fortran bindings: generate files that do not depend on TS 29113 support

## 推理引擎

- **vllm-project/vllm** ★99.1k · 站点提及 496 次 · 13-inference — 无新版，50+ 次提交，最新 `v0.35.0`（2026-12-08）
  - 2026-12-18 `69b09202` [Bugfix][Spec Decode] Avoid a GPU sync when recording early-exit draft counts ( 75613)
  - 2026-12-18 `d49ef3b9` [Model][SpecDecode] Enable auxiliary hidden states and DSpark/DFlash speculative decoding for Qwen4Exp ( 72364)
  - 2026-12-18 `e7946033` [Bugfix][Core] Return a retryable error for requests that reach a draining engine ( 75328)
- **NVIDIA/TensorRT-LLM** ★15.3k · 站点提及 90 次 · 13-inference — 新增 1 个版本
  - `v1.4.0rc7` (pre) 2026-12-15 — Highlights - Known Issues - Server startup on GB200 may be several times slower with the default KV cache manager V2, because the KV cache grows in place after warmup. - Mistral Large 4 NVFP4 with TP4 `breaking:/deprecat/no longer`

## 训练与框架

- **pytorch/pytorch** ★106.2k · 站点提及 443 次 · 09-framework — 新增 1 个版本
  - `v2.16.0` 2026-12-17 — PyTorch 2.16.0 Release Notes - Highlights - Backwards Incompatible Changes - Deprecations - New Features - Improvements - Bug fixes - Performance - Security - Developers Highlights - **Deprecated Torc `deprecat/no longer/removed`
- **NVIDIA/Megatron-LM** ★18.8k · 站点提及 237 次 · 12-training — 新增 1 个版本
  - `core_v0.21.0` 2026-12-17 — Changelog Details - Inference: properly size barrier slots for symmetric memory allocations by @adistomar :: PR: 8030 - refactor(fsdp): Extract global layout builders by @wujingyue :: PR: 7962 - Infer `deprecat/revert`
- **Dao-AILab/flash-attention** ★25.5k · 站点提及 194 次 · 12-training — 新增 1 个版本
  - `fa4-v4.0.0.beta44` (pre) 2026-12-16 — What's Changed * [CuTe][Bwd,Sm100] Skip the causal mask off the diagonal and use constant cluster destinations in the 2CTA pipelines by @Johnsonms in https://github.com/Dao-AILab/flash-attention/pull/

## 编译器与算子

- **triton-lang/triton** ★20.8k · 站点提及 389 次 · 08-compiler — 无新版，21 次提交，最新 `v3.9.0`（2026-10-27）
  - 2026-12-18 `73f70d61` Advance version 3.9.0- 3.10.0 ( 13329)
  - 2026-12-18 `7f14c5c5` [AMD][GSan] expand support to buffer ops and direct async copies ( 13307)
  - 2026-12-18 `c7a97a03` [Gluon][NVIDIA] Expose shared-memory sync_restrict fences ( 13326)

## 存储

- **ThinkParQ/beegfs** ★0.2k · 站点提及 235 次 · 05-storage — 窗口内无动静，最新 `8.4.2`（2026-12-03）

## 装机与系统

- **xcat2/xcat-core** ★0.4k · 站点提及 202 次 · 06-os — 新增 1 个版本
  - `2.20.1` 2026-12-15 — xCAT 2.20.1 is a maintenance release of the 2.20 series. The openEuler xcat-core and xcat-dep repositories move to repos/openeuler/ , so go-xcat installs xCAT on openEuler again ( 8109). The openEuler
- **apptainer/apptainer** ★2.0k · 站点提及 158 次 · 07-cloud — 新增 1 个版本
  - `v1.6.1` 2026-12-15 — v1.6.1 \[2026-12-15\] Security fixes - Fix for GHSA-52rx-ccm8-39xv (CVE not yet assigned) which is a High severity local privilege escalation in setuid installations that have also set up /etc/subuid 

## 可观测性

- **NVIDIA/dcgm-exporter** ★2.0k · 站点提及 164 次 · 04-benchmark — 窗口内无动静，最新 `4.10.0`（2026-11-30）

## 检索与智能体（openaichat.cn）

- **qdrant/qdrant** ★36.1k · 站点提及 23 次 · 04-rag — 新增 1 个版本
  - `v1.20.4` 2026-12-15 — Change log Bug Fixes * https://github.com/qdrant/qdrant/pull/12139 - Fix consensus getting stuck when deleting a named vector from a collection with deferred points

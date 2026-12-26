# 上游发布雷达 · 7 天窗口

2026-12-26 19:47 +0000 生成 · tier=core · 覆盖 18 个仓库 · 新增发布 5 个仓库 / 共 7 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **SchedMD/slurm** ★4.6k · 站点提及 1000 次 · 07-cloud — 无新版，50+ 次提交，最新 `slurm-26-11-1-1`（2026-12-15）
  - 2026-12-24 `5ce8755f` Testsuite - Declare scheduling unit test stubs from reservation.h
  - 2026-12-21 `ea90610a` Testsuite - Adapt test_123_14 after queuing jobs needing taken nodes
  - 2026-12-21 `b118a1b4` Testsuite - Add test_123_26 about jobs needing nodes reservations took
- **kubernetes/kubernetes** ★127.9k · 站点提及 350 次 · 07-cloud — 无新版，50+ 次提交，最新 `v1.38.0`（2026-12-16）
  - 2026-12-25 `3999e0b0` e2e_node: preserve DNSNone in PodClient.mungeSpec
  - 2026-12-25 `92eb32cd` kubeadm: fix ApplyPatchesToConfig removing fields from patches
  - 2026-12-24 `303d00a7` kubelet: do not kill a running pod when its cgroup is present
- **containerd/containerd** ★21.7k · 站点提及 329 次 · 07-cloud — 新增 3 个版本
  - `v2.4.4` 2026-12-22 — Welcome to the v2.4.4 release of containerd! The fourth patch release for containerd 2.4 contains various fixes and updates including security patches. Security Updates * **containerd** * **CVE-2026-5 `deprecat`
  - `v2.3.9` 2026-12-22 — Welcome to the v2.3.9 release of containerd! The ninth patch release for containerd 2.3 contains various fixes and updates including security patches. Security Updates * **containerd** * **CVE-2026-53 `deprecat`
  - `v2.0.15` 2026-12-22 — Welcome to the v2.0.15 release of containerd! The fifteenth patch release for containerd 2.0 contains various fixes and updates including security patches. Security Updates * **containerd** * **CVE-20 `deprecat`

## 网络与通信

- **NVIDIA/nccl** ★5.3k · 站点提及 673 次 · 03-cluster — 窗口内无动静，最新 `v2.32.7-1`（2026-11-24）
- **linux-rdma/rdma-core** ★2.5k · 站点提及 985 次 · 03-cluster — 无新版，20 次提交，最新 `v66.0`（2026-11-09）
  - 2026-12-21 `53f1408a` Revert "providers/mana: Compact shadow WQEs and build WCs directly from CQEs"
  - 2026-12-20 `9ffaea20` azp: Close 32bits compilation for now
  - 2026-11-14 `2ce64a4f` mlx5: Report the default Q counter set ID in mlx5dv_query_port()
- **linux-rdma/perftest** ★1.1k · 站点提及 23 次 · 03-cluster — 无新版，6 次提交，最新 `26.10.10`（2026-12-06）
  - 2026-12-21 `b24d0f0d` Merge pull request 457 from SherrinZhou/fix/numa-soname
  - 2026-12-21 `97b2c275` Merge pull request 456 from SherrinZhou/fix/option-index
  - 2026-12-21 `2dd8ea53` Merge pull request 467 from SherrinZhou/feat/resnics-c3000
- **open-mpi/ompi** ★2.7k · 站点提及 650 次 · 03-cluster — 无新版，37 次提交
  - 2026-12-26 `01b0af39` Update the OAC submodule
  - 2026-12-23 `00939d7c` Do not link with --no-undefined on OpenBSD
  - 2026-12-23 `e8667fa4` Do not use bash constructs in configure

## 推理引擎

- **vllm-project/vllm** ★99.7k · 站点提及 496 次 · 13-inference — 新增 1 个版本
  - `v0.36.0` 2026-12-25 — v0.36.0 Highlights This release features 1,055 commits from 427 contributors (107 new)! * **New models & multimodal support**: Qwen4 MoE across NVIDIA, AMD ROCm, and Intel XPU with RedHat NVFP4 and DG `breaking change/deprecat/no longer/removed`
- **NVIDIA/TensorRT-LLM** ★15.4k · 站点提及 90 次 · 13-inference — 新增 1 个版本
  - `v1.4.0rc8` (pre) 2026-12-21 — Highlights - Known Issues - MiniMax-H3 video generation with CPU offloading may produce outputs that differ slightly from runs without offloading. - Serving with the default KV cache manager V2 may cr `breaking:/deprecat`

## 训练与框架

- **pytorch/pytorch** ★106.4k · 站点提及 443 次 · 09-framework — 无新版，50+ 次提交，最新 `v2.16.0`（2026-12-17）
  - 2026-12-26 `329afc3a` Update torch-xpu-ops commit pin ( 211057)
  - 2026-12-26 `3e9445b7` [Inductor][Windows] Add /bigobj and resolve SLEEF path when link_libtorch=False ( 209536)
  - 2026-12-26 `0e7cd307` [Testcase Refactoring] Add hardware classification labels to test_hsdp_checkpoint ( 193662)
- **NVIDIA/Megatron-LM** ★18.9k · 站点提及 237 次 · 12-training — 无新版，45 次提交，最新 `core_v0.21.0`（2026-12-17）
  - 2026-12-25 `30968f9b` [MFSDP v2] Clean up uneven symmetric collective helpers and branching ( 10984)
  - 2026-12-25 `bc01d64b` [training] Fix YAML environment substitution on SafeLoader ( 10767)
  - 2026-12-24 `f1cd7f6b` Train DiffusionGemma with MLM's training loop ( 10321)
- **Dao-AILab/flash-attention** ★25.5k · 站点提及 194 次 · 12-training — 新增 1 个版本
  - `fa4-v4.0.0.beta45` (pre) 2026-12-23 — What's Changed * [CuTe, SM90] Skip redundant V descriptor updates in local forward by @YYuJLiu in https://github.com/Dao-AILab/flash-attention/pull/3249 * [CuTe, SM120] Add head_dim=512 forward and (1

## 编译器与算子

- **triton-lang/triton** ★20.8k · 站点提及 389 次 · 08-compiler — 无新版，13 次提交，最新 `v3.9.0`（2026-10-27）
  - 2026-12-26 `7b35e54a` [AMD] Allow TDM copies with block dimensions above 65535 ( 13295)
  - 2026-12-25 `36bc2d63` [AMD] Fix scratch allocation and program counts for multi-CTA launches ( 13310)
  - 2026-12-23 `c68bbcd2` [AMD] Hoist fences for multi-element non-relaxed global atomics ( 13380)

## 存储

- **ThinkParQ/beegfs** ★0.2k · 站点提及 235 次 · 05-storage — 窗口内无动静，最新 `8.5.0`（2026-12-18）

## 装机与系统

- **xcat2/xcat-core** ★0.4k · 站点提及 202 次 · 06-os — 无新版，3 次提交，最新 `2.20.1`（2026-12-15）
  - 2026-12-23 `aac15473` fix(xcat-core): xcat_pr_test is cancelled at 60 min on a slow runner
  - 2026-12-25 `5cc53630` Merge pull request 8140 from VersatusHPC/fix/xcat-pr-test-wire-off-by-default
  - 2026-12-21 `086d6a8a` Merge pull request 8078 from VersatusHPC/feat/2.21-leap16-part3-upstream
- **apptainer/apptainer** ★2.1k · 站点提及 158 次 · 07-cloud — 无新版，8 次提交，最新 `v1.6.1`（2026-12-15）
  - 2026-12-24 `e514b8a8` Build and test the Apptainer Docker image in CI
  - 2026-12-22 `2b4955c4` Fix cache clean --days removing recent OCI blobs
  - 2026-12-22 `6f28ff61` compensate for breaking change in vbauerstr/mpb 8.17.0

## 可观测性

- **NVIDIA/dcgm-exporter** ★2.0k · 站点提及 164 次 · 04-benchmark — 窗口内无动静，最新 `4.10.0`（2026-11-30）

## 检索与智能体（openaichat.cn）

- **qdrant/qdrant** ★36.2k · 站点提及 23 次 · 04-rag — 新增 1 个版本
  - `v1.21.0` 2026-12-21 — Change log Features 🎁 - 11820 - Enable PiPNN by default, build HNSW indices several times faster [docs] - 11554 - Add indexing_effort and indexing_algorithm HNSW parameters [docs, docs] - 12171, 12180 `deprecat/no longer/removed`

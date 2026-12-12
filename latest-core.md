# 上游发布雷达 · 7 天窗口

2026-12-12 07:55 +0000 生成 · tier=core · 覆盖 18 个仓库 · 新增发布 5 个仓库 / 共 8 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **SchedMD/slurm** ★4.6k · 站点提及 1000 次 · 07-cloud — 无新版，50+ 次提交，最新 `slurm-26-11-0-1`（2026-11-24）
  - 2026-12-02 `3dafc0a6` certmgr/script - Access the node token under the node lock
  - 2026-12-02 `bdfa2a12` slurmctld - Record a TLS certificate renewal under the node lock
  - 2026-11-30 `1b6a19a8` common - Check stepped ranges against the bitmap size in bit_unfmt()
- **kubernetes/kubernetes** ★128.9k · 站点提及 350 次 · 07-cloud — 新增 4 个版本
  - `v1.38.0-rc.1` (pre) 2026-12-10 — See kubernetes-announce@. Additional binary downloads are linked in the CHANGELOG. See the CHANGELOG for more details.
  - `v1.37.4` 2026-12-09 — See kubernetes-announce@. Additional binary downloads are linked in the CHANGELOG. See the CHANGELOG for more details.
  - `v1.36.8` 2026-12-09 — See kubernetes-announce@. Additional binary downloads are linked in the CHANGELOG. See the CHANGELOG for more details.
  - `v1.35.12` 2026-12-09 — See kubernetes-announce@. Additional binary downloads are linked in the CHANGELOG. See the CHANGELOG for more details.
- **containerd/containerd** ★21.6k · 站点提及 329 次 · 07-cloud — 无新版，12 次提交，最新 `v2.4.3`（2026-12-03）
  - 2026-12-05 `bc85b189` httpdbg: close request body on dump error
  - 2026-12-11 `9d7ccc71` keeping up with the latest k8s release candidate 38.rc1
  - 2026-12-08 `357cdc8f` Update to go1.27.5

## 网络与通信

- **NVIDIA/nccl** ★5.3k · 站点提及 673 次 · 03-cluster — 窗口内无动静，最新 `v2.32.7-1`（2026-11-24）
- **linux-rdma/rdma-core** ★2.5k · 站点提及 985 次 · 03-cluster — 无新版，35 次提交，最新 `v66.0`（2026-11-09）
  - 2026-07-21 `a05ad7f7` mlx5: Advertise adversarial mode support to kernel via GET_CONTEXT flag
  - 2026-08-02 `affd3fd5` mlx5: Store device-reported WQ limits as uint32_t
  - 2026-06-01 `a0ee5eb7` mlx5: Bound num_sys_page_map against uar[] in context setup
- **linux-rdma/perftest** ★1.1k · 站点提及 23 次 · 03-cluster — 新增 1 个版本
  - `26.10.10` 2026-12-06 — perftest: Fix handshake deadlock by adding timeouts Perftest: Add reason print to bl blka and select err Perftest: Handle timeout CM DREQ event Perftest: Support send with immediate over SRD Perftest:
- **open-mpi/ompi** ★2.7k · 站点提及 650 次 · 03-cluster — 无新版，15 次提交
  - 2026-12-09 `dcd7e1bd` MPI4PY: pacify some check about writability
  - 2026-12-08 `e3f75608` PMIX/PRRTE: advance shas
  - 2026-12-07 `8ddba212` osc/rdma: allocate the module with 64-byte alignment

## 推理引擎

- **vllm-project/vllm** ★98.7k · 站点提及 496 次 · 13-inference — 新增 1 个版本
  - `v0.35.0` 2026-12-08 — v0.35.0 Highlights This release features 1709 commits from 571 contributors (193 new)! * **New models**: Kimi K3.1 Pro is now fully servable across NVIDIA Blackwell and AMD MI355X with specialized dec `breaking change/deprecat/removed`
- **NVIDIA/TensorRT-LLM** ★15.3k · 站点提及 90 次 · 13-inference — 新增 1 个版本
  - `v1.4.0rc6` (pre) 2026-12-09 — Highlights - Known Issues - Serving with the default KV cache manager V2 may crash and stop serving all requests when a request outgrows the KV cache capacity with chunked prefill enabled. - Large-voc `breaking:/deprecat/no longer/revert`

## 训练与框架

- **pytorch/pytorch** ★105.9k · 站点提及 443 次 · 09-framework — 无新版，50+ 次提交，最新 `v2.15.0`（2026-10-28）
  - 2026-12-12 `6a267176` Validate xs leaf shapes in associative_scan ( 208723)
  - 2026-12-12 `2722eeea` add PYTORCH_VERSION_SUFFIX to append local build version suffix ( 165803)
  - 2026-12-12 `19394371` [muon] Add multi-tensor (foreach) Muon ( 206816)
- **NVIDIA/Megatron-LM** ★18.7k · 站点提及 237 次 · 12-training — 无新版，50+ 次提交，最新 `core_v0.20.1`（2026-11-19）
  - 2026-12-11 `14e48ee1` [feat] HybridStack grouped syntax and EP-overlap (2/4 of 4798) ( 4942)
  - 2026-12-11 `d8bdcec0` Build cross-attention Q/KV projections on the explicit TP group ( 9045)
  - 2026-12-11 `1873dbe8` Scatter the MoE padding mask over the model's TP group ( 9044)
- **Dao-AILab/flash-attention** ★25.4k · 站点提及 194 次 · 12-training — 新增 1 个版本
  - `fa4-v4.0.0.beta43` (pre) 2026-12-09 — What's Changed * [FA2] Guard zero seqlen_q/seqlen_k before CUDA kernel launches by @doubl3surprise in https://github.com/Dao-AILab/flash-attention/pull/3282 * [CuTe, SM100] Add an FP32-normalizer opti

## 编译器与算子

- **triton-lang/triton** ★20.7k · 站点提及 389 次 · 08-compiler — 无新版，50+ 次提交，最新 `v3.9.0`（2026-10-27）
  - 2026-12-12 `bc04fcf5` [FRONTEND] Require at least 32 K elements for E8M0 dot scales ( 13207)
  - 2026-12-11 `04c0c16f` [AMD] Account for native MXFP4 accuracy in gfx1250 matmul tests ( 13173)
  - 2026-12-11 `aad05e2c` [NVIDIA] Use relaxed shared stores for potentially redundant writers ( 13201)

## 存储

- **ThinkParQ/beegfs** ★0.2k · 站点提及 235 次 · 05-storage — 窗口内无动静，最新 `8.4.2`（2026-12-03）

## 装机与系统

- **xcat2/xcat-core** ★0.4k · 站点提及 202 次 · 06-os — 无新版，50+ 次提交，最新 `2.20.0`（2026-11-13）
  - 2026-12-10 `be21b718` fix(xcat-core): mknetboot dies on the resolver of an IPv6-only Ubuntu node
  - 2026-12-10 `8b5ac160` test(xcat-core): mknetboot dies on the resolver of an IPv6-only Ubuntu node
  - 2026-12-08 `580cd754` fix(xcat-core): openEuler repositories point at the EL yum tree
- **apptainer/apptainer** ★2.0k · 站点提及 158 次 · 07-cloud — 无新版，9 次提交，最新 `v1.6.0`（2026-12-01）
  - 2026-12-11 `e98a94c2` Test fakeroot mode 3 with --writable-tmpfs
  - 2026-12-11 `f017d252` Merge pull request 3998 from apptainer/dependabot/go_modules/main/mvdan.cc/sh/v3-3.15.0
  - 2026-12-11 `42c550f0` Merge pull request 3999 from apptainer/dependabot/go_modules/main/github.com/ccoveille/go-safecast/v2-2.1.2

## 可观测性

- **NVIDIA/dcgm-exporter** ★2.0k · 站点提及 164 次 · 04-benchmark — 窗口内无动静，最新 `4.10.0`（2026-11-30）

## 检索与智能体（openaichat.cn）

- **qdrant/qdrant** ★36.0k · 站点提及 23 次 · 04-rag — 无新版，2 次提交，最新 `v1.20.3`（2026-12-01）
  - 2026-12-07 `9195906a` Add CODEOWNERS to protect GitHub workflows ( 11960)
  - 2026-12-07 `7db256c0` Split debug-tools workflow into build and upload jobs ( 11958)

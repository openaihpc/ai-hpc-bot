# 上游发布雷达 · 7 天窗口

2026-12-14 06:55 +0000 生成 · tier=watch · 覆盖 34 个仓库 · 新增发布 14 个仓库 / 共 39 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **volcano-sh/volcano** ★6.2k · 站点提及 6 次 · 07-cloud — 无新版，8 次提交，最新 `v1.16.1`（2026-11-26）
  - 2026-12-10 `999f7b9c` fix(gangpreempt): preserve plugin ordering and cover ROI in E2E
  - 2026-12-03 `2df69806` fix(gangpreempt): reorder victim bundles by priority and ROI
  - 2026-12-08 `4fc74ae6` test(scheduler): simplify zero-victim placement unit tests
- **kubernetes-sigs/kueue** ★3.3k · 站点提及 2 次 · 07-cloud — 新增 2 个版本
  - `v0.21.1` 2026-12-10 — Changes since v0.21.0 : Actions Required Before Upgrading (No, really, you MUST read this before you upgrade) - **Minor releases:** Review the .0 release notes for each new minor version you cross; se `no longer/removed`
  - `v0.20.10` 2026-12-10 — Changes since v0.20.9 : Actions Required Before Upgrading (No, really, you MUST read this before you upgrade) - **Minor releases:** Review the .0 release notes for each new minor version you cross; se `no longer/removed`
- **kubernetes-sigs/node-feature-discovery** ★1.1k · 站点未展开 · 07-cloud — 无新版，19 次提交，最新 `v0.20.1`（2026-10-23）
  - 2026-12-13 `f7dda012` fix(deps): pin api/nfd golang.org/x/net to v0.64.0
  - 2026-12-13 `284c1607` Merge pull request 2684 from kubernetes-sigs/dependabot/go_modules/api/nfd/master/api-nfd-5d5016114d
  - 2026-12-13 `a7aaff60` Merge pull request 2705 from kubernetes-sigs/dependabot/go_modules/master/github.com/opencontainers/runc-1.6.0

## 网络与通信

- **openucx/ucx** ★1.8k · 站点提及 22 次 · 03-cluster — 无新版，34 次提交，最新 `v1.23.0`（2026-11-22）
  - 2026-12-13 `cece5869` UCP/PROTO: Select eligible lanes for GPU NIC failover ( 12532)
  - 2026-12-13 `6a9344c4` CODEOWNERS: Add owners for CUDA and IB. ( 12361)
  - 2026-12-13 `e9918380` UCP/DT: Accept SGL rkeys with a previous endpoint configuration ( 12285)

## 推理引擎

- **sgl-project/sglang** ★39.8k · 站点提及 14 次 · 13-inference — 无新版，50+ 次提交，最新 `v1.0.0`（2026-12-04）
  - 2026-12-14 `68aa558e` [Fix] mem_cache: Price the prefill window lag only where retirement applies it ( 57692)
  - 2026-12-14 `7130e121` [Refactor] mem_cache: Give window retirement and its price one owner ( 57655)
  - 2026-12-14 `3a518980` [Fix] mem_cache: Credit a streaming turn only with its record's window rows ( 57687)

## 训练与框架

- **deepspeedai/DeepSpeed** ★43.4k · 站点提及 67 次 · 09-framework — 新增 1 个版本
  - `v0.20.3` 2026-12-11 — What's Changed * Update version.txt after 0.20.2 release by @tohtana in https://github.com/deepspeedai/DeepSpeed/pull/9186 * fix(zenflow): use optimizer_z3.device instead of hardcoded cuda by @li-lizh
- **NVIDIA/TransformerEngine** ★3.6k · 站点提及 5 次 · 11-pretrain — 无新版，31 次提交，最新 `v2.21.0`（2026-11-10）
  - 2026-12-12 `92daed24` [PyTorch][common] Support row-scaled NVFP4 in te.ops.GroupedLinear ( 4071)
  - 2026-12-11 `4885d2cd` [All] Test head_dim 512 cuDNN attention and require cuDNN frontend 1.35.0 ( 3527)
  - 2026-12-11 `b2cd1da8` [PyTorch] Resolve default split_alignment in BF16 grouped MLP fusion ( 4078)

## 编译器与算子

- **openxla/xla** ★4.7k · 站点提及 16 次 · 08-compiler — 无新版，50+ 次提交
  - 2026-12-14 `1ec38175` Opt XLA CPU host kernel calls out of CFI.
  - 2026-12-13 `efcc0b0c` Drop constant literals safely when removing HLO instructions.
  - 2026-12-13 `4d874644` Validate operand counts and shape/sharding compatibility for memory annotation, LayoutConstraint, and compute-on-done custom calls in SpmdPartitioningVisitor::H
- **intel/llvm** ★1.6k · 站点提及 152 次 · 08-compiler — 新增 5 个版本
  - `nightly-2026-12-14` (pre) 2026-12-14 — Daily build 2026-12-14
  - `nightly-2026-12-12` (pre) 2026-12-12 — Daily build 2026-12-12
  - `nightly-2026-12-11` (pre) 2026-12-11 — Daily build 2026-12-11
  - `nightly-2026-12-10` (pre) 2026-12-10 — Daily build 2026-12-10

## 存储

- **ceph/ceph** ★17.3k · 站点提及 4 次 · 05-storage — 无新版，50+ 次提交
  - 2026-11-19 `238df8f0` osdc/Objecter: close unused core connections when hints are turned off
  - 2026-11-19 `7f827a19` osdc/Objecter: give up on core connections not connecting or answering
  - 2026-11-19 `205063a8` osdc/Objecter: re-register the watches of a core connection that resets

## 装机与系统

- **netbootxyz/netboot.xyz** ★12.8k · 站点未展开 · 06-os — 无新版，10 次提交，最新 `3.0.3`（2026-08-29）
  - 2026-12-11 `d8e90541` Version bump for netbootxyz/debian-squash:vyos-rolling new tag 2026.12.11-0019-rolling-fea15975
  - 2026-12-11 `ee539c16` Version bump for netbootxyz/debian-squash:clonezilla-stable-amd64 new tag 3.3.5-7-0790c10c
  - 2026-12-11 `fc45d86b` Version bump for netbootxyz/debian-squash:clonezilla-testing-amd64 new tag 3.3.5-6-7f56e939
- **NVIDIA/nvidia-container-toolkit** ★4.7k · 站点提及 10 次 · 04-benchmark — 无新版，11 次提交，最新 `v1.20.2`（2026-11-17）
  - 2026-12-03 `da5a91b5` Limit the GDS udev mount to the device database
  - 2026-12-11 `ad44fb78` Remount the params file tmpfs read-only
  - 2026-12-13 `b0345496` Merge pull request 2271 from cdesiniotis/harden-disable-dev-node-modification-hook

## 可观测性

- **prometheus/prometheus** ★68.4k · 站点提及 81 次 · 07-cloud — 新增 3 个版本
  - `v3.17.0` 2026-12-11 — TL;DR <img width="1344" height="756" alt="image" src="https://github.com/user-attachments/assets/b6bc79e7-01ce-4c2a-90b9-d653125f5e2f" / <img width="3200" height="1800" alt="image" src="https://github `deprecat/no longer/removed/revert`
  - `v3.13.7` 2026-12-09 — - [BUGFIX] Container images: Set --platform on per-arch Docker builds so non-amd64 images build and publish properly. 19437
  - `v3.17.0-rc.1` (pre) 2026-12-08 — Small rc bump to include big opt-in optimization for remote write users 🤗 <img width="3200" height="1800" alt="image" src="https://github.com/user-attachments/assets/81880ca2-458b-49fb-ac11-d2755297e8
- **prometheus/node_exporter** ★14.0k · 站点提及 9 次 · 07-cloud — 无新版，2 次提交，最新 `v1.13.1`（2026-11-19）
  - 2026-12-09 `d5fab23c` Update common Prometheus files ( 3945)
  - 2026-12-10 `0b4b4ee3` docs: Remove retired Go Report Card badge ( 3947)
- **grafana/grafana** ★78.5k · 站点提及 18 次 · 07-cloud — 新增 6 个版本
  - `v13.4.0` 2026-12-08 — Download page What's new highlights Security - Security: Fix CVE-2026-88965 Features and enhancements - **Alerting:** Ignore Threshold expression evaluators in rule fingerprint 136385, @yuri-tceretian `breaking change/deprecat/removed`
  - `v13.3.3` 2026-12-08 — Download page What's new highlights Security - Security: Fix CVE-2026-111006 - Security: Fix CVE-2026-88965 Bug fixes - **Homepage:** Fix firing alerts failing to load for users in many teams 139098, 
  - `v13.2.8` 2026-12-08 — Download page What's new highlights Security - Security: Fix CVE-2026-111006 - Security: Fix CVE-2026-88965 Bug fixes - **Dashboards:** Keep tags set on a new dashboard when saving it 131499, [@grafan
  - `v13.1.12` 2026-12-08 — Download page What's new highlights Security - Security: Fix CVE-2026-111006 - Security: Fix CVE-2026-88965 - Security: Fix CVE-2026-89048

## 硬件与带外

- **openbmc/openbmc** ★2.6k · 站点未展开 · 03-cluster — 无新版，50+ 次提交，最新 `2.18.0`（2025-05-30）
  - 2026-12-14 `8c225c76` bmcweb: srcrev bump cad0e6da6b..c4481bd2fe
  - 2026-12-14 `b91888d8` libpldm: srcrev bump 0582d98b3c..8d570f4900
  - 2026-12-11 `1df42721` meta-google: gbmc-bridge: Advertise encoded routes as /125, keep one /124
- **ipmitool/ipmitool** ★1.6k · 站点提及 18 次 · 03-cluster — 窗口内无动静，最新 `IPMITOOL_1_8_19`（2022-08-30）

## 开发环境

- **coder/code-server** ★80.1k · 站点提及 13 次 · 07-cloud — 新增 2 个版本
  - `v4.150.0` 2026-12-10 — Code v1.150.0 Changed - Update to Code 1.150.0
  - `v4.149.1` 2026-12-09 — Code v1.149.1 Changed - Update to Code 1.149.1 Added - New flag --app-icon that sets the favicon and PWA icon from a PNG or SVG file, so an instance renamed with --app-name can show a matching icon. F
- **jupyterhub/jupyterhub** ★8.4k · 站点提及 27 次 · 07-cloud — 无新版，15 次提交
  - 2026-11-20 `100d647d` jsx: remove unused duplicate bootstrap
  - 2026-11-20 `2ab17c4a` make jsx testing render match real page context
  - 2026-11-20 `564b4e8d` jsx: fix npm run hot with updated webpack/express

## 科学计算软件

- **lammps/lammps** ★3.2k · 站点提及 24 次 · 15-ai-science — 新增 1 个版本
  - `stable_30Sep2026_update2` 2026-12-13 — This is the second update to the 30 September 2026 stable release that fixes bugs and addresses issues that were backported from the development version since the first update. The following individua
- **gromacs/gromacs** ★1.0k · 站点提及 18 次 · 15-ai-science — 窗口内无动静

## AI4S 模型

- **deepmodeling/deepmd-kit** ★2.1k · 站点提及 18 次 · 15-ai-science — 新增 1 个版本
  - `v3.2.1` 2026-12-09 — Highlights DPA4.5, DPA4C, and Long-Range / Short-Range Physics - **DPA4.5 models & JAX support**: Introduces **DPA4.5** presets for pt_expt and **JAX** with per-block cutoffs and mixing depth, measure `breaking change/deprecat/removed`
- **google-deepmind/alphafold** ★15.0k · 站点提及 56 次 · 15-ai-science — 窗口内无动静，最新 `v2.3.2`（2023-04-05）
- **huggingface/transformers** ★169.8k · 站点提及 30 次 · 11-pretrain — 新增 2 个版本
  - `v5.27.1` 2026-12-11 — Patch release v5.27.1 This patch fixes a few issues for Inkling 2 and other minor problems. See the full list below: - Keep the Inkling 2 Loop message gates' down_proj out of quantization ( 51740) by 
  - `v5.27.0` 2026-12-07 — Release v5.27.0 New Model additions Cohere ASR v2 <img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/4002be53-6291-49cf-b76a-702ee4769ee4" / Cohere ASR v2 is a `breaking change`

## 检索与智能体（openaichat.cn）

- **elastic/elasticsearch** ★79.5k · 站点提及 11 次 · 04-rag — 新增 1 个版本
  - `v9.6.0` 2026-12-07 — Downloads: https://elastic.co/downloads/elasticsearch Release notes: https://www.elastic.co/docs/release-notes/elasticsearch elasticsearch-9.6.0-release-notes
- **facebookresearch/faiss** ★42.1k · 站点提及 9 次 · 04-rag — 无新版，24 次提交，最新 `v1.16.1`（2026-12-04）
  - 2026-12-12 `2f25f086` Use fused multiply-add in the NEON SQ distance loops ( 6079)
  - 2026-12-12 `d8d1b0e3` Decode 4-bit and 6-bit SQ codes with NEON instructions ( 6078)
  - 2026-12-11 `2bfb420a` Add mmap support for IVFRaBitQSSD RAM batches ( 6065)
- **explodinggradients/ragas** ★16.6k · 站点提及 6 次 · 10-eval-safety — 窗口内无动静，最新 `v0.4.4`（2026-11-14）
- **openai/openai-agents-python** ★31.2k · 站点提及 6 次 · 05-agent — 新增 3 个版本
  - `v1.0.0-alpha.6` (pre) 2026-12-09 — Alpha.6 lets you choose a model provider for each agent and sign in locally with ChatGPT. You can keep history on the Responses API or import a text conversation from Classic SQLite. Handoffs can now  `breaking change/deprecat`
  - `v0.27.0` 2026-12-09 — 0.27.0 (2026-12-09) Features * **realtime:** include the call ID in tool start and end events ( 6450) (383b222) * **tracing:** let processors opt in to function tool call IDs ( 6526) (82a5816) Bug Fix `breaking change`
  - `v1.0.0-alpha.5` (pre) 2026-12-07 — OpenAI Agents SDK v1.0.0-alpha.5 Sandbox commands and command hooks can now read variables such as DOCKER_HOST from the executor. Set inherit_env="all" on Sandbox when you create or restore a session.
- **huggingface/sentence-transformers** ★19.4k · 站点提及 3 次 · 04-rag — 无新版，3 次提交，最新 `v6.3.0`（2026-11-11）
  - 2026-12-11 `901925bb` [docs] Replace two dead links in the parallel-sentence-mining and Quora examples ( 4557)
  - 2026-12-10 `6025f18a` Preserve code_revision when loading the backbone ( 4554)
  - 2026-12-11 `a38bfbca` Bump astral-sh/setup-uv from 10.4.0 to 10.4.2 in the actions group ( 4562)
- **pgvector/pgvector** ★24.0k · 站点提及 2 次 · 12-industry — 无新版，25 次提交
  - 2026-12-11 `0deb5b5b` Added instructions for pacman [skip ci]
  - 2026-12-10 `d31e0ef6` Fixed flaky test [skip ci]
  - 2026-12-10 `dbc61b5b` Fixed CI
- **langchain-ai/langchain** ★150.8k · 站点未展开 · 04-rag — 新增 10 个版本
  - `langchain-openai==1.8.9` 2026-12-12 — Changes since langchain-openai==1.8.8 test(openai): pin test_tool_use to Chat Completions ( 42427) test(openai): replace retired gpt-5-nano integration model ( 42426) release(openai): 1.8.9 ( 42424) c
  - `langchain-mistralai==1.2.1` 2026-12-11 — Changes since langchain-mistralai==1.2.0 release(mistralai): 1.2.1 ( 42402) fix(mistralai): merge streamed tool call deltas at index 0 ( 42399) chore(core): bump LangSmith and LangGraph SDK minimums (
  - `langchain-fireworks==1.8.1` 2026-12-11 — Changes since langchain-fireworks==1.8.0 release(fireworks): 1.8.1 ( 42425) chore(model-profiles): refresh model profile data ( 42395) chore(model-profiles): refresh model profile data ( 42374) chore(
  - `langchain-anthropic==1.9.1` 2026-12-11 — Changes since langchain-anthropic==1.9.0 release(anthropic): 1.9.1 ( 42423) chore(core): bump LangSmith and LangGraph SDK minimums ( 42383) feat(anthropic): require a finish signal by default on Anthr
- **run-llama/llama_index** ★53.3k · 站点未展开 · 04-rag — 窗口内无动静，最新 `v0.14.26`（2026-11-13）
- **langgenius/dify** ★163.0k · 站点未展开 · 05-agent — 新增 1 个版本
  - `1.21.0` 2026-12-11 — **Dify 1.21.0 opens your workspace to personal agents, external A2A agents, and tighter Agent guardrails.** Connect MCP hosts directly to Dify's OpenAPI endpoints, export app and Agent logs as CSV, an `breaking change/removed`
- **infiniflow/ragflow** ★95.5k · 站点未展开 · 04-rag — 新增 1 个版本
  - `v1.1.0` 2026-12-07 — v1.1.0 Released on Dec 7, 2026 Highlights 1. UI redesign: The redesigned interface is easier to use. 2. Model support: Added support for MiniMax M3.1-Flash, MiniMax M4, Unlimited-OCR-2, and PaddleOCR- `deprecat/no longer/revert`

# 上游发布雷达 · 7 天窗口

2026-12-27 21:14 +0000 生成 · tier=watch · 覆盖 34 个仓库 · 新增发布 8 个仓库 / 共 24 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **volcano-sh/volcano** ★6.2k · 站点提及 6 次 · 07-cloud — 无新版，14 次提交，最新 `v1.16.1`（2026-11-26）
  - 2026-12-24 `5ca86981` scheduler: initialize the shared snapshot when a session opens
  - 2026-12-17 `20b92198` scheduler: share the session snapshot for affinity scoring
  - 2026-12-16 `7b91df81` nodeorder: synchronize session snapshot affinity indexes
- **kubernetes-sigs/kueue** ★3.3k · 站点提及 2 次 · 07-cloud — 无新版，50+ 次提交，最新 `v0.21.2`（2026-12-17）
  - 2026-12-27 `06c622d0` Job: validate an empty job-min-parallelism annotation on update ( 21678)
  - 2026-12-27 `58cc8d3e` cleanup: document why LeaderWorkerSet QueueLabel backfill is retained ( 21535)
  - 2026-12-27 `b65e5da1` MultiKueue: reuse admissionChecksUsingConfig in queueReconcileForConfigUsers ( 21680)
- **kubernetes-sigs/node-feature-discovery** ★1.1k · 站点未展开 · 07-cloud — 无新版，24 次提交，最新 `v0.20.1`（2026-10-23）
  - 2026-12-25 `0b2a6c98` docs(api): regenerate the reference with crd-ref-docs v0.3.0
  - 2026-12-24 `958f0655` operator: synchronize OLM bundle CRD validation
  - 2026-12-23 `ec50ea9e` operator: validate worker security context at admission

## 网络与通信

- **openucx/ucx** ★1.8k · 站点提及 22 次 · 03-cluster — 无新版，13 次提交，最新 `v1.23.0`（2026-11-22）
  - 2026-12-23 `8c6f1f52` UCT/GDA: Support GPU polling of RDMA writes with immediate ( 12557)
  - 2026-12-23 `8c5b892d` TEST/GTEST: Address VMM test review follow-ups from 12145 ( 12634)
  - 2026-12-22 `f8b8f991` UCT/CUDA_IPC: Use configured bandwidth in estimate_perf ( 12655)

## 推理引擎

- **sgl-project/sglang** ★40.2k · 站点提及 14 次 · 13-inference — 新增 1 个版本
  - `v1.0.1` 2026-12-22 — Highlights *2256 PRs from 485 contributors.* New models Model Type Cookbook --- --- --- Qwen4-35B-A3B LLM / VLM link Mistral-Large-4 LLM / VLM link Inkling-2-Small LLM / VLM link Inkling-2-Mini LLM /  `breaking change/deprecat/no longer/removed`

## 训练与框架

- **deepspeedai/DeepSpeed** ★43.5k · 站点提及 67 次 · 09-framework — 新增 1 个版本
  - `v0.20.4` 2026-12-22 — What's Changed * Update version.txt after 0.20.3 release by @tohtana in https://github.com/deepspeedai/DeepSpeed/pull/9276 * Fix ZeRO-3 checkpoint conversion with --debug by @vineethsaivs in https://g
- **NVIDIA/TransformerEngine** ★3.6k · 站点提及 5 次 · 11-pretrain — 无新版，4 次提交，最新 `v2.22.0`（2026-12-18）
  - 2026-12-24 `d86ae3f0` [Docs] Add TE develop and review agent skills ( 3942)
  - 2026-12-23 `6e336440` [PyTorch] Always add the fused weight gradient into main_grad ( 4176)
  - 2026-12-22 `bbaa23d8` [JAX] Fix DuplicateSpecError in GEMM partitioning when the batch dim is sharded on a mesh-axis tuple ( 4150)

## 编译器与算子

- **openxla/xla** ★4.7k · 站点提及 16 次 · 08-compiler — 无新版，50+ 次提交
  - 2026-12-27 `792f8599` Automated Code Change
  - 2026-12-27 `285836d6` [XLA:GPU] Match Triton computation exceptions in PriorityFusion
  - 2026-12-27 `fa5739ec` [XLA:GPU] Check Triton grid limits from Schedule instead of root shapes
- **intel/llvm** ★1.6k · 站点提及 152 次 · 08-compiler — 新增 4 个版本
  - `nightly-2026-12-27` (pre) 2026-12-27 — Daily build 2026-12-27
  - `nightly-2026-12-26` (pre) 2026-12-26 — Daily build 2026-12-26
  - `nightly-2026-12-25` (pre) 2026-12-25 — Daily build 2026-12-25
  - `nightly-2026-12-23` (pre) 2026-12-23 — Daily build 2026-12-23

## 存储

- **ceph/ceph** ★17.4k · 站点提及 4 次 · 05-storage — 无新版，50+ 次提交
  - 2026-12-24 `adef3e62` crimson/osd: do not copy from beyond the end of the next clone
  - 2026-12-27 `33f04936` qa/suites/crimson-rados/thrash: enable rollback
  - 2026-12-23 `1a36acd7` crimson/osd: fix a write of no data that is behind the end of the object

## 装机与系统

- **netbootxyz/netboot.xyz** ★12.9k · 站点未展开 · 06-os — 无新版，28 次提交，最新 `3.0.3`（2026-08-29）
  - 2026-12-26 `c71be11f` Version bump for netbootxyz/debian-squash:grml-small-amd64 new tag 2026.12-065c7c0e
  - 2026-12-26 `7107a3bd` Version bump for netbootxyz/debian-squash:grml-full-amd64 new tag 2026.12-55e41653
  - 2026-12-26 `357919f1` Version bump for netbootxyz/debian-squash:grml-full-arm64 new tag 2026.12-25abf756
- **NVIDIA/nvidia-container-toolkit** ★4.7k · 站点提及 10 次 · 04-benchmark — 窗口内无动静，最新 `v1.20.3`（2026-12-14）

## 可观测性

- **prometheus/prometheus** ★68.5k · 站点提及 81 次 · 07-cloud — 无新版，34 次提交，最新 `v3.17.0`（2026-12-11）
  - 2026-12-27 `af9983c9` config: return an error for an empty alertmanagers entry ( 21003)
  - 2026-12-25 `e3582518` textparse [PERF]: cache negative StartTimestamp lookups in OpenMetricsParser ( 20366)
  - 2026-12-25 `18f12be4` promql: return NaN from date functions for NaN and infinite samples ( 19831)
- **prometheus/node_exporter** ★14.1k · 站点提及 9 次 · 07-cloud — 窗口内无动静，最新 `v1.13.1`（2026-11-19）
- **grafana/grafana** ★78.6k · 站点提及 18 次 · 07-cloud — 新增 6 个版本
  - `v13.4.1` 2026-12-22 — Download page What's new highlights Security - Security: Fix CVE-2026-110329 - Security: Fix CVE-2026-111006 - Security: Fix CVE-2026-119063 - Security: Fix CVE-2026-130388 - Security: Fix CVE-2026-13
  - `v13.3.4` 2026-12-22 — Download page What's new highlights Security - Security: Fix CVE-2026-110329 - Security: Fix CVE-2026-111023 - Security: Fix CVE-2026-119063 - Security: Fix CVE-2026-130388 - Security: Fix CVE-2026-13
  - `v13.2.9` 2026-12-22 — Download page What's new highlights Security - Security: Fix CVE-2026-110329 - Security: Fix CVE-2026-111023 - Security: Fix CVE-2026-119063 - Security: Fix CVE-2026-130388 - Security: Fix CVE-2026-13
  - `v13.1.13` 2026-12-22 — Download page What's new highlights Security - Security: Fix CVE-2026-110329 - Security: Fix CVE-2026-111019 - Security: Fix CVE-2026-111023 - Security: Fix CVE-2026-119063 - Security: Fix CVE-2026-13

## 硬件与带外

- **openbmc/openbmc** ★2.6k · 站点未展开 · 03-cluster — 无新版，50+ 次提交，最新 `2.18.0`（2025-05-30）
  - 2026-12-27 `5f688087` meta-raspberrypi: remove the dangling symlink
  - 2026-12-27 `cfc355d4` phosphor-led-manager: srcrev bump ec6e72ef26..7f2c894a9d
  - 2026-12-27 `890ba01e` bmcweb: srcrev bump 872a170d74..ad75216880
- **ipmitool/ipmitool** ★1.6k · 站点提及 18 次 · 03-cluster — 窗口内无动静，最新 `IPMITOOL_1_8_19`（2022-08-30）

## 开发环境

- **coder/code-server** ★80.1k · 站点提及 13 次 · 07-cloud — 窗口内无动静，最新 `v4.151.0`（2026-12-17）
- **jupyterhub/jupyterhub** ★8.4k · 站点提及 27 次 · 07-cloud — 无新版，2 次提交
  - 2026-12-23 `259db93a` Merge pull request 5642 from jupyterhub/dependabot/npm_and_yarn/jsx/postcss-selector-parser-7.2.1
  - 2026-12-23 `3a53f67a` Bump postcss-selector-parser from 7.1.6 to 7.2.1 in /jsx

## 科学计算软件

- **lammps/lammps** ★3.2k · 站点提及 24 次 · 15-ai-science — 无新版，50+ 次提交，最新 `stable_30Sep2026_update2`（2026-12-13）
  - 2026-12-25 `b20f3f85` address performance regression in KOKKOS granular styles resulting in a significant boost
  - 2026-12-25 `4316eee9` relax overly strict test
  - 2026-12-25 `f4a450db` fix minor issue reported by coverity scan
- **gromacs/gromacs** ★1.0k · 站点提及 18 次 · 15-ai-science — 窗口内无动静

## AI4S 模型

- **deepmodeling/deepmd-kit** ★2.1k · 站点提及 18 次 · 15-ai-science — 无新版，12 次提交，最新 `v3.2.1`（2026-12-09）
  - 2026-12-25 `7405bd8c` fix(freeze): clarify inference optimization progress ( 6281)
  - 2026-12-24 `7baf5f03` docs(lammps): explain how to compare repeated trajectories ( 6267)
  - 2026-12-24 `b6a9e5fb` build(pt): warn when CUDA_HOME is unset for CUDA source builds ( 6263)
- **google-deepmind/alphafold** ★15.0k · 站点提及 56 次 · 15-ai-science — 窗口内无动静，最新 `v2.3.2`（2023-04-05）
- **huggingface/transformers** ★170.4k · 站点提及 30 次 · 11-pretrain — 无新版，26 次提交，最新 `v5.27.1`（2026-12-11）
  - 2026-12-24 `f49b28ca` Add sequence classification capability to Granite models ( 44215)
  - 2026-12-24 `6629d716` Restore token_type_ids in tokenizers that lost them in v5 ( 52089)
  - 2026-12-24 `46bde5fc` Don't freeze or sync private Trackio runs to a public static Space ( 51026)

## 检索与智能体（openaichat.cn）

- **elastic/elasticsearch** ★79.7k · 站点提及 11 次 · 04-rag — 新增 2 个版本
  - `v9.5.9` 2026-12-22 — Downloads: https://elastic.co/downloads/elasticsearch Release notes: https://www.elastic.co/docs/release-notes/elasticsearch elasticsearch-9.5.9-release-notes
  - `v8.19.27` 2026-12-22 — Downloads: https://elastic.co/downloads/elasticsearch Release notes: https://www.elastic.co/guide/en/elasticsearch/reference/8.19/release-notes-8.19.27.html
- **facebookresearch/faiss** ★42.2k · 站点提及 9 次 · 04-rag — 无新版，28 次提交，最新 `v1.16.1`（2026-12-04）
  - 2026-12-24 `b5f564c3` Handle the partial last block in the NEON QT_8bit inner product distance computer ( 6165)
  - 2026-12-23 `1081eaf9` Vectorize standalone SQ4 and SQ8 decode on RISC-V ( 5688)
  - 2026-12-23 `cb59954f` Require FMA, F16C and POPCNT for the AVX2 dispatch level ( 5932)
- **explodinggradients/ragas** ★16.7k · 站点提及 6 次 · 10-eval-safety — 窗口内无动静，最新 `v0.4.4`（2026-11-14）
- **openai/openai-agents-python** ★31.6k · 站点提及 6 次 · 05-agent — 新增 2 个版本
  - `v0.30.0` 2026-12-24 — 0.30.0 (2026-12-24) Features * configure the input format for initial guardrails ( 6951) (f16f532) Bug Fixes * allow input before a pending handoff on resume ( 6957) (c5b16f3) * allow RunState.add_inp `removed`
  - `v0.29.0` 2026-12-21 — 0.29.0 (2026-12-21) Features * add an optional A2A Agent executor ( 6670) (838fd6d) * add camera-assisted clothing stock checks to the GPT-Live example (c671013) * add cooperative cancellation for non
- **huggingface/sentence-transformers** ★19.4k · 站点提及 3 次 · 04-rag — 无新版，40 次提交，最新 `v6.3.0`（2026-11-11）
  - 2026-12-24 `127d1dea` Fix typo in query generation example comment ( 4720)
  - 2026-12-23 `4fd724b2` Warn about overlapping training dataset column names ( 4543)
  - 2026-12-23 `dc4839f6` [docs] Replace deprecated arguments in SparseEncoder training overview ( 4526)
- **pgvector/pgvector** ★24.1k · 站点提及 2 次 · 12-industry — 无新版，26 次提交
  - 2026-12-26 `e0ad4e01` Fixed warning
  - 2026-12-26 `e5e354d0` Guard target_clones with __GLIBC__ instead of __gnu_linux__ ( 1106) ( 1108)
  - 2026-12-23 `097668d9` Removed unneeded checks [skip ci]
- **langchain-ai/langchain** ★151.3k · 站点未展开 · 04-rag — 新增 7 个版本
  - `langchain-core==1.9.7` 2026-12-26 — Changes since langchain-core==1.9.6 release(core): 1.9.7 ( 42663) fix(core): default to empty properties in BaseTool.args ( 39916) chore(core): add @override annotations ( 42582) chore(core): bump myp
  - `langchain-anthropic==1.9.3` 2026-12-22 — Changes since langchain-anthropic==1.9.2 release(anthropic): 1.9.3 ( 42594) fix(anthropic,langchain): parse structured output from the last text block ( 42593) feat(anthropic): support Claude Opus 5.6
  - `langchain==1.7.1` 2026-12-21 — Changes since langchain==1.7.0 release(langchain): 1.7.1 ( 42573) fix(langchain): apply the default trace policy to the model node ( 42569) fix(langchain): detect IPv6 in PIIMiddleware ( 42521) fix(la
  - `langchain-openrouter==0.3.1` 2026-12-21 — Changes since langchain-openrouter==0.3.0 test(openrouter): replace retired audio test model ( 42579) release(openrouter): 0.3.1 ( 42576) chore(model-profiles): refresh model profile data ( 42559) fea
- **run-llama/llama_index** ★53.4k · 站点未展开 · 04-rag — 无新版，1 次提交，最新 `v0.14.26`（2026-11-13）
  - 2026-12-21 `84453fa8` feat(anthropic): Add support for Claude Opus 5.6 & Sonnet 5.6 ( 25080)
- **langgenius/dify** ★163.8k · 站点未展开 · 05-agent — 新增 1 个版本
  - `1.21.1` 2026-12-25 — **Dify 1.21.1 lets you build and test apps from Claude Code or Codex and choose what each connected MCP agent can access.** Point and Talk turns a spoken or typed request into edits on your workflow c `breaking change/no longer/revert`
- **infiniflow/ragflow** ★96.0k · 站点未展开 · 04-rag — 无新版，50+ 次提交，最新 `nightly`（2025-12-01）
  - 2026-12-27 `18f03a43` fix(cli): add commend to add deepdoc worker ( 24271)
  - 2026-12-27 `1af50550` feat(i18n): add 96 missing Arabic strings ( 24258)
  - 2026-12-26 `03efdff6` feat(cli): add deepdoc admin commands ( 24248)

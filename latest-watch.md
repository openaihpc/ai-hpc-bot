# 上游发布雷达 · 7 天窗口

2026-12-20 20:24 +0000 生成 · tier=watch · 覆盖 34 个仓库 · 新增发布 8 个仓库 / 共 21 个版本

> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。

## 调度与云原生

- **volcano-sh/volcano** ★6.2k · 站点提及 6 次 · 07-cloud — 无新版，11 次提交，最新 `v1.16.1`（2026-11-26）
  - 2026-12-14 `54b29d12` refactor(gangpreempt): align preemptionPolicy check and tests with 6470
  - 2026-12-14 `5c09fdfa` fix(gangpreempt): respect pod preemptionPolicy Never
  - 2026-12-14 `8c7b6f73` vgpu: offer every free instance profile of a MIG geometry
- **kubernetes-sigs/kueue** ★3.3k · 站点提及 2 次 · 07-cloud — 新增 2 个版本
  - `v0.21.2` 2026-12-17 — Changes since v0.21.1 : Actions Required Before Upgrading (No, really, you MUST read this before you upgrade) - **Minor releases:** Review the .0 release notes for each new minor version you cross; se `no longer`
  - `v0.20.11` 2026-12-17 — Changes since v0.20.10 : Actions Required Before Upgrading (No, really, you MUST read this before you upgrade) - **Minor releases:** Review the .0 release notes for each new minor version you cross; s `no longer`
- **kubernetes-sigs/node-feature-discovery** ★1.1k · 站点未展开 · 07-cloud — 无新版，35 次提交，最新 `v0.20.1`（2026-10-23）
  - 2026-12-14 `822196d8` feat(demo): add nfd-lab, a hands-on lab to learn NFD on kind
  - 2026-12-16 `b362bf7b` source/cpu: test that other topology read errors fail discovery
  - 2026-12-03 `9c811aa0` source/cpu: keep topology when an offline CPU lacks sysfs data

## 网络与通信

- **openucx/ucx** ★1.8k · 站点提及 22 次 · 03-cluster — 无新版，26 次提交，最新 `v1.23.0`（2026-11-22）
  - 2026-12-20 `ebf5e165` AZP/TESTS: Run all test applications under a timeout ( 12337)
  - 2026-12-20 `57b786fa` JUCX: Return after a failed memory map ( 12358)
  - 2026-12-20 `263dd52c` UCS/SYS: Load configured modules in order before scanning directories ( 12351)

## 推理引擎

- **sgl-project/sglang** ★40.0k · 站点提及 14 次 · 13-inference — 无新版，50+ 次提交，最新 `v1.0.0`（2026-12-04）
  - 2026-12-20 `754bf0f4` [Perf] diffusion/anima: Use a BF16 lookup kernel for large erf GELU inputs on SM103 ( 59403)
  - 2026-12-20 `876c8e6e` [Fix] xpu: Complete the XPU prefill graph runner stub for DFly ( 59963)
  - 2026-12-20 `cff9c74e` [Fix] linear_attn: Return intermediate chunk states from CuteDSL GDN prefill for Mamba prefix tracking ( 59856)

## 训练与框架

- **deepspeedai/DeepSpeed** ★43.5k · 站点提及 67 次 · 09-framework — 无新版，16 次提交，最新 `v0.20.3`（2026-12-11）
  - 2026-12-20 `dc1ba47f` [Feature] Extend affine live-state transfer to CPU-offloaded optimizer storage ( 8905)
  - 2026-12-18 `d37cb287` [rollout] Affine weight-sync building block: ZeRO storage into a tensor-parallel inference copy, shard to shard ( 9045)
  - 2026-12-18 `d4f8ff8c` test(reflow): scope the worker-CPU placement check to each rank's partition ( 9277)
- **NVIDIA/TransformerEngine** ★3.6k · 站点提及 5 次 · 11-pretrain — 新增 1 个版本
  - `v2.22.0` 2026-12-18 — Transformer Engine v2.22 Release Notes Key Features and Enhancements - [PyTorch] Added experimental sparse attention support for DSv4 through DSv4Attention , Compressor , Indexer , dense_indexer_loss_ `breaking change/deprecat/removed`

## 编译器与算子

- **openxla/xla** ★4.7k · 站点提及 16 次 · 08-compiler — 无新版，50+ 次提交
  - 2026-12-20 `cee0abb1` Clarify TilingSpace size contracts and AGENTS.md invariant guidance.
  - 2026-12-20 `fc2f7df6` Automated rollback of changelist 1048924785: [XLA:CPU] Do not fuse real trig ops into reusing consumers.
  - 2026-12-20 `bf6a09fe` Confirm donation after destination setup in CopyFromCpuToMemorySpace.
- **intel/llvm** ★1.6k · 站点提及 152 次 · 08-compiler — 新增 8 个版本
  - `nightly-2026-12-20` (pre) 2026-12-20 — Daily build 2026-12-20
  - `nightly-2026-12-19` (pre) 2026-12-19 — Daily build 2026-12-19
  - `nightly-2026-12-18` (pre) 2026-12-18 — Daily build 2026-12-18
  - `v7.2.1` 2026-12-16 — Components included in the release - clang version 23.1.1 - SYCL runtime version 9.0.0 (as indicated by predefined macros __LIBSYCL_MAJOR_VERSION , __LIBSYCL_MINOR_VERSION and __LIBSYCL_PATCH_VERSION 

## 存储

- **ceph/ceph** ★17.3k · 站点提及 4 次 · 05-storage — 无新版，50+ 次提交
  - 2026-12-19 `283de3f3` qa/standalone: test the scrub_purged_snaps command
  - 2026-12-19 `a4a7f5d8` qa/standalone/crimson: an OSD returning after its next maps were trimmed
  - 2026-12-19 `5740a629` crimson/osd: skip the missing osdmap epochs when a PG advances

## 装机与系统

- **netbootxyz/netboot.xyz** ★12.9k · 站点未展开 · 06-os — 无新版，6 次提交，最新 `3.0.3`（2026-08-29）
  - 2026-12-18 `1615c011` Version bump for netbootxyz/debian-squash:vyos-rolling new tag 2026.12.15-0019-rolling-fea15975
  - 2026-12-18 `a79955cb` Version bump for netbootxyz/debian-squash:clonezilla-testing-amd64 new tag 3.3.5-11-7f56e939
  - 2026-12-17 `0172e3f9` Version bump for netbootxyz/ubuntu-squash:clonezilla-testing-amd64 new tag 20261214-tenacious-2558197c
- **NVIDIA/nvidia-container-toolkit** ★4.7k · 站点提及 10 次 · 04-benchmark — 新增 1 个版本
  - `v1.20.3` 2026-12-14 — NOTE: This release is a unified release of the NVIDIA Container Toolkit that consists of the following packages: * libnvidia-container 1.20.3 * nvidia-container-toolkit 1.20.3 The packages for this re `no longer`

## 可观测性

- **prometheus/prometheus** ★68.5k · 站点提及 81 次 · 07-cloud — 无新版，50+ 次提交，最新 `v3.17.0`（2026-12-11）
  - 2026-08-11 `42e80e71` textparse: pin golex and validate generated lexers
  - 2026-12-18 `9ec66d50` Fixup: check if we have any mmap markers
  - 2026-12-17 `978434c6` promql: use synctest for TestQueryConcurrency ( 20836)
- **prometheus/node_exporter** ★14.1k · 站点提及 9 次 · 07-cloud — 无新版，2 次提交，最新 `v1.13.1`（2026-11-19）
  - 2026-12-17 `84e12f95` Update common Prometheus files ( 3960)
  - 2026-12-19 `c6e43ff0` chore: Update systemd library ( 3965)
- **grafana/grafana** ★78.6k · 站点提及 18 次 · 07-cloud — 无新版，50+ 次提交，最新 `v13.4.0`（2026-12-08）
  - 2026-12-20 `245bff35` Operators: Register standalone Enterprise operators through Wire ( 140927)
  - 2026-12-19 `ab3d9b94` I18n: Download translations from Crowdin ( 140968)
  - 2026-12-18 `9b6eec7b` Alerting: Run alert state and the scheduler on enginerule.Rule ( 140748)

## 硬件与带外

- **openbmc/openbmc** ★2.6k · 站点未展开 · 03-cluster — 无新版，50+ 次提交，最新 `2.18.0`（2025-05-30）
  - 2026-12-19 `d50f7fe3` libpldm: srcrev bump 36d29f4698..d83b44770e
  - 2026-12-19 `943e943e` libpldm: srcrev bump 212208a3f8..36d29f4698
  - 2026-12-19 `68de6b69` phosphor-host-ipmid: srcrev bump 6659c1c232..bd0a97c0ac
- **ipmitool/ipmitool** ★1.6k · 站点提及 18 次 · 03-cluster — 窗口内无动静，最新 `IPMITOOL_1_8_19`（2022-08-30）

## 开发环境

- **coder/code-server** ★80.1k · 站点提及 13 次 · 07-cloud — 新增 1 个版本
  - `v4.151.0` 2026-12-17 — Code v1.151.0 Fixed - A malformed session cookie that looks like a password hash no longer makes every request fail with a 500. It is now treated as an invalid cookie. Changed - Update to Code 1.151.0 `no longer`
- **jupyterhub/jupyterhub** ★8.4k · 站点提及 27 次 · 07-cloud — 无新版，25 次提交
  - 2026-12-15 `17308058` note patches in 6.3 changelog
  - 2026-12-15 `75859468` final changelog for 6.3
  - 2026-12-15 `8bb79e6d` Skip authenticator auto-login for background fetches

## 科学计算软件

- **lammps/lammps** ★3.2k · 站点提及 24 次 · 15-ai-science — 无新版，33 次提交，最新 `stable_30Sep2026_update2`（2026-12-13）
  - 2026-12-18 `b5f2c28c` update default Plumed version to 2.9.7
  - 2026-12-18 `310eb8f7` replace added lambda functions with more traditional helper functions
  - 2026-12-18 `b7c7d5ce` MACHDYN: do not read per-atom density when updating reference configuration
- **gromacs/gromacs** ★1.0k · 站点提及 18 次 · 15-ai-science — 窗口内无动静

## AI4S 模型

- **deepmodeling/deepmd-kit** ★2.1k · 站点提及 18 次 · 15-ai-science — 无新版，24 次提交，最新 `v3.2.1`（2026-12-09）
  - 2026-12-20 `03cadf66` fix(test): normalize energy and virial detail files by real atom counts ( 6233)
  - 2026-12-20 `84cb2fb8` fix(train): reject non-finite epoch targets and overflowing task totals ( 6238)
  - 2026-12-20 `1e8f9b26` perf(lammps): compact DPA4C host graphs before device transfer ( 6250)
- **google-deepmind/alphafold** ★15.0k · 站点提及 56 次 · 15-ai-science — 窗口内无动静，最新 `v2.3.2`（2023-04-05）
- **huggingface/transformers** ★170.1k · 站点提及 30 次 · 11-pretrain — 无新版，50+ 次提交，最新 `v5.27.1`（2026-12-11）
  - 2026-12-20 `810061e9` Migrate 67 VLMModelTest / ALMModelTest classes off unittest.TestCase (batch 5) ( 52286)
  - 2026-12-20 `791cf625` Migrate 167 ModelTesterMixin classes off unittest.TestCase (batch 4) ( 52284)
  - 2026-12-20 `47bceb7b` Fix logits processors being applied twice if provided manually ( 52253)

## 检索与智能体（openaichat.cn）

- **elastic/elasticsearch** ★79.6k · 站点提及 11 次 · 04-rag — 新增 1 个版本
  - `v9.5.8` 2026-12-15 — Downloads: https://elastic.co/downloads/elasticsearch Release notes: https://www.elastic.co/docs/release-notes/elasticsearch elasticsearch-9.5.8-release-notes
- **facebookresearch/faiss** ★42.2k · 站点提及 9 次 · 04-rag — 无新版，25 次提交，最新 `v1.16.1`（2026-12-04）
  - 2026-12-18 `e280b7c3` Add a vector kernel for transposed PQ distances at any d ( 6064)
  - 2026-12-18 `c906bbd0` OnDiskInvertedLists: add lock-free fast exit when prefetch is disabled ( 6110)
  - 2026-12-17 `c9e5114b` Add a Python helper for the Platform section of Faiss issues ( 6111)
- **explodinggradients/ragas** ★16.6k · 站点提及 6 次 · 10-eval-safety — 窗口内无动静，最新 `v0.4.4`（2026-11-14）
- **openai/openai-agents-python** ★31.4k · 站点提及 6 次 · 05-agent — 新增 2 个版本
  - `v0.28.0` 2026-12-18 — 0.28.0 (2026-12-18) Features * add an optional typed A2A client for Python agents ( 6725) (80deee4) * add optional speech synthesis limits to VoicePipeline ( 6730) (68164e6) * identify model and guard `no longer/removed`
  - `v1.0.0-alpha.7` (pre) 2026-12-14 — OpenAI Agents SDK for Python v1.0.0-alpha.7 Code Mode now works with stored Responses. You can keep selected functions out of code cells and show progress as tool arguments arrive. The experimental Te `deprecat`
- **huggingface/sentence-transformers** ★19.4k · 站点提及 3 次 · 04-rag — 无新版，40 次提交，最新 `v6.3.0`（2026-11-11）
  - 2026-12-18 `4144e499` Reject empty language pairs in multilingual MSE evaluation ( 4556)
  - 2026-12-18 `693592e7` Drop None token IDs in MultiVectorMask.resolve_with_tokenizer ( 4524)
  - 2026-12-18 `b8842302` [fix] Count repeated retrieval cutoffs only once in accuracy and MRR ( 4630)
- **pgvector/pgvector** ★24.1k · 站点提及 2 次 · 12-industry — 无新版，12 次提交
  - 2026-12-20 `b41c7f8f` Updated changelog [skip ci]
  - 2026-12-20 `553b6c41` Updated IndexAmRoutine for Postgres 20
  - 2026-12-20 `b81dd27a` Reduced memory usage for parallel IVFFlat index builds - resolves 1100
- **langchain-ai/langchain** ★151.0k · 站点未展开 · 04-rag — 新增 5 个版本
  - `langchain-fireworks==1.8.2` 2026-12-18 — Changes since langchain-fireworks==1.8.1 release(fireworks): 1.8.2 ( 42533) chore(model-profiles): refresh model profile data ( 42484) chore(model-profiles): refresh model profile data ( 42479) fix(mo `removed`
  - `langchain-openai==1.8.11` 2026-12-17 — Changes since langchain-openai==1.8.10 release(openai): 1.8.11 ( 42522) feat(openai): stream Responses API custom tool call input deltas ( 42388) feat(openai): support persistent reasoning output item `removed`
  - `langchain==1.7.0` 2026-12-15 — Changes since langchain==1.6.0 release(langchain): 1.7.0 ( 42480) perf(langchain): skip scrubbing omitted middleware inputs ( 42462) feat(langchain): deprecate the agent's v3 event streaming hooks ( 4 `deprecat`
  - `langchain-openai==1.8.10` 2026-12-14 — Changes since langchain-openai==1.8.9 release(openai): 1.8.10 ( 42470) feat(openai): add OpenAIPromptCachingMiddleware ( 42415) chore(model-profiles): refresh model profile data ( 42440)
- **run-llama/llama_index** ★53.3k · 站点未展开 · 04-rag — 无新版，13 次提交，最新 `v0.14.26`（2026-11-13）
  - 2026-12-16 `7735c135` chore(deps): lock file maintenance ( 24929)
  - 2026-12-16 `bd94abf0` chore(deps): lock file maintenance ( 24926)
  - 2026-12-16 `1b83ec83` chore(deps): lock file maintenance ( 24925)
- **langgenius/dify** ★163.4k · 站点未展开 · 05-agent — 无新版，50+ 次提交，最新 `1.21.0`（2026-12-11）
  - 2026-12-20 `cca31c33` refactor: pass session to MCP tool transformations ( 48888)
  - 2026-12-20 `517734e8` test(api): construct remote settings sources normally ( 47802)
  - 2026-12-20 `2f426670` test(api): bring the human input repository tests under strict pyrefly ( 48773)
- **infiniflow/ragflow** ★95.7k · 站点未展开 · 04-rag — 无新版，50+ 次提交，最新 `nightly`（2025-12-01）
  - 2026-12-19 `99b71423` refactor(memory): improve and clean memory retrieval ( 23876)
  - 2026-12-18 `9054bf2a` refactor admin create user ( 23873)
  - 2026-12-18 `d9f3af7d` transaction: create_user ( 23871)

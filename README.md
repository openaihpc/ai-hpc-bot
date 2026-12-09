# ai-hpc-bot

ai-hpc.org 的**上游情报采集器**。公开仓库，只放 workflow 和脚本，不放内容、不持有站点密钥。

## 它做什么

每天扫一遍 AI/HPC 关键上游仓库，把"谁发了哪个版本、改了什么、有没有破坏性变更"整理成两份文件：

- `out/radar.json`：结构化事实，给下游（Agent / 脚本）消费
- `out/radar.md`：人读摘要，同时写进 Actions 的 Job Summary

**它不做判断**：不判断哪条值得写，不判断数字可不可信，不生成文章。

## 清单怎么来的

不是凭印象列的。做法是先把站点 270 篇文章的正文全量跑一遍术语频次，再按「站点讲得多 × 上游动得勤 × 变更会推翻结论」三条筛：

| 术语 | 提及次数 | 涉及文章 | 主要集中章节 |
| :--- | ---: | ---: | :--- |
| Slurm | 1000 | 148 | 07-cloud (605) |
| RDMA / RoCE | 985 | 217 | 03-cluster (287) |
| InfiniBand | 829 | 164 | 03-cluster (511) |
| CUDA | 800 | 166 | 10-heterogeneous (197) |
| NCCL | 673 | 147 | 03-cluster (289) |
| OpenMPI | 650 | 105 | 03-cluster (337) |
| vLLM | 496 | 77 | 13-inference (281) |
| PyTorch | 443 | 87 | 09-framework (169) |
| Triton | 389 | 36 | 08-compiler (347) |
| Kubernetes | 350 | 68 | 07-cloud (241) |

共 41 个仓库：

- **core（17 个，每日扫）**：Slurm、Kubernetes、containerd、NCCL、rdma-core、perftest、OpenMPI、vLLM、TensorRT-LLM、PyTorch、Megatron-LM、FlashAttention、Triton、BeeGFS、xCAT、Apptainer、dcgm-exporter
- **watch（24 个，每周扫）**：SGLang、DeepSpeed、TransformerEngine、XLA、oneAPI(llvm)、UCX、Volcano、Kueue、NFD、Ceph、netboot.xyz、nvidia-container-toolkit、Prometheus、node_exporter、Grafana、openbmc、ipmitool、code-server、JupyterHub、LAMMPS、GROMACS、DeePMD-kit、AlphaFold、transformers

每个仓库在配置里都带 `chapters`（对应哪一章）、`mentions`（站点提及次数）、`note`（为什么盯它）。

## 文件

```
.github/workflows/upstream-radar.yml   # 每日 core + 每周 watch + 手动触发
config/upstreams.json                  # 41 个仓库，分组 / 档位 / 章节 / 关注理由
scripts/upstream_radar.py              # 采集脚本，纯标准库
scripts/feishu_push.py                 # 把结果推成飞书卡片，纯标准库
```

## 部署

1. GitHub 新建**公开**仓库 `openaihpc/ai-hpc-bot`（公开仓库 Actions 不占私有额度）
2. 把本目录推到 main
3. 只读采集不需要任何 secret：`GITHUB_TOKEN` 由 Actions 提供，5000 次/小时够用
4. Actions 页面手动触发一次 `upstream-radar`（档位选 `core`）验证

## 接到飞书

要每天在飞书里收到卡片，加两个仓库 secret（Settings → Secrets and variables → Actions）：

| Secret | 必填 | 说明 |
| :--- | :--- | :--- |
| `FEISHU_WEBHOOK` | 是 | 群自定义机器人的 webhook 地址 |
| `FEISHU_SECRET` | 否 | 机器人开了「签名校验」时填的密钥 |

拿 webhook 的路径：飞书群 → 设置 → 群机器人 → 添加机器人 → 自定义机器人 → 复制 webhook 地址。

推送规则（`scripts/feishu_push.py`）：

- 只推「窗口内有新版本」或「提交命中 breaking / deprecat / removed 关键词」的仓库，**没动静就不发**，不打扰
- 每个仓库先给**破坏性变更**：只从 release 说明的 `Breaking Changes & Deprecations` 小节抽条目（不是 Highlights，那里讲的是新特性、正好不用你改），每条前面贴中文类目（运行时 / 模型下线 / 参数·后端 / 废弃倒计时 / 安全）
- 再给一行**搜索词**：把条目里反引号包住的参数名、环境变量、后端名抽出来（`--xxx` 优先），直接拿去 grep 自己的文章
- 最后给**动作建议**：命中旧文要复核 / 无破坏性变更不用动
- 带破坏性变更的仓库排在最前；一次最多列 6 个，超出部分提示去看运行记录
- 底部固定一行声明：只做事实采集，改不改由人判断
- 手动想强发一条（哪怕没新增）：`python3 scripts/feishu_push.py --radar out/radar.json --force`

## 日常使用

| 触发 | 档位 | 时间 |
| :--- | :--- | :--- |
| 定时 | core | 每日 UTC 16:00（北京 00:00） |
| 定时 | watch | 每周日 UTC 17:00（北京周一 01:00） |
| 手动 | 任选 core / watch / all | 可填 `days` 回看天数、`only` 单仓库 |

取数：运行记录的 Artifacts 里下载 `radar-<tier>-<run>`，或直接看 Job Summary。

## 加仓库的判据

往 `config/upstreams.json` 加之前先问三句：

1. 站点有没有文章依赖它？（`mentions` 为 0 的要能说清为什么还要盯）
2. 它变一次，会不会推翻某章某个结论？
3. 它的版本噪声大不大？（纯 chore 仓库不值得进 core）

答不上来就别加。噪声比漏报更费人。

## 已知覆盖不到的地方

- **Lustre**：代码在 Gerrit（git.whamcloud.com），GitHub 上是 404，需要单独写 Gerrit 适配
- **GPFS / Spectrum Scale**：商业产品，无公开仓库
- **CUDA / cuBLAS / TensorRT / VASP**：闭源，只在官网发 release notes
- **模型厂商公告、论文、政策法规**：不在 GitHub 雷达范围内，靠人工或其他源

## 局限

- 每个仓库 2–4 次 API 调用（元信息 + releases，必要时补 commits），41 个最坏约 160 次，`GITHUB_TOKEN` 额度充足；本地裸跑会撞 60 次/小时限流（已实测撞过一次）
- release body 只做清洗与截断（900 字符），细节要回原文；`flags` 只是关键词命中，不代表真有破坏性变更
- 提交样本会滤掉 merge / chore / 依赖升级，但过滤是启发式，偶尔仍会混入次要提交

## 下游怎么接

`radar.json` 结构稳定，字段见脚本 docstring。惯例：

1. 读 `radar.json`，按 `chapters` 找到受影响章节，挑出当周 2–4 条主线
2. 回 `url` 读一手 release note，核对数字
3. 写中英双语稿，走站点仓库 PR

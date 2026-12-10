#!/usr/bin/env python3
"""把「本轮破坏性变更」压成一段中文摘要，贴在飞书卡片顶部。

为什么要这一句：卡片正文是官方英文原文截断，读起来得先在脑子里翻译一遍，才知道跟
自己有没有关系。这里写两三句中文，讲清「谁变了、变的是什么、要不要动文章」。

两条路：
1. 配了 OpenAI 兼容的模型（SUMMARY_API_BASE / SUMMARY_API_KEY / SUMMARY_MODEL），
   就让模型写自然语言摘要；
2. 没配（或调用失败）就用规则摘要：从条目里抠出被删的参数名、下线的模型、运行时
   版本跳变、计划移除的入口点，拼成中文句子。不联网、不花钱、结果稳定。

注：GitHub Models 已于 2026-07-30 退役，不能再用 GITHUB_TOKEN 白嫖，所以默认走规则摘要。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

LAST_ERROR = ""
MAX_REPOS = 6
MAX_ITEM = 400

SYSTEM = (
    "你在给一位 AI 基础设施技术博客的作者读上游发布说明。读者关心的是："
    "自己文章中写的启动参数、环境变量、API 入口点、模型支持范围，会不会因为这次升级失效。"
    "只根据给到的材料说话，不要补充材料里没有的版本号、日期或结论。"
)

USER_TMPL = """下面是本轮几个上游项目的破坏性变更（原文摘录，英文）。请写 2~3 句中文摘要，要求：
1. 第一句点明哪几个项目、什么性质的变更（参数删除 / 模型下线 / API 改动 / 运行时升级等）；
2. 后面按影响从大到小说清具体要改什么，点名参数名或模块名；
3. 不超过 150 个汉字，不用标题、不用列表、不加「总结如下」这类引导语；
4. 材料不足以判断就直说，不要猜。

材料：
{material}
"""

FLAG = re.compile(r"`(--[A-Za-z0-9][A-Za-z0-9._-]*)`")
ENVVAR = re.compile(r"`([A-Z][A-Z0-9_]{3,})`")
TICKED = re.compile(r"`([^`\n]{2,40})`")
BUMP = re.compile(
    r"([A-Za-z][A-Za-z0-9 .+#/_-]{0,20}?)\s*(\d+(?:\.\d+)+)\s*(?:→|->|=>|to|upgraded to)\s*(\d+(?:\.\d+)+)",
    re.I,
)
RUNTIME = re.compile(r"\b(Python|CUDA|ROCm|PyTorch|Torch|Driver|Ubuntu|GCC)\s*v?(\d+(?:\.\d+)+)", re.I)
PLANNED = re.compile(r"v?(\d+\.\d+\.\d+)", re.I)


# ---------- 数据整理 ----------

def load(path: str) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def risky_repos(data: dict) -> list[dict]:
    out = []
    for repo in data.get("repos", []):
        rels = [r for r in repo.get("new_releases", []) if r.get("breaking")]
        if rels:
            out.append({**repo, "new_releases": rels})
    out.sort(key=lambda r: -(r.get("mentions") or 0))
    return out[:MAX_REPOS]


def material_of(repos: list[dict]) -> str:
    blocks = []
    for repo in repos:
        lines = [f"## {repo['repo']}（站点提及 {repo.get('mentions') or 0} 次，章节 {repo.get('chapters') or '未知'}）"]
        for rel in repo["new_releases"]:
            lines.append(f"- 版本 {rel.get('tag')}（{rel.get('published_at', '')[:10]}）")
            for item in (rel.get("breaking") or [])[:6]:
                text = item if len(item) <= MAX_ITEM else item[:MAX_ITEM].rstrip() + "…"
                lines.append(f"  - {text}")
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


# ---------- 可选：自备模型 ----------

def ask_model(material: str) -> str | None:
    base = os.environ.get("SUMMARY_API_BASE", "").strip().rstrip("/")
    key = os.environ.get("SUMMARY_API_KEY", "").strip()
    model = os.environ.get("SUMMARY_MODEL", "").strip()
    if base and key and not model and "deepseek" in base.lower():
        model = "deepseek-chat"      # DeepSeek 只填 base + key 也能跑
    if not (base and key and model):
        return None
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": USER_TMPL.format(material=material)},
        ],
        "temperature": 0.2,
        "max_tokens": 500,
    }
    url = base + "/chat/completions"
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    global LAST_ERROR
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8", "replace"))
        text = (data["choices"][0]["message"]["content"] or "").strip()
        if text:
            return " ".join(text.split())
        LAST_ERROR = f"{url} 返回空内容"
    except urllib.error.HTTPError as exc:
        LAST_ERROR = f"{url} HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')[:200]}"
    except Exception as exc:  # noqa: BLE001
        LAST_ERROR = f"{url} {type(exc).__name__}: {exc}"
    print(f"! 模型摘要失败：{LAST_ERROR}", file=sys.stderr)
    return None


# ---------- 规则摘要 ----------

def uniq(seq):
    seen, out = set(), []
    for x in seq:
        k = x.lower()
        if k not in seen:
            seen.add(k)
            out.append(x)
    return out


def names_of(items: list[str], pattern: re.Pattern, limit: int = 4) -> list[str]:
    got = []
    for item in items:
        got.extend(pattern.findall(item))
    return uniq(got)[:limit]


def join_cn(names: list[str], limit: int = 3) -> str:
    names = uniq(names)
    if not names:
        return ""
    shown = "、".join(f"`{n}`" for n in names[:limit])
    if len(names) > limit:
        shown += f" 等 {len(names)} 个"
    return shown


def label(item: str) -> str:
    low = item.lower()
    if "security" in low or "cve-" in low:
        return "安全"
    if "deprecat" in low:
        return "废弃倒计时"
    if "removed models" in low or "models and kernels" in low:
        return "模型下线"
    if "backend" in low or "flag" in low or "mode" in low:
        return "参数后端"
    if re.search(r"\b(cuda|rocm|docker|python ?3\.\d+)\b", low):
        return "运行时"
    return "行为变更"


def repo_sentence(repo: dict) -> str:
    """一个仓库一句中文，尽量点名具体的东西。"""
    items: list[str] = []
    tags: list[str] = []
    for rel in repo["new_releases"]:
        tags.append(str(rel.get("tag") or ""))
        items.extend(rel.get("breaking") or [])
    tag = next((t for t in tags if t), "")

    groups: dict[str, list[str]] = {}
    for item in items:
        groups.setdefault(label(item), []).append(item)

    parts: list[str] = []
    if groups.get("安全"):
        parts.append(f"修了安全漏洞（{len(groups['安全'])} 条）")
    if groups.get("参数后端"):
        sub = groups["参数后端"]
        flags = names_of(sub, FLAG)
        parts.append(f"删除/改动了启动参数 {join_cn(flags)}" if flags
                     else f"{len(sub)} 条参数或后端行为变化")
    if groups.get("模型下线"):
        models = names_of(groups["模型下线"], TICKED, limit=4)
        models = [m for m in models if not m.startswith(("-", "http")) and " " not in m]
        parts.append(("不再支持模型 " + join_cn(models)) if models else "移除了一批模型/算子支持")
    if groups.get("运行时"):
        best: dict[str, tuple] = {}
        for item in groups["运行时"]:
            for name, ver in RUNTIME.findall(item):
                key = name.title() if name.islower() else name
                cur = best.get(key)
                if cur is None or tuple(int(x) for x in ver.split(".")) > cur:
                    best[key] = tuple(int(x) for x in ver.split("."))
        if best:
            pairs = [f"{k} " + ".".join(str(x) for x in v) for k, v in list(best.items())[:3]]
            parts.append("运行时升到 " + "、".join(pairs))
        else:
            bumps = []
            for item in groups["运行时"]:
                for name, old, new in BUMP.findall(item)[:2]:
                    key = name.strip().title() if name.strip().islower() else name.strip()
                    bumps.append(f"{key} {old}→{new}")
            parts.append("运行时升级 " + "、".join(uniq(bumps)[:3]) if bumps else "运行时镜像/依赖升级")
    if groups.get("废弃倒计时"):
        bits = []
        for item in groups["废弃倒计时"]:
            ver = PLANNED.search(item)
            what = names_of([item], FLAG) or names_of([item], TICKED, limit=2)
            what = [w for w in what if not re.fullmatch(r"v?\d+(\.\d+)*", w)]
            if what:
                bits.append(f"{join_cn(what, 2)} 将在 {ver.group(1) if ver else '下个版本'} 移除")
        parts.append("；".join(bits[:2]) or "有功能进入废弃倒计时")
    if groups.get("行为变更"):
        parts.append(f"{len(groups['行为变更'])} 条默认行为变更")

    head = f"**{repo['repo']}**" + (f" `{tag}`" if tag else "")
    if repo.get("mentions"):
        head += f"（站点提及 {repo['mentions']} 次）"
    if not parts:
        return head + " 有破坏性变更，详见下方原文摘录。"
    return f"{head}：" + "；".join(parts) + "。"


def rule_summary(repos: list[dict]) -> str:
    head_repos = repos[:2]
    text = "".join(repo_sentence(r) for r in head_repos)
    if len(repos) > len(head_repos):
        rest = "、".join(r["repo"] for r in repos[len(head_repos):])
        text += f"另有 {rest} 也有破坏性变更。"
    top = repos[0]
    chapters = top.get("chapters")
    if chapters:
        text += f"先看 {top['repo']} 对应的 {chapters} 章节。"
    return text


# ---------- 主流程 ----------

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--radar", default="out/radar.json")
    ap.add_argument("--out", default="out/summary.txt")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not os.path.exists(args.radar):
        print(f"! 没有 {args.radar}", file=sys.stderr)
        return 0

    repos = risky_repos(load(args.radar))
    if not repos:
        print("本轮没有破坏性变更，不写摘要")
        return 0

    text = ask_model(material_of(repos))
    if not text:
        text = rule_summary(repos)
        print("用规则摘要")

    if args.dry_run:
        print(text)
        return 0

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    if LAST_ERROR:
        try:
            with open(os.path.join(os.path.dirname(args.out) or ".", "summary.err"), "w", encoding="utf-8") as fh:
                fh.write(LAST_ERROR + "\n")
        except OSError:
            pass
    print(f"中文摘要已写入 {args.out}（{len(text)} 字）")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

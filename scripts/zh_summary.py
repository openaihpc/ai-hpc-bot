#!/usr/bin/env python3
"""把「本轮破坏性变更」压成一句中文摘要，贴在飞书卡片顶部。

为什么要这一句：卡片正文是官方英文原文截断，读起来要先在脑子里翻译一遍才知道
跟自己有没有关系。这里用 GitHub Models（跑在 Actions 里，用 GITHUB_TOKEN，不需要
额外密钥）写 2~3 句中文，讲清「谁变了、变的是什么、对写 AI 基础设施文章的人意味着什么」。

失败不影响主流程：拿不到模型就退化成规则摘要（按类目计数），卡片照发。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINTS = (
    "https://models.github.ai/inference/chat/completions",
    "https://models.inference.ai.azure.com/chat/completions",
)
MODEL = "openai/gpt-4o-mini"
LAST_ERROR = ""
MAX_REPOS = 6
MAX_ITEM = 220

SYSTEM = (
    "你在给一位 AI 基础设施技术博客的作者读上游发布说明。读者关心的是："
    "自己文章中写的启动参数、环境变量、API 入口点、模型支持范围，会不会因为这次升级失效。"
    "只根据给到的材料说话，不要补充材料里没有的版本号、日期或结论。"
)

USER_TMPL = """下面是本轮几个上游项目的破坏性变更（原文摘录，英文）。请写 2~3 句中文摘要，要求：
1. 第一句点明哪几个项目、什么性质的变更（参数删除 / 模型下线 / API 改动 / 运行时升级等）；
2. 后面按影响从大到小说清具体要改什么，点名参数名或模块名；
3. 不超过 120 个汉字，不用标题、不用列表、不加「总结如下」这类引导语；
4. 材料不足以判断就直说，不要猜。

材料：
{material}
"""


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
            toks = rel.get("tokens") or []
            if toks:
                lines.append(f"  - 文中出现的关键标识符：{'、'.join(toks[:8])}")
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def ask_model(material: str, token: str) -> str | None:
    global LAST_ERROR
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": USER_TMPL.format(material=material)},
        ],
        "temperature": 0.2,
        "max_tokens": 400,
    }
    errors = []
    for endpoint in ENDPOINTS:
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        raw = b""
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                raw = resp.read()
                status = resp.status
            data = json.loads(raw.decode("utf-8", "replace"))
            text = (data["choices"][0]["message"]["content"] or "").strip()
            if text:
                return text.replace("\n", " ").strip()
            errors.append(f"{endpoint} HTTP {status} 空内容: {raw[:200]!r}")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            errors.append(f"{endpoint} HTTP {exc.code}: {detail}")
            print(f"! {endpoint} 返回 {exc.code}: {detail}", file=sys.stderr)
        except Exception as exc:  # noqa: BLE001
            snippet = raw.decode("utf-8", "replace")[:200] if raw else ""
            errors.append(f"{endpoint} {type(exc).__name__}: {exc} | body={snippet}")
            print(f"! {endpoint} 失败: {exc} | body={snippet}", file=sys.stderr)
    LAST_ERROR = " ; ".join(errors)
    return None


def fallback(repos: list[dict]) -> str:
    """没有模型时的保底：按类目计数，仍然比纯英文原文好读。"""
    import re

    def label(item: str) -> str:
        low = item.lower()
        if "security" in low or "cve-" in low:
            return "安全修复"
        if "deprecat" in low:
            return "废弃倒计时"
        if "removed models" in low or "models and kernels" in low:
            return "模型下线"
        if "backend" in low or "flag" in low or "mode" in low:
            return "参数或后端"
        if re.search(r"\b(cuda|rocm|docker|python ?3\.\d+)\b", low):
            return "运行时版本"
        return "行为变更"

    parts = []
    for repo in repos:
        counts: dict[str, int] = {}
        for rel in repo["new_releases"]:
            for item in rel.get("breaking") or []:
                key = label(item)
                counts[key] = counts.get(key, 0) + 1
        detail = "、".join(f"{k} {v} 条" for k, v in counts.items())
        parts.append(f"{repo['repo']}（{detail}）")
    return "本轮有破坏性变更的是：" + "；".join(parts) + "。详情见下方原文摘录与搜索词。"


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

    text = None
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        text = ask_model(material_of(repos), token)
    else:
        print("! 没有 GITHUB_TOKEN，直接用规则摘要", file=sys.stderr)
    if not text:
        text = fallback(repos)
        print("用规则摘要兜底")
        if LAST_ERROR:
            err_path = os.path.join(os.path.dirname(args.out) or ".", "summary.err")
            try:
                with open(err_path, "w", encoding="utf-8") as fh:
                    fh.write(LAST_ERROR + "\n")
            except OSError:
                pass

    if args.dry_run:
        print(text)
        return 0

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"中文摘要已写入 {args.out}（{len(text)} 字）")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

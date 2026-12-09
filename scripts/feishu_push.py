#!/usr/bin/env python3
"""把 out/radar.json 推成一条飞书卡片消息。

设计取舍：
- 只推「有新增版本」或「带 breaking 标记的提交」的仓库；没有就不发，避免天天空消息。
- 消息里带上一手链接和本次 Actions 运行地址，方便回到原文核对。
- 只依赖标准库，不需要装 requests。

环境变量：
  FEISHU_WEBHOOK  群自定义机器人的 webhook（必填，未填则跳过推送）
  FEISHU_SECRET   群机器人开启「签名校验」时填的密钥（可选）
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

MAX_LINES = 6


def sign(secret: str, timestamp: int) -> str:
    key = f"{timestamp}\n{secret}".encode("utf-8")
    digest = hmac.new(key, b"", digestmod=hashlib.sha256).digest()
    return base64.b64encode(digest).decode("utf-8")


def interesting(repo: dict) -> bool:
    if repo.get("new_releases"):
        return True
    for commit in repo.get("commits", {}).get("samples", []):
        if commit.get("flags"):
            return True
    return False


def label_of(item: str) -> str:
    """给英文条目贴一个中文类目，扫卡片时不用读全句也能判断影响面。

    判定顺序按「影响面是否更紧急」排：废弃倒计时 > 模型下线 > 参数/后端 > 运行时。
    运行时用词边界匹配，避免条目里顺带提到 cuda 就被误标。
    """
    low = item.lower()
    if "security" in low or "cve-" in low:
        return "安全"
    if "deprecat" in low:
        return "废弃倒计时"
    if "removed models" in low or "models and kernels" in low:
        return "模型下线"
    if "backend" in low or "flag" in low or "mode" in low:
        return "参数/后端"
    if re.search(r"\b(cuda|rocm|docker|python ?3\.\d+)\b", low):
        return "运行时"
    return "变更"


def head_line(repo: dict) -> str:
    parts = [f"**{repo['repo']}**"]
    if repo.get("stars") is not None:
        parts.append(f"★{repo['stars'] / 1000:.1f}k" if repo["stars"] >= 1000 else f"★{repo['stars']}")
    if repo.get("mentions"):
        parts.append(f"站点提及 {repo['mentions']} 次")
    if repo.get("chapters"):
        parts.append(repo["chapters"])
    return " · ".join(parts)


def body_lines(repo: dict) -> list[str]:
    """一个仓库在卡片里的正文：先给「这一版有什么破坏性变更」，再给动作建议。

    排序原则：能让你动手的信息在前，背景介绍在后。
    """
    lines: list[str] = []
    releases = repo.get("new_releases", [])[:3]

    for rel in releases:
        tag = rel.get("tag") or "(无 tag)"
        when = rel.get("published_at", "")[:10]
        lines.append(f"　`{tag}` {when}")
        if rel.get("url"):
            lines.append(f"　[发布说明原文]({rel['url']})")

        breaking = rel.get("breaking") or []
        if breaking:
            lines.append("**⚠️ 破坏性变更**（原文 Breaking Changes 节选）")
            for item in breaking[:4]:
                text = item if len(item) <= 150 else item[:150].rstrip() + "…"
                lines.append(f"　· 【{label_of(item)}】{text}")
            toks = rel.get("tokens") or []
            if toks:
                lines.append("**→ 拿这些词搜自己的文章**：" + "、".join(f"`{t}`" for t in toks))
            lines.append("**→ 动作**：命中的旧文要复核；被删的参数名、入口点升级后直接报错")
        else:
            lines.append("**→ 动作**：无（这一版没写破坏性变更，旧文不用动，可以当选题参考）")
            summary = (rel.get("summary") or "").replace("\n", " ").strip()
            if summary:
                if len(summary) > 100:
                    summary = summary[:100].rstrip() + "…"
                lines.append(f"　摘要：{summary}")

    if not releases:
        commits = repo.get("commits", {})
        if commits.get("samples"):
            total = commits.get("count") or len(commits["samples"])
            more = "50+" if commits.get("truncated") else str(total)
            lines.append(f"　无新版，窗口内 {more} 次提交")
            for c in commits["samples"][:3]:
                flag = " ⚠️" if c.get("flags") else ""
                lines.append(
                    f"　{c.get('date', '')} `{c.get('sha', '')}`{flag} {c.get('message', '')[:90]}"
                )
            lines.append("**→ 动作**：无新版；若某条提交改了你写过的行为，再决定要不要动")
    return lines


def build_card(data: dict, run_url: str | None, zh_summary: str | None = None) -> dict:
    picked = [r for r in data.get("repos", []) if interesting(r)]
    tier = data.get("tier", "all")
    window = data.get("window_days", 7)
    total_rel = sum(len(r.get("new_releases", [])) for r in picked)
    risky = [
        r for r in picked
        if any(rel.get("breaking") for rel in r.get("new_releases", []))
    ]

    title = f"上游雷达 · {tier} · {data.get('generated_at', '')}"
    summary = (
        f"窗口 {window} 天 · 覆盖 {len(data.get('repos', []))} 个仓库 · "
        f"{len(picked)} 个有动静 · 共 {total_rel} 个新版本"
    )
    if risky:
        summary += f" · **{len(risky)} 个带破坏性变更**"

    elements: list[dict] = [
        {"tag": "div", "text": {"tag": "lark_md", "content": summary}}
    ]

    if zh_summary:
        elements.append(
            {
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": f"**一句话看懂**：{zh_summary}",
                },
            }
        )
        elements.append({"tag": "hr"})

    if not picked:
        elements.append(
            {"tag": "div", "text": {"tag": "lark_md", "content": "本期没有新增版本，也没有命中 breaking 关键词的提交。"}}
        )
    else:
        # 带破坏性变更的排前面，一天只有几分钟看卡片，先看要动手的
        picked.sort(key=lambda r: 0 if any(rel.get("breaking") for rel in r.get("new_releases", [])) else 1)
        for repo in picked[:MAX_LINES]:
            content = head_line(repo) + "\n" + "\n".join(body_lines(repo))
            elements.append({"tag": "div", "text": {"tag": "lark_md", "content": content}})
            elements.append({"tag": "hr"})
        if len(picked) > MAX_LINES:
            elements.append(
                {
                    "tag": "div",
                    "text": {
                        "tag": "lark_md",
                        "content": f"…另有 {len(picked) - MAX_LINES} 个仓库有更新，完整清单看运行记录。",
                    },
                }
            )

    elements.append(
        {
            "tag": "note",
            "elements": [
                {
                    "tag": "plain_text",
                    "content": "只做事实采集：⚠️ 来自发布说明的 Breaking Changes 小节与关键词命中，"
                               "是否要改文章由你判断。",
                }
            ],
        }
    )

    if run_url:
        elements.append(
            {"tag": "action", "actions": [
                {"tag": "button", "text": {"tag": "plain_text", "content": "打开本次运行"},
                 "url": run_url, "type": "primary"}
            ]}
        )

    return {
        "msg_type": "interactive",
        "card": {
            "config": {"wide_screen_mode": True},
            "header": {
                "title": {"tag": "plain_text", "content": title},
                "template": "red" if risky else "blue",
            },
            "elements": elements,
        },
    }


def post(webhook: str, payload: dict, secret: str | None) -> tuple[int, str]:
    if secret:
        ts = int(time.time())
        payload = dict(payload)
        payload["timestamp"] = str(ts)
        payload["sign"] = sign(secret, ts)
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        webhook, data=body, headers={"Content-Type": "application/json; charset=utf-8"}
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace")


def read_summary(path: str | None) -> str | None:
    if not path or not os.path.exists(path):
        return None
    try:
        text = open(path, encoding="utf-8").read().strip()
    except OSError:
        return None
    return text or None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--radar", default="out/radar.json")
    ap.add_argument("--run-url", default=None)
    ap.add_argument("--summary", default=None, help="中文摘要文件（zh_summary.py 生成）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="即使没有新增也发一条")
    args = ap.parse_args()

    if not os.path.exists(args.radar):
        print(f"! 没有 {args.radar}，本次不推送", file=sys.stderr)
        return 0

    with open(args.radar, encoding="utf-8") as fh:
        data = json.load(fh)

    picked = [r for r in data.get("repos", []) if interesting(r)]
    if not picked and not args.force:
        print("本期无新增版本，按规则不推送（要强制发加 --force）")
        return 0

    payload = build_card(data, args.run_url, zh_summary=read_summary(args.summary))

    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    webhook = os.environ.get("FEISHU_WEBHOOK", "").strip()
    secret = os.environ.get("FEISHU_SECRET", "").strip() or None
    if not webhook:
        print("! 未配置 FEISHU_WEBHOOK，跳过飞书推送", file=sys.stderr)
        return 0

    status, text = post(webhook, payload, secret)
    print(f"飞书返回 {status}: {text[:300]}")
    if status != 200:
        return 1
    try:
        resp = json.loads(text)
    except json.JSONDecodeError:
        return 1
    code = resp.get("code", resp.get("StatusCode", 0))
    if code not in (0, None):
        print(f"! 飞书侧返回错误码 {code}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

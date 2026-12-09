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
import sys
import time
import urllib.error
import urllib.request

MAX_LINES = 12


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
    lines: list[str] = []
    for rel in repo.get("new_releases", [])[:3]:
        flag = ""
        if rel.get("flags"):
            flag = " ⚠️ " + "/".join(rel["flags"])
        tag = rel.get("tag") or "(无 tag)"
        when = rel.get("published_at", "")[:10]
        summary = (rel.get("summary") or "").replace("\n", " ").strip()
        if len(summary) > 110:
            summary = summary[:110].rstrip() + "…"
        line = f"　`{tag}` {when}{flag}"
        if summary:
            line += f" — {summary}"
        if rel.get("url"):
            line += f" [发布说明]({rel['url']})"
        lines.append(line)
    if not repo.get("new_releases"):
        commits = repo.get("commits", {})
        if commits.get("samples"):
            total = commits.get("count") or len(commits["samples"])
            more = "50+" if commits.get("truncated") else str(total)
            lines.append(f"　无新版，窗口内 {more} 次提交")
            for c in commits["samples"][:2]:
                flag = " ⚠️" if c.get("flags") else ""
                lines.append(f"　{c.get('date', '')} `{c.get('sha', '')}`{flag} {c.get('message', '')[:90]}")
    return lines


def build_card(data: dict, run_url: str | None) -> dict:
    picked = [r for r in data.get("repos", []) if interesting(r)]
    tier = data.get("tier", "all")
    window = data.get("window_days", 7)
    total_rel = sum(len(r.get("new_releases", [])) for r in picked)

    title = f"上游雷达 · {tier} · {data.get('generated_at', '')}"
    summary = (
        f"窗口 {window} 天 · 覆盖 {len(data.get('repos', []))} 个仓库 · "
        f"{len(picked)} 个仓库有动静 · 共 {total_rel} 个新版本"
    )

    elements: list[dict] = [
        {"tag": "div", "text": {"tag": "lark_md", "content": summary}}
    ]

    if not picked:
        elements.append(
            {"tag": "div", "text": {"tag": "lark_md", "content": "本期没有新增版本，也没有命中 breaking 关键词的提交。"}}
        )
    else:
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
                "template": "red" if any(r.get("new_releases") and
                                         any(rel.get("flags") for rel in r["new_releases"])
                                         for r in data.get("repos", [])) else "blue",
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--radar", default="out/radar.json")
    ap.add_argument("--run-url", default=None)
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

    payload = build_card(data, args.run_url)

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

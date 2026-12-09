#!/usr/bin/env python3
"""upstream_radar.py — 采集上游仓库最近的发布与提交，输出结构化 JSON 与可读摘要。

设计原则：只做"事实采集"，不做判断、不调模型、不写文章。
输出 two files:
  radar.json  给下游（Agent / 脚本）消费的结构化事实
  radar.md    给人看的摘要，可直接贴进 GitHub Job Summary

用法:
  python3 upstream_radar.py --config config/upstreams.json --out out --days 7
  python3 upstream_radar.py --only vllm-project/vllm --days 14
需要: GITHUB_TOKEN 环境变量（公共只读 token 即可，避免 60 次/小时限流）
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://api.github.com"
UA = "ai-hpc-radar/1.0 (+https://ai-hpc.org)"
FLAG_WORDS = ("breaking change", "breaking:", "deprecat", "no longer", "removed", "revert")


def http_json(path: str, token: str | None, retries: int = 2):
    url = path if path.startswith("http") else API + path
    headers = {
        "User-Agent": UA,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < retries:
                wait = int(e.headers.get("Retry-After") or 30)
                print(f"  ! 限流 {e.code}，等待 {wait}s 后重试", file=sys.stderr)
                time.sleep(wait)
                continue
            raise
        except urllib.error.URLError as e:
            if attempt < retries:
                time.sleep(5)
                continue
            raise RuntimeError(f"网络错误: {e}") from e
    raise RuntimeError("unreachable")


def clean(text: str, limit: int = 1200) -> str:
    if not text:
        return ""
    t = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"<[^>]{1,40}>", " ", t)
    t = re.sub(r"[`#>|]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:limit]


def flags_of(body: str) -> list[str]:
    low = (body or "").lower()
    return [w for w in FLAG_WORDS if w in low]


BREAK_HEAD = re.compile(r"^#{2,4}\s*.*(breaking|deprecat)", re.I)
BULLET = re.compile(r"^\s*[-*]\s+(.+)$")
TICK = re.compile(r"`([^`\n]{2,60})`")
ISSUE_REF = re.compile(r"\((#[\d,\s#]+)\)\s*$")


def parse_breaking(body: str, limit: int = 6) -> list[str]:
    """只从 release 说明里「Breaking Changes / Deprecations」那一个小节抽条目。

    要点：不要拿 Highlights 开头当摘要——那里讲的是新特性，正好是「不用你改」的部分。
    """
    lines = (body or "").splitlines()
    picked: list[str] = []
    active = False
    for line in lines:
        if line.lstrip().startswith("#"):
            active = bool(BREAK_HEAD.match(line))
            continue
        if not active:
            continue
        m = BULLET.match(line)
        if not m:
            continue
        text = re.sub(r"\*\*", "", m.group(1)).strip()
        text = ISSUE_REF.sub("", text).strip()
        if text and text not in picked:
            picked.append(text)
    return picked[:limit]


GENERIC_TOKENS = {
    # 通用动词 / 名词：几乎每篇文章的代码块里都有，做搜索词只会制造噪声
    "close", "open", "read", "write", "init", "run", "get", "set", "call", "wait",
    "send", "recv", "alloc", "free", "sync", "copy", "load", "save", "start", "stop",
    "reset", "update", "delete", "remove", "create", "destroy", "error", "warning",
    "value", "data", "file", "path", "name", "type", "size", "count", "index",
    "buffer", "stream", "event", "flag", "mode", "config", "param", "args", "default",
}


def _token_ok(tok: str) -> bool:
    """挡掉两类别扭的搜索词：泛用词，以及 close() 这种裸函数名。"""
    base = tok.rstrip("()").strip()
    if not base:
        return False
    if base.lower() in GENERIC_TOKENS:
        return False
    # 裸函数名：小写 + 括号，没有命名空间前缀，grep 出来全是代码块噪声
    if tok.endswith("()") and re.fullmatch(r"[a-z_]+", base):
        return False
    return True


def _token_score(tok: str) -> int:
    """越靠前越可能是文章里真的写着的、会被这次变更打断的东西。"""
    if tok.startswith("--"):
        return 0                     # 命令行参数，最值得搜
    if tok.startswith("VLLM_") or re.search(r"[A-Z]{3,}_[A-Z_]+", tok):
        return 1                     # 环境变量
    if "-" in tok and tok.islower():
        return 2                     # 后端 / 模块名，如 lm-format-enforcer
    return 3                         # 类名、模型名，参考价值其次


def search_tokens(items: list[str], limit: int = 8) -> list[str]:
    """从破坏性条目里挖出反引号包住的标识符，用户拿去 grep 自己的文章最直接。"""
    seen: list[str] = []
    for item in items:
        for tok in TICK.findall(item):
            tok = tok.strip()
            if not tok or tok.isdigit() or tok.startswith("#"):
                continue
            if len(tok) < 2 or " " in tok and len(tok) > 30:
                continue
            if not _token_ok(tok):
                continue
            if tok not in seen:
                seen.append(tok)
    # 稳定排序：同一档内保持原文出现顺序
    return sorted(seen, key=_token_score)[:limit]


NOISE_PREFIX = (
    "merge ", "merge pull request", "chore", "build(deps)", "bump ", "ci:",
    "docs:", "test:", "style:", "revert \"merge", "update submodule",
)


def pick_commits(commits: list[dict], limit: int = 5) -> list[dict]:
    """从提交列表里挑有信息量的几条，滤掉 merge / chore / 依赖升级一类的噪声。"""
    picked, seen = [], set()
    for want_noise in (False, True):          # 先挑实质提交，不够再退回全部
        for c in commits:
            msg = clean(((c.get("commit") or {}).get("message") or "").split("\n")[0], 160)
            low = msg.lower()
            is_noise = low.startswith(NOISE_PREFIX)
            if is_noise != want_noise:
                continue
            key = re.sub(r"\W+", "", low)[:60]
            if not msg or key in seen:
                continue
            seen.add(key)
            picked.append({
                "sha": (c.get("sha") or "")[:8],
                "date": ((c.get("commit") or {}).get("author") or {}).get("date", "")[:10],
                "message": msg,
                "url": c.get("html_url"),
            })
            if len(picked) >= limit:
                return picked
    return picked


def parse_ts(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.strptime(value.replace("Z", "+0000"), "%Y-%m-%dT%H:%M:%S%z")


def collect(repo: str, group: str, since: datetime, token: str | None,
            tier: str = "core", meta_extra: dict | None = None) -> dict:
    print(f"-> {repo}")
    entry = {"repo": repo, "group": group, "tier": tier, "status": "error", "error": None,
             "stars": None, "new_releases": [], "commits": {"count": 0, "samples": []}}
    if meta_extra:
        entry.update(meta_extra)
    try:
        meta = http_json(f"/repos/{repo}", token)
        entry["stars"] = meta.get("stargazers_count")
        entry["description"] = (meta.get("description") or "").strip()

        releases = http_json(f"/repos/{repo}/releases?per_page=20", token)
        recent = []
        for rel in releases:
            if rel.get("draft"):
                continue
            ts = parse_ts(rel.get("published_at") or rel.get("created_at"))
            if ts and ts >= since:
                body = rel.get("body") or ""
                breaking = parse_breaking(body)
                recent.append({
                    "tag": rel.get("tag_name"),
                    "name": (rel.get("name") or "").strip(),
                    "published_at": ts.strftime("%Y-%m-%d"),
                    "url": rel.get("html_url"),
                    "prerelease": bool(rel.get("prerelease")),
                    "flags": flags_of(body),
                    "summary": clean(body, 900),
                    "breaking": breaking,
                    "tokens": search_tokens(breaking),
                })
        entry["new_releases"] = recent
        entry["status"] = "releases" if recent else "no-release"

        # 窗口内没发版，也把"最后一次发版是哪版"带上，避免把"安静"误读成"死项目"
        if not recent and releases:
            latest = next((r for r in releases if not r.get("draft")), None)
            if latest:
                ts = parse_ts(latest.get("published_at") or latest.get("created_at"))
                entry["latest_release"] = {
                    "tag": latest.get("tag_name"),
                    "published_at": ts.strftime("%Y-%m-%d") if ts else None,
                    "url": latest.get("html_url"),
                }

        if not recent:
            commits = http_json(
                f"/repos/{repo}/commits?since={since.strftime('%Y-%m-%dT%H:%M:%SZ')}&per_page=50",
                token,
            )
            entry["commits"]["count"] = len(commits)
            entry["commits"]["truncated"] = len(commits) >= 50
            entry["commits"]["samples"] = pick_commits(commits, 4)
            if commits:
                entry["status"] = "commits"
    except urllib.error.HTTPError as e:
        entry["error"] = f"HTTP {e.code}"
        print(f"  ! {e.code}", file=sys.stderr)
    except Exception as e:  # noqa: BLE001
        entry["error"] = str(e)
        print(f"  ! {e}", file=sys.stderr)
    return entry


def render_md(data: dict) -> str:
    lines = [
        f"# 上游发布雷达 · {data['window_days']} 天窗口",
        "",
        f"{data['generated_at']} 生成 · tier={data.get('tier', 'all')} · "
        f"覆盖 {len(data['repos'])} 个仓库 · "
        f"新增发布 {data['stats']['release_repos']} 个仓库 / 共 {data['stats']['releases']} 个版本",
        "",
        "> 本文件只做事实采集：版本号、发布时间、官方说明摘录。是否值得写、怎么写，由人判断。",
        "",
    ]
    order, buckets = [], {}
    for item in data["repos"]:
        g = item["group"]
        if g not in buckets:
            buckets[g] = []
            order.append(g)
        buckets[g].append(item)

    for g in order:
        lines.append(f"## {g}")
        lines.append("")
        for item in buckets[g]:
            star = f"★{item['stars'] / 1000:.1f}k" if item.get("stars") else "★?"
            m = item.get("mentions")
            if m:
                star += f" · 站点提及 {m} 次"
            elif m == 0:
                star += " · 站点未展开"
            ch = item.get("chapters")
            if ch:
                star += f" · {ch}"
            last = item.get("latest_release")
            last_txt = f"，最新 `{last['tag']}`（{last['published_at']}）" if last else ""
            if item["status"] == "releases":
                head = f"- **{item['repo']}** {star} — 新增 {len(item['new_releases'])} 个版本"
            elif item["status"] == "commits":
                n = item["commits"]["count"]
                n_txt = f"{n}+" if item["commits"].get("truncated") else str(n)
                head = f"- **{item['repo']}** {star} — 无新版，{n_txt} 次提交{last_txt}"
            elif item["status"] == "no-release":
                head = f"- **{item['repo']}** {star} — 窗口内无动静{last_txt}"
            else:
                head = f"- **{item['repo']}** {star} — ⚠️ 采集失败（{item['error']}）"
            lines.append(head)
            for rel in item["new_releases"][:4]:
                tag = rel["tag"] or ""
                flag = f" `{'/'.join(rel['flags'])}`" if rel["flags"] else ""
                pre = " (pre)" if rel["prerelease"] else ""
                lines.append(f"  - `{tag}`{pre} {rel['published_at']} — {rel['summary'][:200]}{flag}")
            for c in item["commits"]["samples"][:3]:
                lines.append(f"  - {c['date']} `{c['sha']}` {c['message']}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/upstreams.json")
    ap.add_argument("--out", default="out")
    ap.add_argument("--days", type=int, default=None)
    ap.add_argument("--only", default=None)
    ap.add_argument("--tier", default="all", choices=["all", "core", "watch"],
                    help="core=每日主线，watch=每周观察，all=全部")
    args = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("! 未设置 GITHUB_TOKEN，将受 60 次/小时限流", file=sys.stderr)

    cfg = {}
    if os.path.exists(args.config):
        with open(args.config, encoding="utf-8") as fh:
            cfg = json.load(fh)
    else:
        print(f"! 配置不存在: {args.config}", file=sys.stderr)

    days = args.days or cfg.get("days", 7)
    since = datetime.now(timezone.utc) - timedelta(days=days)
    all_repos = cfg.get("repos", [])
    repos = all_repos
    if args.tier != "all":
        repos = [r for r in repos if r.get("tier", "core") == args.tier]
        if not repos:
            print(f"! 配置里没有 tier={args.tier} 的仓库", file=sys.stderr)
            return 2
    if args.only:
        # --only 走全量配置查，避免手动冒烟测试时被档位误伤
        picked = [r for r in all_repos if r["repo"] == args.only]
        if not picked:
            # 手填仓库名容易打错（少个斜杠、字母漏字），给个最像的候选
            guess = difflib.get_close_matches(
                args.only, [r["repo"] for r in all_repos], n=3, cutoff=0.5
            )
            hint = f"，是不是想填 {' / '.join(guess)}？" if guess else ""
            print(f"! 配置里没有 {args.only!r}{hint}（完整清单见 config/upstreams.json）",
                  file=sys.stderr)
            return 2
        tier_of = picked[0].get("tier", "core")
        if args.tier != "all" and tier_of != args.tier:
            print(f"! {args.only} 属于 tier={tier_of}，本次按单仓库跑，忽略 --tier {args.tier}",
                  file=sys.stderr)
        repos = picked

    results = [
        collect(
            r["repo"], r.get("group", "其他"), since, token,
            tier=r.get("tier", "core"),
            meta_extra={k: r[k] for k in ("chapters", "mentions", "note") if k in r},
        )
        for r in repos
    ]

    stats = {
        "releases": sum(len(r["new_releases"]) for r in results),
        "release_repos": sum(1 for r in results if r["new_releases"]),
        "errors": sum(1 for r in results if r["status"] == "error"),
    }
    data = {
        "generated_at": datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %z"),
        "since": since.strftime("%Y-%m-%d"),
        "window_days": days,
        "tier": args.tier,
        "stats": stats,
        "repos": results,
    }

    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "radar.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    md = render_md(data)
    with open(os.path.join(args.out, "radar.md"), "w", encoding="utf-8") as fh:
        fh.write(md)
    print(md)
    print(f"\n写入 {args.out}/radar.json 与 radar.md")
    # 全部失败才报错，个别仓库不可达不算失败
    return 1 if stats["errors"] == len(results) else 0


if __name__ == "__main__":
    sys.exit(main())

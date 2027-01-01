#!/usr/bin/env python3
"""检查文档的内容时效。

扫描仓库内所有 Markdown 文件里出现的「核实日期 / 最后更新 / date verified」，
取该文件中最新的日期作为「本页最近一次核实日期」，超过阈值（默认 365 天）即判为超期。

用法：
    python3 scripts/check_freshness.py                # 打印清单，始终退出 0
    python3 scripts/check_freshness.py --strict       # 有超期或缺失日期时退出 1（供 CI 使用）
    python3 scripts/check_freshness.py --days 180     # 自定义阈值
    python3 scripts/check_freshness.py --today 2027-01-01   # 固定参考日期（便于测试）

约定（见 CONTRIBUTING.md）：
    核实日期：2027-01-01
    核实日期：**2027-01-01**
    最后更新：2027-01-01
    Date verified: 2027-01-01
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys

# 触发「这是一条核实日期」的关键词（中英）
DATE_KEYWORDS = (
    "核实日期",
    "核实时间",
    "最后更新",
    "date verified",
    "last updated",
    "verified",
)

ISO_DATE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")

# 不参与检查的目录
SKIP_DIRS = {".git", "node_modules", ".github/workflows", "scripts"}


def iter_markdown_files(root: str):
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        if rel_dir != "." and any(rel_dir.startswith(d) for d in SKIP_DIRS):
            dirnames[:] = []
            continue
        dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules"}]
        for name in sorted(filenames):
            if name.lower().endswith((".md", ".markdown")):
                yield os.path.join(dirpath, name)


def latest_verified_date(path: str) -> tuple[dt.date | None, int]:
    """返回 (最新核实日期, 出现的日期条目数)。"""
    latest: dt.date | None = None
    hits = 0
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                lowered = line.lower()
                if not any(k in line or k in lowered for k in DATE_KEYWORDS):
                    continue
                for y, m, d in ISO_DATE.findall(line):
                    try:
                        found = dt.date(int(y), int(m), int(d))
                    except ValueError:
                        continue
                    hits += 1
                    if latest is None or found > latest:
                        latest = found
    except (OSError, UnicodeDecodeError) as exc:  # pragma: no cover
        print(f"⚠️  无法读取 {path}: {exc}", file=sys.stderr)
    return latest, hits


def main() -> int:
    parser = argparse.ArgumentParser(description="检查 Markdown 文档的内容时效")
    parser.add_argument("--root", default=".", help="仓库根目录（默认当前目录）")
    parser.add_argument("--days", type=int, default=365, help="超期阈值天数（默认 365）")
    parser.add_argument("--strict", action="store_true", help="有超期/缺失日期时退出码为 1")
    parser.add_argument("--today", default=None, help="指定参考日期 YYYY-MM-DD（默认今天）")
    args = parser.parse_args()

    today = (
        dt.date.fromisoformat(args.today)
        if args.today
        else dt.date.today()
    )

    stale: list[tuple[str, dt.date, int]] = []
    missing: list[str] = []
    fresh: list[tuple[str, dt.date, int]] = []

    for path in iter_markdown_files(args.root):
        rel = os.path.relpath(path, args.root)
        latest, hits = latest_verified_date(path)
        if latest is None:
            missing.append(rel)
            continue
        age = (today - latest).days
        (stale if age > args.days else fresh).append((rel, latest, age))

    total = len(stale) + len(missing) + len(fresh)
    print(f"📄 扫描 {total} 个 Markdown 文件 · 参考日期 {today} · 阈值 {args.days} 天\n")

    if stale:
        print(f"⚠️  超期（{len(stale)}）：")
        for rel, latest, age in sorted(stale, key=lambda x: -x[2]):
            print(f"  - {rel:<48} 核实于 {latest} · 已 {age} 天")
        print()

    if missing:
        print(f"❓ 缺少「核实日期」（{len(missing)}）：")
        for rel in missing:
            print(f"  - {rel}")
        print("   → 在页面顶部补一行：核实日期：YYYY-MM-DD")
        print()

    if fresh:
        print(f"✅ 有效（{len(fresh)}）：")
        for rel, latest, age in sorted(fresh, key=lambda x: -x[2]):
            print(f"  - {rel:<48} 核实于 {latest} · {age} 天前")
        print()

    if stale or missing:
        print("结论：存在需要复核的内容（见上）。复核流程见 MAINTAINING.md")
        return 1 if args.strict else 0

    print("结论：全部页面均在有效期内 ✅")
    return 0


if __name__ == "__main__":
    sys.exit(main())

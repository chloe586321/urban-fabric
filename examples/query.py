#!/usr/bin/env python3
"""按城市 / 类型 / 高度查询建筑数据。无第三方依赖。"""

import argparse
import csv
import sys
import unicodedata
from pathlib import Path
from typing import Dict, List

DEFAULT_FILE = Path(__file__).resolve().parent.parent / "data" / "samples" / "buildings.csv"


def display_width(text: str) -> int:
    """按东亚字符宽度计算显示宽度，保证终端里表格对齐。"""
    width = 0
    for ch in text:
        width += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return width


def pad(text: str, width: int) -> str:
    return text + " " * (width - display_width(text))


def load_rows(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    parser = argparse.ArgumentParser(description="查询城市建筑数据")
    parser.add_argument("--file", default=str(DEFAULT_FILE), help="数据文件路径")
    parser.add_argument("--city", help="按城市过滤，如：广州")
    parser.add_argument("--type", help="按类型过滤：地标/历史/住宅/商业/公共/工业/交通")
    parser.add_argument("--min-height", type=float, default=0.0, help="最低高度（米）")
    parser.add_argument("--limit", type=int, default=0, help="最多输出条数，0 表示不限")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f"数据文件不存在：{path}", file=sys.stderr)
        return 2

    rows = load_rows(path)
    if args.city:
        rows = [r for r in rows if r["city"] == args.city]
    if args.type:
        rows = [r for r in rows if r["type"] == args.type]
    if args.min_height:
        rows = [r for r in rows if float(r["height_m"] or 0) >= args.min_height]
    if args.limit:
        rows = rows[: args.limit]

    if not rows:
        print("没有符合条件的记录。")
        return 0

    headers = ["id", "city", "name", "type", "year_built", "height_m", "坐标"]
    table = [
        [
            r["id"],
            r["city"],
            r["name"],
            r["type"],
            r["year_built"] or "-",
            f'{float(r["height_m"] or 0):.0f}',
            f'{float(r["lat"]):.3f},{float(r["lon"]):.3f}',
        ]
        for r in rows
    ]

    widths = [max(display_width(h), *(display_width(row[i]) for row in table)) for i, h in enumerate(headers)]
    line = "  ".join(pad(h, w) for h, w in zip(headers, widths))
    print(line)
    print("-" * display_width(line))
    for row in table:
        print("  ".join(pad(cell, w) for cell, w in zip(row, widths)))
    print(f"\n共 {len(rows)} 条")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    raise SystemExit(main())

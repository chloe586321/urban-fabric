#!/usr/bin/env python3
"""校验建筑数据是否符合 docs/data-schema.md。无第三方依赖。

用法：
    python scripts/validate.py data/samples/buildings.csv
退出码 0 表示通过，1 表示存在错误。
"""

import csv
import sys
from pathlib import Path
from typing import List, Tuple

REQUIRED = [
    "id", "city", "name", "name_en", "type", "year_built",
    "height_m", "lat", "lon", "tags", "status", "source",
]
TYPES = {"地标", "历史", "住宅", "商业", "公共", "工业", "交通"}
STATUSES = {"在用", "改建", "拆除", "规划"}


def validate(path: Path) -> Tuple[int, List[str]]:
    errors = []  # type: List[str]
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        missing = [c for c in REQUIRED if c not in header]
        if missing:
            errors.append(f"缺少字段：{', '.join(missing)}")
        extra = [c for c in header if c not in REQUIRED]
        if extra:
            errors.append(f"多余字段：{', '.join(extra)}")

        ids: dict[str, int] = {}
        rows = 0
        for rows, row in enumerate(reader, start=1):
            rid = (row.get("id") or "").strip()
            tag = f"第 {rows} 行"
            if not rid:
                errors.append(f"{tag}: id 为空")
            elif rid in ids:
                errors.append(f"{tag}: id 重复 {rid}（首次出现在第 {ids[rid]} 行）")
            else:
                ids[rid] = rows

            if not (row.get("city") or "").strip():
                errors.append(f"{tag}: city 为空")
            if not (row.get("name") or "").strip():
                errors.append(f"{tag}: name 为空")
            if row.get("type") not in TYPES:
                errors.append(f"{tag}: type 非法 {row.get('type')!r}")
            if row.get("status") not in STATUSES:
                errors.append(f"{tag}: status 非法 {row.get('status')!r}")

            year = row.get("year_built") or "0"
            try:
                y = int(year)
                if y != 0 and not (1000 <= y <= 2100):
                    errors.append(f"{tag}: year_built 超出范围 {y}")
            except ValueError:
                errors.append(f"{tag}: year_built 非整数 {year!r}")

            try:
                h = float(row.get("height_m") or 0)
                if h < 0:
                    errors.append(f"{tag}: height_m 为负 {h}")
            except ValueError:
                errors.append(f"{tag}: height_m 非数字 {row.get('height_m')!r}")

            try:
                lat = float(row.get("lat") or "")
                lon = float(row.get("lon") or "")
            except ValueError:
                errors.append(f"{tag}: lat/lon 非数字")
            else:
                if not -90 <= lat <= 90:
                    errors.append(f"{tag}: lat 超出范围 {lat}")
                if not -180 <= lon <= 180:
                    errors.append(f"{tag}: lon 超出范围 {lon}")
    return rows, errors


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/samples/buildings.csv")
    if not target.exists():
        print(f"文件不存在：{target}")
        return 1
    rows, errors = validate(target)
    if errors:
        print(f"校验失败：{target}（{rows} 行，{len(errors)} 处问题）")
        for e in errors[:50]:
            print(f"  - {e}")
        if len(errors) > 50:
            print(f"  … 其余 {len(errors) - 50} 处省略")
        return 1
    print(f"校验通过：{target}（{rows} 行）")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    raise SystemExit(main())

"""校验脚本的单元测试。仅使用标准库，可用 unittest 直接运行：

    python -m unittest discover -s tests -v
"""

from __future__ import annotations

import csv
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate  # noqa: E402

HEADER = list(validate.REQUIRED)
VALID_ROW = {
    "id": "T001",
    "city": "广州",
    "name": "测试建筑",
    "name_en": "Test Building",
    "type": "地标",
    "year_built": "2010",
    "height_m": "120",
    "lat": "23.100000",
    "lon": "113.300000",
    "tags": "钢结构;现代",
    "status": "在用",
    "source": "单元测试",
}


def write_csv(rows: list[dict], header: list[str] | None = None) -> Path:
    """把字典行写成临时 CSV，返回路径（调用方负责清理所在目录）。"""
    tmp = tempfile.mkdtemp()
    path = Path(tmp) / "case.csv"
    fields = header if header is not None else HEADER
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fields})
    return path


class ValidateTestCase(unittest.TestCase):
    def test_repo_sample_is_valid(self):
        """仓库自带的示例数据必须通过校验。"""
        rows, errors = validate.validate(ROOT / "data" / "samples" / "buildings.csv")
        self.assertGreater(rows, 0)
        self.assertEqual(errors, [], msg=f"示例数据校验失败：{errors}")

    def test_minimal_row_passes(self):
        rows, errors = validate.validate(write_csv([VALID_ROW]))
        self.assertEqual(rows, 1)
        self.assertEqual(errors, [])

    def test_duplicate_id(self):
        duplicate = dict(VALID_ROW, id="T001")
        _, errors = validate.validate(write_csv([VALID_ROW, duplicate]))
        self.assertTrue(any("id 重复" in e for e in errors), errors)

    def test_empty_id(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, id="")]))
        self.assertTrue(any("id 为空" in e for e in errors), errors)

    def test_invalid_type_enum(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, type="办公")]))
        self.assertTrue(any("type 非法" in e for e in errors), errors)

    def test_invalid_status_enum(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, status="装修中")]))
        self.assertTrue(any("status 非法" in e for e in errors), errors)

    def test_lat_out_of_range(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, lat="91.2")]))
        self.assertTrue(any("lat 超出范围" in e for e in errors), errors)

    def test_lon_out_of_range(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, lon="-181")]))
        self.assertTrue(any("lon 超出范围" in e for e in errors), errors)

    def test_year_out_of_range(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, year_built="2101")]))
        self.assertTrue(any("year_built 超出范围" in e for e in errors), errors)

    def test_year_historical_allowed(self):
        """历史建筑（如故宫 1420）不应被判为越界。"""
        _, errors = validate.validate(write_csv([dict(VALID_ROW, year_built="1420")]))
        self.assertEqual(errors, [])

    def test_negative_height(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, height_m="-5")]))
        self.assertTrue(any("height_m 为负" in e for e in errors), errors)

    def test_non_numeric_height(self):
        _, errors = validate.validate(write_csv([dict(VALID_ROW, height_m="很高")]))
        self.assertTrue(any("height_m 非数字" in e for e in errors), errors)

    def test_missing_column(self):
        header = [c for c in HEADER if c != "status"]
        _, errors = validate.validate(write_csv([], header=header))
        self.assertTrue(any("缺少字段" in e for e in errors), errors)

    def test_extra_column(self):
        header = HEADER + ["备注"]
        _, errors = validate.validate(write_csv([], header=header))
        self.assertTrue(any("多余字段" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main(verbosity=2)

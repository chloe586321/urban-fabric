# 城市结构 · Urban Fabric

> 把城市肌理、地标与街景信息整理成**可检索、可复用、可扩展**的结构化资产。

一套面向城市建筑的工具包与数据集：数据侧提供统一的字段结构与校验规则，工具侧提供开箱即用的查询与校验脚本。

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-lightgrey.svg)](examples/query.py)

## 这是什么

城市建筑的资料长期散落在图册、论文、地图 POI 与各城市年鉴里，字段口径不一、坐标基准不一，复用成本很高。本仓库提供两样东西：

1. **一套字段规范**：把「城市—建筑—年代—类型—高度—坐标—标签」收敛到同一张表，任何来源的数据都能落到这一层。
2. **一套轻量工具**：不依赖第三方库的查询脚本与数据校验脚本，可直接嵌入你自己的流程。

## 目录结构

```
.
├── data/
│   └── samples/
│       └── buildings.csv        # 示例数据（仅演示字段结构）
├── docs/
│   └── data-schema.md           # 字段定义与取值约定
├── examples/
│   └── query.py                 # 查询示例：按城市/类型/高度过滤
├── scripts/
│   └── validate.py              # 数据校验：字段、类型、坐标范围
├── .github/workflows/
│   └── validate-data.yml        # CI：每次提交自动校验数据
├── CONTRIBUTING.md
├── CHANGELOG.md
├── ROADMAP.md
├── LICENSE
└── README.md
```

## 快速开始

无需安装依赖，Python 3.8+ 即可。

```bash
# 列出全部示例数据
python examples/query.py

# 按城市过滤
python examples/query.py --city 广州

# 按类型 + 最低高度过滤
python examples/query.py --type 地标 --min-height 100

# 校验数据文件是否符合字段规范
python scripts/validate.py data/samples/buildings.csv
```

输出示例：

```
id    城市   名称        类型   年代   高度(m)  坐标
B001  广州   广州塔      地标   2010   600      23.106,113.324
B002  广州   中山纪念堂  历史   1931   49       23.129,113.264
```

## 数据结构

主表 `buildings.csv` 的字段约定（完整定义见 [docs/data-schema.md](docs/data-schema.md)）：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | string | 是 | 全局唯一，建议 `城市缩写-序号` |
| `city` | string | 是 | 城市名，不含「市」后缀 |
| `name` | string | 是 | 建筑中文名 |
| `name_en` | string | 否 | 英文名或拼音 |
| `type` | enum | 是 | `地标` / `历史` / `住宅` / `商业` / `公共` / `工业` / `交通` |
| `year_built` | int | 否 | 建成年份；未知填 `0` |
| `height_m` | float | 否 | 结构高度（米）；非高层填 `0` |
| `lat` / `lon` | float | 是 | WGS-84 十进制度 |
| `tags` | string | 否 | 分号分隔，如 `现代主义;钢结构` |
| `status` | enum | 是 | `在用` / `改建` / `拆除` / `规划` |

## 示例数据说明

`data/samples/buildings.csv` 仅用于演示字段结构，条目为公开可查的知名建筑，不含测绘级坐标，**不可直接用于工程或规划用途**。正式数据请按 `docs/data-schema.md` 的规则补充来源字段。

## 如何贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。一句话版本：改数据 → 跑 `python scripts/validate.py` → 提交 PR。CI 会自动校验，不通过不会合并。

## 路线图

见 [ROADMAP.md](ROADMAP.md)。近期重点是补齐街景视角字段与批量导入脚本。

## 许可

[Apache-2.0](LICENSE)。数据条目请自行确认来源许可，本仓库不代为实现授权。

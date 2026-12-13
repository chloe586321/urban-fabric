# 城市结构 · Urban Fabric

> 把城市肌理、地标与街景信息整理成**可检索、可复用、可扩展**的结构化资产。

一套面向城市建筑的工具包与数据集：数据侧给出统一的字段规范与机器可读的 schema，工具侧提供零依赖的查询、校验与测试，配套 CI 保证每次改动都可验证。

[![validate-data](https://github.com/chloe586321/urban-fabric/actions/workflows/validate-data.yml/badge.svg)](https://github.com/chloe586321/urban-fabric/actions/workflows/validate-data.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8%2B-lightblue.svg)](pyproject.toml)
[![Data](https://img.shields.io/badge/dataset-24%20records-informational.svg)](data/samples/buildings.csv)

## 目录

- [这是什么](#这是什么)
- [目录结构](#目录结构)
- [快速开始](#快速开始)
- [数据规范](#数据规范)
- [数据范围与局限](#数据范围与局限)
- [质量保障](#质量保障)
- [常见问题](#常见问题)
- [引用](#引用)
- [如何贡献](#如何贡献)
- [许可](#许可)

## 这是什么

城市建筑资料长期散落在图册、论文、地图 POI 与地方年鉴里，字段口径不一、坐标基准不一，跨来源复用成本很高。本仓库把这类信息收敛到一个可验证的最小结构上：

1. **字段规范** ——「城市—建筑—年代—类型—高度—坐标—标签—现状」八个维度，配合 `docs/data-schema.md` 的取值约定与硬性约束。
2. **机器可读 schema** —— `data/schema.json` 描述单条记录的类型与枚举，供校验脚本与外部工具直接消费。
3. **零依赖工具链** —— 查询脚本、校验脚本、单元测试，仅用 Python 标准库，不引入任何第三方包。
4. **CI 守门** —— 数据或脚本变动即触发校验与测试，失败不允许合并。

## 目录结构

```
.
├── data/
│   ├── samples/
│   │   └── buildings.csv        # 示例数据集（24 条）
│   └── schema.json              # 单条记录的 JSON Schema
├── docs/
│   └── data-schema.md           # 字段定义、取值约定、常见错误
├── examples/
│   └── query.py                 # 查询 CLI
├── scripts/
│   └── validate.py              # 校验 CLI
├── tests/
│   └── test_validate.py         # 校验逻辑的单元测试
├── .github/
│   ├── workflows/
│   │   ├── validate-data.yml    # CI：校验 + 测试
│   │   └── publish-image.yml    # 发布 Release 时构建并推送镜像
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── CHANGELOG.md
├── CITATION.cff
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── Dockerfile
├── ROADMAP.md
├── SECURITY.md
├── LICENSE
└── README.md
```

## 快速开始

仅需 Python 3.8+，无第三方依赖。

```bash
# 列出全部数据
python examples/query.py

# 按城市过滤
python examples/query.py --city 广州

# 按类型 + 最低高度过滤
python examples/query.py --type 地标 --min-height 100

# 校验数据文件
python scripts/validate.py data/samples/buildings.csv

# 运行单元测试
python -m unittest discover -s tests -v
```

输出示例：

```
id    城市  名称        类型  年代  高度(m)  坐标
B001  广州  广州塔      地标  2010  600      23.106,113.324
B002  广州  中山纪念堂  历史  1931  49       23.129,113.264

共 24 条
```

### 容器运行

不想装 Python 时，直接用镜像跑查询（每次发布 Release 自动构建，平台 `linux/amd64`）：

```bash
# 拉取并查询
docker run --rm ghcr.io/chloe586321/urban-fabric:latest --city 广州

# 过滤类型与高度
docker run --rm ghcr.io/chloe586321/urban-fabric:latest --type 地标 --min-height 100

# 挂载自己的数据文件
docker run --rm -v "$PWD/samples:/data" ghcr.io/chloe586321/urban-fabric:latest --file /data/buildings.csv --city 上海
```

镜像入口即 `examples/query.py`，容器内以非 root 用户运行、不写任何状态；校验与测试请用源码方式执行。

## 数据规范

主表 `buildings.csv` 共 12 个字段，完整口径见 [docs/data-schema.md](docs/data-schema.md)，机器可读定义见 [data/schema.json](data/schema.json)。

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | string | 是 | 全局唯一，建议 `城市缩写-序号` |
| `city` | string | 是 | 城市名，不含「市」后缀 |
| `name` | string | 是 | 建筑中文名 |
| `name_en` | string | 否 | 英文名或拼音 |
| `type` | enum | 是 | `地标` / `历史` / `住宅` / `商业` / `公共` / `工业` / `交通` |
| `year_built` | int | 否 | 建成年份，未知填 `0` |
| `height_m` | float | 否 | 结构高度（米），非高层填 `0` |
| `lat` / `lon` | float | 是 | WGS-84 十进制度 |
| `tags` | string | 否 | 分号分隔，如 `现代主义;钢结构` |
| `status` | enum | 是 | `在用` / `改建` / `拆除` / `规划` |
| `source` | string | 否 | 来源简称或 URL，正式数据建议必填 |

三条硬性约束：坐标系固定 **WGS-84**（GCJ-02 / BD-09 须先纠正）、城市名**去后缀**、年份用**建成年**（翻修年份放 `tags`）。

## 数据范围与局限

- 当前 24 条记录，覆盖 8 座城市（广州、上海、北京、深圳、杭州、重庆、中山、南京），为**字段结构演示样本**，不是完整城市建筑数据库。
- 坐标为公开近似值，保留 3–6 位小数，**不可用于工程测绘、规划报建或导航定位**。
- 高度取结构高度，不含天线；未知一律填 `0` 而非猜测。
- 完整性与时效性不做承诺；补录请附带来源，见贡献指南。

## 质量保障

| 环节 | 手段 | 位置 |
|---|---|---|
| 字段与取值 | `validate.py` 逐行校验，输出行号与原因 | `scripts/validate.py` |
| 逻辑正确性 | 14 个单元测试覆盖重复 id、非法枚举、坐标越界、年代与高度边界、缺列与多余列 | `tests/test_validate.py` |
| 持续集成 | push / PR 触发，快照拉取后先校验再跑测试 | `.github/workflows/validate-data.yml` |

校验失败输出示例：

```
校验失败：data/samples/buildings.csv（24 行，3 处问题）
  - 第 7 行: type 非法 '办公'
  - 第 12 行: lat 超出范围 91.2
  - 第 18 行: id 重复 B004（首次出现在第 4 行）
```

## 常见问题

**Q：为什么用 CSV 而不是 JSON / GeoJSON？**
CSV 便于人工编辑与表格工具直接打开；需要地理可视化时，可由 `id`、`lat`、`lon` 三列无损转换，转换脚本在路线图中。

**Q：`year_built` 为什么允许 1000 年以前？**
校验下限设为 1000 年是为了容纳故宫（1420）、天坛（1420）这类历史建筑，避免误判；现代建筑集中在 1800 年之后。

**Q：能直接拿这份数据做分析吗？**
可以做结构演示与流程试验，不能作为测绘或报建依据。正式分析请按 schema 补齐 `source` 并核对坐标基准。

**Q：CI 为什么不用 `actions/checkout`？**
为规避对提交引用的强依赖导致拉取失败，工作流改为直接拉取分支快照，见 `CHANGELOG.md` 的修复记录。

## 引用

如需在论文、报告或项目中引用本仓库，可使用 `CITATION.cff` 中的条目：

```
chloe586321. (2026). 城市结构 · Urban Fabric (v0.1.1). GitHub.
https://github.com/chloe586321/urban-fabric
```

## 如何贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。一句话版本：改数据 → 跑校验与测试 → 提 PR。行为准则见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)，安全相关问题见 [SECURITY.md](SECURITY.md)。

## 许可

代码与文档采用 [Apache-2.0](LICENSE)。数据条目请自行确认来源许可，本仓库不代为实现授权。

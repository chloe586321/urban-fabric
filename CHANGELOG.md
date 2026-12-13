# 变更日志

格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.1.0] - 2026-12-14

### 新增

- 项目说明 `README.md`：定位、目录结构、快速开始、字段表、示例数据免责说明
- 字段规范 `docs/data-schema.md`：12 个字段的类型与必填性、7 类建筑类型与 4 种现状枚举、坐标系与命名硬约束、外部数据导入流程
- 示例数据集 `data/samples/buildings.csv`：12 条记录，覆盖广州、上海、北京、深圳、杭州、重庆、中山 6 座城市
- 查询脚本 `examples/query.py`：零依赖，支持按城市、类型、最低高度过滤，中文表格按东亚字符宽度对齐
- 校验脚本 `scripts/validate.py`：检查字段齐全性、多余列、id 唯一性、枚举取值、坐标范围、年代区间、高度非负
- 持续集成 `.github/workflows/validate-data.yml`：数据或脚本变动时自动校验，不通过阻断合并
- 贡献指南 `CONTRIBUTING.md`：数据提交规则、坐标系要求、PR 描述要素、提交信息约定
- 路线图 `ROADMAP.md`：近期、中期、长期计划与明确的非目标

### 变更

- `README.md` 由建仓时的 4 行占位改写为完整项目说明
- `year_built` 校验区间由 1800–2100 调整为 1000–2100，容纳故宫（1420）等历史建筑

### 修复

- 工作流改为从 `codeload` 拉取分支快照，规避 `actions/checkout` 拉取提交引用失败的问题

### 说明

- 示例数据仅用于演示字段结构，坐标为公开近似值，不可用于工程测绘或规划用途

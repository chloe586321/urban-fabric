# 变更日志

格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.2.0] - 2026-12-14

### 新增

- 容器镜像：`Dockerfile` 把查询 CLI 打包为可直接运行的镜像，入口即 `examples/query.py`，非 root 用户运行
- 发布工作流 `.github/workflows/publish-image.yml`：发布 Release 时自动构建、冒烟测试并推送 `ghcr.io/chloe586321/urban-fabric`
- `.dockerignore`：控制构建上下文，排除版本库与协作文件
- README 增加「容器运行」用法，目录树补充构建文件

### 变更

- 版本号统一升至 `0.2.0`（`pyproject.toml`、`CITATION.cff`）

## [0.1.1] - 2026-12-14

### 新增

- 机器可读 schema `data/schema.json`（JSON Schema draft-07），描述单条记录的类型、枚举与取值范围
- 单元测试 `tests/test_validate.py`：14 个用例，覆盖重复 id、空 id、非法枚举、坐标越界、年代越界、高度异常、缺列与多余列
- CI 增加测试步骤，校验与测试串行执行，任一失败即阻断
- 工程配套：`pyproject.toml`（元数据与 Python 版本约束）、`CITATION.cff`（引用格式）、`SECURITY.md`（安全与敏感数据处理）、`CODE_OF_CONDUCT.md`（行为准则）
- 协作配套：`.github/PULL_REQUEST_TEMPLATE.md`、Issue 表单（问题反馈 / 功能建议）
- README 增补目录、CI 徽章、数据范围与局限、质量保障表、常见问题、引用方式

### 变更

- 示例数据集由 12 条扩充至 24 条，覆盖城市由 6 座增至 8 座（新增南京）
- `docs/data-schema.md` 增加常见错误对照表与 JSON Schema 说明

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

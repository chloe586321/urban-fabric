## 变更内容

<!-- 一句话说明改了什么，涉及哪些文件 -->

## 变更类型

- [ ] 数据新增或修正（`data/`）
- [ ] 工具或脚本（`scripts/`、`examples/`、`tests/`）
- [ ] 文档（`README.md`、`docs/`）
- [ ] 持续集成或工程配置

## 检查清单

- [ ] 已本地运行 `python scripts/validate.py data/samples/buildings.csv`，无报错
- [ ] 已本地运行 `python -m unittest discover -s tests -v`，全部通过
- [ ] 新增或修改的坐标已确认为 **WGS-84**（若原始数据为 GCJ-02 / BD-09，已说明转换方式）
- [ ] 城市名已去除「市」后缀，`year_built` 填的是建成年份
- [ ] 未引入第三方依赖、二进制文件或来源不明的批量抓取数据

## 数据来源与已知局限

<!-- 数据类 PR 必填：来源（年鉴/论文/官方网页）、覆盖范围（城市、条目数）、已知局限（坐标精度、年代存疑） -->

## 相关 Issue

<!-- 如 Fixes #12 -->

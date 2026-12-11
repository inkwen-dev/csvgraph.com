# 已知累计占比

[English](../../en/datasets/pareto--pareto-01.md)

用本例练习帕累托图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `pareto-01`.

[CSV](../../../datasets/practice/pareto/pareto-01.csv) | [TSV](../../../datasets/practice/pareto/pareto-01.tsv) | [Excel](../../../datasets/practice/pareto/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Cause`, `Count`

每行原因名称和同单位非负数量，总量需正。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/pareto.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 类别顺序 | `["A", "B", "C"]` |
| 数值 | `[60, 30, 10]` |
| 累计百分比 | `[60, 90, 100]` |

[返回数据列表](../datasets.md#pareto)

# 输入五数摘要

[English](../../en/datasets/boxplot--04-five-numbers.md)

用本例练习箱线图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `Five numbers`.

[CSV](../../../datasets/practice/boxplot/04-five-numbers.csv) | [TSV](../../../datasets/practice/boxplot/04-five-numbers.tsv) | [Excel](../../../datasets/practice/boxplot/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Group`, `Min`, `Q1`, `Median`, `Q3`, `Max`

原始模式输入组和观测值；摘要模式输入组、最小值、Q1、中位数、Q3、最大值，需明确选模式。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/boxplot.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

选择Summary摘要模式，映射最小值/Q1/中位数/Q3/最大值。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 数值 | `[{"label": "North", "values": [1, 2, 3, 4, 100], "outliers": []}, {"label": "South", "values": [-5, 0, 3, 5, 9], "outliers": []}, {"label": "East", "values": [0, 0, 0, 0, 0], "outliers": []}]` |

[返回数据列表](../datasets.md#boxplot)

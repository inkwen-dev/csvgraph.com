# 正值发散色

[English](../../en/datasets/heatmap--heatmap-03.md)

用本例练习热力图。先读图表指南，再调整设置。

**数据行:** 2. **工作表:** `heatmap-03`.

[CSV](../../../datasets/practice/heatmap/heatmap-03.csv) | [TSV](../../../datasets/practice/heatmap/heatmap-03.tsv) | [Excel](../../../datasets/practice/heatmap/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Team`, `Q1`, `Q2`

矩阵首列唯一行名，其他选中列为数值；长表选择X、Y、Value三列。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/heatmap.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

选Matrix矩阵、发散色、自动中点和色域，区分Actual range真实范围与Color domain着色范围。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 实际数据范围 | `[10, 40]` |
| 自动颜色中点 | `25` |
| 自动发散色域 | `[10, 40]` |

[返回数据列表](../datasets.md#heatmap)

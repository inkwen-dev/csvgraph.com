# 恒定矩阵

[English](../../en/datasets/heatmap--heatmap-04.md)

用本例练习热力图。先读图表指南，再调整设置。

**数据行:** 2. **工作表:** `heatmap-04`.

[CSV](../../../datasets/practice/heatmap/heatmap-04.csv) | [TSV](../../../datasets/practice/heatmap/heatmap-04.tsv) | [Excel](../../../datasets/practice/heatmap/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Team`, `Q1`, `Q2`

矩阵首列唯一行名，其他选中列为数值；长表选择X、Y、Value三列。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/heatmap.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

选Matrix自动色域，颜色范围即使扩为4—6，所有真实值仍为5。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 实际数据范围 | `[5, 5]` |
| 自动色域 | `[4, 6]` |
| 有效数值格 | `4` |

[返回数据列表](../datasets.md#heatmap)

# 长表重复坐标

[English](../../en/datasets/heatmap--heatmap-02.md)

用本例练习热力图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `heatmap-02`.

[CSV](../../../datasets/practice/heatmap/heatmap-02.csv) | [TSV](../../../datasets/practice/heatmap/heatmap-02.tsv) | [Excel](../../../datasets/practice/heatmap/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Store`, `Month`, `Value`

矩阵首列唯一行名，其他选中列为数值；长表选择X、Y、Value三列。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/heatmap.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

选择Long table长表，三列分别映射X/Y/Value，对North/Jan重复坐标比较Sum、Mean、有效值Count。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| North/Jan求和 | `5` |
| North/Jan均值 | `2.5` |
| North/Jan有效计数 | `2` |
| 有效坐标数 | `2` |

[返回数据列表](../datasets.md#heatmap)

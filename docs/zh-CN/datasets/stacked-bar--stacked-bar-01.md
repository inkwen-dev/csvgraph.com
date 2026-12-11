# 渠道总量与占比

[English](../../en/datasets/stacked-bar--stacked-bar-01.md)

用本例练习堆积柱状图。先读图表指南，再调整设置。

**数据行:** 2. **工作表:** `stacked-bar-01`.

[CSV](../../../datasets/practice/stacked-bar/stacked-bar-01.csv) | [TSV](../../../datasets/practice/stacked-bar/stacked-bar-01.tsv) | [Excel](../../../datasets/practice/stacked-bar/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Region`, `Online`, `Store`

一列类别、多列同单位组成量，相加必须有业务意义。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/stacked-bar.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 各列或各类合计 | `[50, 55]` |
| North各部分百分比 | `[60, 40]` |
| South各部分百分比 | `[72.72727272727273, 27.272727272727273]` |

[返回数据列表](../datasets.md#stacked-bar)

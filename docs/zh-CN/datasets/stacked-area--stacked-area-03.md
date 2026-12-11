# 重复连续横轴值

[English](../../en/datasets/stacked-area--stacked-area-03.md)

用本例练习堆积面积图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `stacked-area-03`.

[CSV](../../../datasets/practice/stacked-area/stacked-area-03.csv) | [TSV](../../../datasets/practice/stacked-area/stacked-area-03.tsv) | [Excel](../../../datasets/practice/stacked-area/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Date`, `Online`, `Store`

一列有序X、至少两列同单位非负数。Category等距保行序，Time/Number按真实间距。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/stacked-area.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

Time配Keep拒绝重复X；明确选Sum汇总，或改Category保留原始行。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 时间模式重复错误 | `"duplicate-x"` |
| 首组汇总值 | `[30, 15]` |
| 类别行数 | `3` |

[返回数据列表](../datasets.md#stacked-area)

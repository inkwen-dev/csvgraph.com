# 重复类别与明确求和

[English](../../en/datasets/grouped-bar--grouped-bar-05.md)

用本例练习分组柱状图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `grouped-bar-05`.

[CSV](../../../datasets/practice/grouped-bar/grouped-bar-05.csv) | [TSV](../../../datasets/practice/grouped-bar/grouped-bar-05.tsv) | [Excel](../../../datasets/practice/grouped-bar/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Region`, `Actual`, `Target`

一列类别和两列或更多同单位数值；共用柱图编辑器也接受单列数值。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/grouped-bar.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

先保行，再明确重复类别Sum，对比分组值。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| A系列汇总值 | `[25, 25]` |
| B系列汇总值 | `[30, 40]` |
| 保留原始行数 | `3` |

[返回数据列表](../datasets.md#grouped-bar)

# 大小写、Unicode与长标签

[English](../../en/datasets/frequency--frequency-03-long-labels.md)

用本例练习频数图。先读图表指南，再调整设置。

**数据行:** 75. **工作表:** `03-long-labels`.

[CSV](../../../datasets/practice/frequency/03-long-labels.csv) | [TSV](../../../datasets/practice/frequency/03-long-labels.tsv) | [Excel](../../../datasets/practice/frequency/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Event`

选定列每行一条原始回答，重复要保留，不把Count汇总列当原始回答。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/frequency.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 输入行数 | `75` |
| 非空数据行数 | `75` |
| 列数 | `1` |
| 各项出现次数 | `{"Search": 15, "search": 15, "Email, newsletter": 15, "社区活动 — long campaign name": 15, "Direct\nreturn": 15}` |

[返回数据列表](../datasets.md#frequency)

# 团队画像

[English](../../en/datasets/radar--02-team-profiles.md)

用本例练习雷达图。先读图表指南，再调整设置。

**数据行:** 4. **工作表:** `Team profiles`.

[CSV](../../../datasets/practice/radar/02-team-profiles.csv) | [TSV](../../../datasets/practice/radar/02-team-profiles.tsv) | [Excel](../../../datasets/practice/radar/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Measure`, `Team East`, `Team West`, `Team Central`

每行共同指标，每列对象分数；量表可比，规范化需说明。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/radar.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 类别标签 | `["Planning", "Delivery", "Quality", "Support"]` |
| 系列数 | `[[4.5, 4, 3.5, 4.5], [3, 4.5, 4, 4], [4, 3, 4.5, 3.5]]` |

[返回数据列表](../datasets.md#radar)

# 重复连接

[English](../../en/datasets/sankey--02-duplicate-links.md)

用本例练习桑基图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `02-duplicate-links`.

[CSV](../../../datasets/practice/sankey/02-duplicate-links.csv) | [TSV](../../../datasets/practice/sankey/02-duplicate-links.tsv) | [Excel](../../../datasets/practice/sankey/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Source`, `Target`, `Flow`

每行Source、Target、非负Flow，是汇总连接而非单人完整旅程。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/sankey.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 预期连接 | `2` |
| 首条流量 | `15` |

[返回数据列表](../datasets.md#sankey)

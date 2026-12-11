# 空或零总量

[English](../../en/datasets/doughnut--06-empty-total.md)

用本例练习圆环图。先读图表指南，再调整设置。

**数据行:** 2. **工作表:** `06-empty-total`.

[CSV](../../../datasets/practice/doughnut/06-empty-total.csv) | [TSV](../../../datasets/practice/doughnut/06-empty-total.tsv) | [Excel](../../../datasets/practice/doughnut/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Label`, `Value`

每行名称加非负数量，至少一项为正。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/doughnut.md)

这是故意无效的输入，应明确提示并阻止导出；修正或换回首个正常样例后检查恢复。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 需要纠正的错误 | `"category_total"` |

[返回数据列表](../datasets.md#doughnut)

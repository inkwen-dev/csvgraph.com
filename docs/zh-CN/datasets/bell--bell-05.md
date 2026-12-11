# 单条观测

[English](../../en/datasets/bell--bell-05.md)

用本例练习钟形曲线。先读图表指南，再调整设置。

**数据行:** 1. **工作表:** `bell-05`.

[CSV](../../../datasets/practice/bell/bell-05.csv) | [TSV](../../../datasets/practice/bell/bell-05.tsv) | [Excel](../../../datasets/practice/bell/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Measurement`

原始模式至少2个有效值且标准差正；Mean and SD模式用有限均值和正标准差，不编造观测。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/bell.md)

这是故意无效的输入，应明确提示并阻止导出；修正或换回首个正常样例后检查恢复。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 需要纠正的错误 | `"not-enough-observations"` |
| 能否导出 | `false` |

[返回数据列表](../datasets.md#bell)

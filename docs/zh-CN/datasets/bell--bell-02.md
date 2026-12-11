# 无表头首值

[English](../../en/datasets/bell--bell-02.md)

用本例练习钟形曲线。先读图表指南，再调整设置。

**数据行:** 5. **工作表:** `bell-02`.

[CSV](../../../datasets/practice/bell/bell-02.csv) | [TSV](../../../datasets/practice/bell/bell-02.tsv) | [Excel](../../../datasets/practice/bell/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Measurement`

原始模式至少2个有效值且标准差正；Mean and SD模式用有限均值和正标准差，不编造观测。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/bell.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

关闭First row has headers，第一项9也是观测。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 是否首行作表头 | `false` |
| 有效样本量 | `5` |
| 均值 | `10` |
| 首项数值的表头提醒 | `true` |

[返回数据列表](../datasets.md#bell)

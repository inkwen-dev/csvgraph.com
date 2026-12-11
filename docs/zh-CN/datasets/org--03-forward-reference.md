# 上级出现在后行

[English](../../en/datasets/org--03-forward-reference.md)

用本例练习组织图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `03-forward-reference`.

[CSV](../../../datasets/practice/org/03-forward-reference.csv) | [TSV](../../../datasets/practice/org/03-forward-reference.tsv) | [Excel](../../../datasets/practice/org/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Name`, `Reports to`, `Title`, `Employee ID`

姓名/上级，可选职位/员工ID，一个根上级留空；重名选ID，上级整列用ID。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/org.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 能否正常绘制 | `true` |
| 层级深度 | `3` |
| 节点数 | `3` |

[返回数据列表](../datasets.md#org)

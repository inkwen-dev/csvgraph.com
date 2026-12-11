# 重复任务名与排序

[English](../../en/datasets/gantt--03-repeat-sort.md)

用本例练习甘特图。先读图表指南，再调整设置。

**数据行:** 3. **工作表:** `03-repeat-sort`.

[CSV](../../../datasets/practice/gantt/03-repeat-sort.csv) | [TSV](../../../datasets/practice/gantt/03-repeat-sort.tsv) | [Excel](../../../datasets/practice/gantt/业务场景.xlsx)

在GitHub选Download raw file下载；CSV/TSV可点Raw复制文本。TSV用于粘贴，不用于文件打开入口。

## 列与含义

`Task`, `Start`, `End`, `Group`

每行任务、起止日期、可选组，优先年月日，斜线明确MDY/DMY。

除列名明确的次数、日期、比例或时长外，数值均为演示单位。同一指标单位一致，不自动换汇。

## 设置与预期行为

[图表操作说明](../charts/gantt.md)

核对下方数值、分组、顺序和提示。部分例子含缺测、重复或模式选择，不假定默认设置能回答全部检查。

本例需明确使用这些设置：

```json
{
  "ganttSort": "start"
}
```

## 独立核对值

下方是精确核对结构，不是需要添加到图中的数据行。false/true表示条件是否成立，null表示缺失；合计可在电子表格计算。

| 检查什么 | 应得到什么 |
| --- | --- |
| 能否正常绘制 | `true` |
| 任务持续天数 | `[2, 4, 3]` |
| 首项分组 | `"Team B"` |

[返回数据列表](../datasets.md#gantt)

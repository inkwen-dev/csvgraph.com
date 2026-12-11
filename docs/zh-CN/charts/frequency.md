# 频数图

[English](../../en/charts/frequency.md)

## 什么时候用

统计问卷回答或工单主题出现次数。

## 每行代表什么

选定列每行一条原始回答，重复要保留，不把Count汇总列当原始回答。

## 照着小表试一次

<!-- data:table:frequency:start -->
| Channel |
| --- |
| Email |
| Search |
| Email |
| Referral |
| Search |
| Email |
<!-- data:table:frequency:end -->

[CSV](../../../datasets/quick-start/frequency.csv) | [CSVGraph](https://csvgraph.com/frequency-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![频数图](../../../examples/guides/frequency.png)

## 图表怎样处理

去首尾空白、跳空值，按精确文本计数；大小写不同可为不同类。Email、Search、Email得到2和1。

## 常用设置

选回答列，再排序或横向显示长名。计数为整数，样式不去除原始重复观测。

[通用设置与导出](../settings.md)

## 容易误读的地方

已有类别和次数用柱图；连续原始测量需分区间用直方图。

## 更多练习

[查看本图全部场景](../datasets.md#frequency)

[全部控件与当前默认值](../controls/frequency.md)

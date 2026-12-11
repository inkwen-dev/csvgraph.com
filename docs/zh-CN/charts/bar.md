# 柱状图

[English](../../en/charts/bar.md)

## 适合解决什么问题

比较各地区订单多少，或比较各部门预算与实际支出。每根柱子的长度表示表格里已经有的数值。

## 先看懂表格

一行代表一个地区，Region是地区名称，Orders是订单数。如果有多列数值，每列会成为一组不同颜色的柱子，也叫一条系列。

<!-- data:table:regional-orders:start -->
| Region | Orders |
| --- | --- |
| North | 120 |
| South | 160 |
| East | 95 |
| West | 140 |
<!-- data:table:regional-orders:end -->

[CSV文件](../../../datasets/quick-start/regional-orders.csv)

## 照着做出图

1. [打开编辑器](https://csvgraph.com/bar-chart-generator/).

2. 复制上表并包含表头，粘贴到页面的大输入框；也可以打开CSV文件。

3. 在 **Data Source（选择数据列）** 中，类别列选Region，数值列选Orders。保持 **First row has headers（首行是表头）** 勾选。你应看到4根柱：South为160、North为120、West为140、East为95；South最高，East最低。

![柱状图](../../../examples/guides/bar.png)

## 图表怎样处理数据

柱图直接展示你提供的数值，不会自动统计原始回答出现了几次。同名类别默认仍可代表不同记录，只有明确选择支持的汇总方式才合并，不能自行假定已合并。

## 常用设置

名称长时用 **Orientation → Horizontal（方向→横向）**。比较柱长时保持 **Start at zero（从零开始）**。用 **Sort（排序）** 调整整个类别顺序。两列数值用并排柱比较；只有各列确实构成同一总量时才堆积。用坐标轴标题写单位，颜色和显示名不会改变数值。

## 什么时候换一种图

原始文本需要统计次数时用频数图，有序时间变化用折线图。预算和实际使用同一货币单位；订单数和收入单位不同，应分别画图，或明确解释独立坐标轴。

## 继续练习

先用4个类别完成入门，再做预算案例，学习多列、长标签和差额。地区经营月报中的订单数与收入不能直接当同一指标比较。

[全部练习数据](../datasets.md) | [导出与核对](../settings.md)

[全部控件与当前默认值](../controls/bar.md)

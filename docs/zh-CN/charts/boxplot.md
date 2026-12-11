# 箱线图

[English](../../en/charts/boxplot.md)

## 什么时候用

比较各组典型水平、离散与离群值。

## 每行代表什么

原始模式输入组和观测值；摘要模式输入组、最小值、Q1、中位数、Q3、最大值，需明确选模式。

## 照着小表试一次

<!-- data:table:boxplot:start -->
| Group | Value |
| --- | --- |
| Class A | 8 |
| Class A | 12 |
| Class A | 16 |
| Class A | 20 |
| Class A | 25 |
| Class B | 12 |
| Class B | 17 |
| Class B | 21 |
| Class B | 25 |
| Class B | 30 |
| Class C | 10 |
| Class C | 15 |
| Class C | 20 |
| Class C | 24 |
| Class C | 29 |
<!-- data:table:boxplot:end -->

[CSV](../../../datasets/quick-start/boxplot.csv) | [CSVGraph](https://csvgraph.com/box-plot-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![箱线图](../../../examples/guides/boxplot.png)

## 图表怎样处理

原始模式按所选四分位方法计算箱须；摘要模式展示有序五数，不能还原个体观测。小样本不同算法可能不同。

## 常用设置

选择原始或摘要模式与对应列，原始模式核分位算法；检查离群点，调箱体/标签不改数据。

[通用设置与导出](../settings.md)

## 容易误读的地方

五数必须有序。箱体不证明正态，也不展示完整分布；形状看直方，个体看点图。

## 更多练习

[查看本图全部场景](../datasets.md#boxplot)

[全部控件与当前默认值](../controls/boxplot.md)

# 分组柱状图

[English](../../en/charts/grouped-bar.md)

## 什么时候用

比较同一地区去年与今年的数值。

## 每行代表什么

一列类别和两列或更多同单位数值；共用柱图编辑器也接受单列数值。

## 照着小表试一次

<!-- data:table:grouped-bar:start -->
| Region | 2025 orders | 2026 orders |
| --- | --- | --- |
| North | 120 | 150 |
| South | 160 | 145 |
| East | 95 | 125 |
| West | 140 | 170 |
<!-- data:table:grouped-bar:end -->

[CSV](../../../datasets/quick-start/grouped-bar.csv) | [CSVGraph](https://csvgraph.com/grouped-bar-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![分组柱状图](../../../examples/guides/grouped-bar.png)

## 图表怎样处理

每类中各系列位置固定，缺值留位，不把后一根柱横移；零是真实值。同名类别默认分行，明确选Sum才汇总。

## 常用设置

在Data Source选择类别与数值列，使用并排呈现、零基线和清楚的方向；选择顺序决定并排列序。标签、间距、颜色只改外观。

[通用设置与导出](../settings.md)

## 容易误读的地方

只有各列构成同一总量才堆积。不同单位分图或明确说明独立轴。本页与普通柱图共用编辑器，不是两种计算。

## 更多练习

[查看本图全部场景](../datasets.md#grouped-bar)

[全部控件与当前默认值](../controls/grouped-bar.md)

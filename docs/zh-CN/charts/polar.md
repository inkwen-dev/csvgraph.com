# 极坐标面积图

[English](../../en/charts/polar.md)

## 什么时候用

用等角扇区和不同半径展示类别。

## 每行代表什么

每行类别与非负数值。

## 照着小表试一次

<!-- data:table:polar:start -->
| Season | Value |
| --- | --- |
| Spring | 40 |
| Summer | 70 |
| Autumn | 55 |
| Winter | 30 |
<!-- data:table:polar:end -->

[CSV](../../../datasets/quick-start/polar.csv) | [CSVGraph](https://csvgraph.com/polar-chart-generator/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![极坐标面积图](../../../examples/guides/polar.png)

## 图表怎样处理

本编辑器半径随值线性增长，面积随半径平方增长，不是面积正比编码，也不是饼图份额。百分比标签按有效值总和计算，不改半径。

## 常用设置

选名称/数值，调起始角、透明度、径向范围和刻度；精确值看标签/悬停，不估面积。

[通用设置与导出](../settings.md)

## 容易误读的地方

占比用饼，精确大小用柱，季节标签不意味着必须极坐标。

## 更多练习

[查看本图全部场景](../datasets.md#polar)

[全部控件与当前默认值](../controls/polar.md)

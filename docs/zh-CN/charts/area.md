# 面积图

[English](../../en/charts/area.md)

## 什么时候用

突出指标在有序时间点上的规模与变化。

## 每行代表什么

有序标签加一条或多条数值系列，行序需符合时间顺序。

## 照着小表试一次

<!-- data:table:area:start -->
| Month | Online | Retail |
| --- | --- | --- |
| Jan | 25 | 15 |
| Feb | 38 | 22 |
| Mar | 34 | 20 |
| Apr | 52 | 31 |
| May | 65 | 40 |
<!-- data:table:area:end -->

[CSV](../../../datasets/quick-start/area.csv) | [CSVGraph](https://csvgraph.com/area-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![面积图](../../../examples/guides/area.png)

## 图表怎样处理

在线和基线间填色，普通重叠面积不相加；缺测留断点，负值保留，日期不自动排序。

## 常用设置

调填充透明度避免遮挡；Smooth改曲线外观，Stepped优先。逐系列可继承或覆盖全图。颜色与数字显示不改观测。

[通用设置与导出](../settings.md)

## 容易误读的地方

精确看转折用折线；有意义的总量组成才用堆积面积，不能把重叠高度读成总量。

## 更多练习

[查看本图全部场景](../datasets.md#area)

[全部控件与当前默认值](../controls/area.md)

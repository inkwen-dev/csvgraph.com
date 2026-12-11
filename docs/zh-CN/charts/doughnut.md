# 圆环图

[English](../../en/charts/doughnut.md)

## 什么时候用

展示同一整体的组成，并可在中心显示总量。

## 每行代表什么

每行名称加非负数量，至少一项为正。

## 照着小表试一次

<!-- data:table:doughnut:start -->
| Channel | Visits |
| --- | --- |
| Search | 50 |
| Direct | 30 |
| Email | 12 |
| Social | 8 |
<!-- data:table:doughnut:end -->

[CSV](../../../datasets/quick-start/doughnut.csv) | [CSVGraph](https://csvgraph.com/donut-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![圆环图](../../../examples/guides/doughnut.png)

## 图表怎样处理

按有效总量计算份额；重名仍可分别成片，同一部分应在导入前合并。零没有可见面积。

## 常用设置

选择名称与数值，再调内孔、中心合计、数值/百分比标签和图例。中心合计是显示选项，不是新增数据行。

[通用设置与导出](../settings.md)

## 容易误读的地方

不需要中心空间可用饼图；很多接近份额用柱图更清楚。负值或全零输入需要纠正。

## 更多练习

[查看本图全部场景](../datasets.md#doughnut)

[全部控件与当前默认值](../controls/doughnut.md)

# 雷达图

[English](../../en/charts/radar.md)

## 什么时候用

比较少数产品在共同评分维度上的画像。

## 每行代表什么

每行共同指标，每列对象分数；量表可比，规范化需说明。

## 照着小表试一次

<!-- data:table:radar:start -->
| Metric | Product A | Product B |
| --- | --- | --- |
| Quality | 85 | 72 |
| Speed | 74 | 90 |
| Support | 92 | 70 |
| Value | 80 | 88 |
| Ease of use | 88 | 82 |
<!-- data:table:radar:end -->

[CSV](../../../datasets/quick-start/radar.csv) | [CSVGraph](https://csvgraph.com/radar-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![雷达图](../../../examples/guides/radar.png)

## 图表怎样处理

数值在放射轴连接成轮廓，维度顺序影响形状；面积不是综合分。缺测、重复维度、无效负评分需纠正。

## 常用设置

选指标/对象，设合理径向范围与标签，再调线填充点，所有对象同尺度；百分比有独立系列分母。

[通用设置与导出](../settings.md)

## 容易误读的地方

精确比较用分组柱，不把价格、时长、满意度未经说明放同一尺度。

## 更多练习

[查看本图全部场景](../datasets.md#radar)

[全部控件与当前默认值](../controls/radar.md)

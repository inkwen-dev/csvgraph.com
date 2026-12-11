# 漏斗图

[English](../../en/charts/funnel.md)

## 什么时候用

查看流程各阶段剩余人数。

## 每行代表什么

每行阶段和非负量，按流程顺序，同人群同时间口径。

## 照着小表试一次

<!-- data:table:funnel:start -->
| Stage | People |
| --- | --- |
| Visited | 1000 |
| Viewed product | 720 |
| Added to cart | 410 |
| Checkout | 240 |
| Purchased | 180 |
<!-- data:table:funnel:end -->

[CSV](../../../datasets/quick-start/funnel.csv) | [CSVGraph](https://csvgraph.com/funnel-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![漏斗图](../../../examples/guides/funnel.png)

## 图表怎样处理

保行序不按值排序，普通宽度用原值，对数选项用log(1+值)；提示保原值，百分比相对首阶段。

## 常用设置

选阶段/值，再选标签居中或右侧；明确检查对数变换，其宽度不再与次数成正比。

[通用设置与导出](../settings.md)

## 容易误读的地方

分支流向用桑基，阶段总数不能识别个体路径，后阶段变大可能是人群不同。

## 更多练习

[查看本图全部场景](../datasets.md#funnel)

[全部控件与当前默认值](../controls/funnel.md)

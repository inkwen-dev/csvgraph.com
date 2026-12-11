# 气泡图

[English](../../en/charts/bubble.md)

## 什么时候用

同时比较活动费用、注册数和客户数。

## 每行代表什么

每行X、Y数值和第三个非负大小指标，可选名称识别对象。

## 照着小表试一次

<!-- data:table:bubble:start -->
| Spend | Signups | Customers | Campaign |
| --- | --- | --- | --- |
| 1200 | 42 | 10 | Search |
| 2500 | 76 | 25 | Email |
| 4200 | 110 | 45 | Social |
| 6500 | 150 | 70 | Partners |
<!-- data:table:bubble:end -->

[CSV](../../../datasets/quick-start/bubble.csv) | [CSVGraph](https://csvgraph.com/bubble-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![气泡图](../../../examples/guides/bubble.png)

## 图表怎样处理

X/Y定位置，气泡大小表示第三指标，屏幕半径不等于原值。缺坐标或无效大小不能成有效泡，X/Y可为负。

## 常用设置

核对X、Y、大小和名称，调透明度/大小观察重叠，坐标轴分别写单位，多结果保持同一行对应。

[通用设置与导出](../settings.md)

## 容易误读的地方

只需两个指标用散点，不凭肉眼圆面积断言精确比例，零大小可能不可见。

## 更多练习

[查看本图全部场景](../datasets.md#bubble)

[全部控件与当前默认值](../controls/bubble.md)

# 折线图

[English](../../en/charts/line.md)

## 适合解决什么问题

逐月比较线上与门店订单，查看变化方向、转折和两者差距。

## 先看懂表格

一行代表一个月，Month提供标签顺序，Online orders和Store orders都是订单数，各列画成一条线。

<!-- data:table:monthly-orders:start -->
| Month | Online orders | Store orders |
| --- | --- | --- |
| Jan | 120 | 95 |
| Feb | 145 | 110 |
| Mar | 132 | 125 |
| Apr | 170 | 118 |
| May | 158 | 140 |
| Jun | 190 | 152 |
<!-- data:table:monthly-orders:end -->

[CSV文件](../../../datasets/quick-start/monthly-orders.csv)

## 照着做出图

1. [打开编辑器](https://csvgraph.com/line-graph-generator/).

2. 复制上表并包含表头，粘贴到页面的大输入框；也可以打开CSV文件。

3. 类别列选Month，数值列同时选两列订单。应看到6个月和2条线，6月线上订单190、门店152。线上订单从2月145降到3月132，因此整体增长不等于每月都增长。

![折线图](../../../examples/guides/line.png)

## 图表怎样处理数据

编辑器按输入行顺序连点，不自动按日期排序，也不把各条线相加。日期格式只改标签，不会把乱序表排好。缺测形成空缺，不能当作测量为零。

## 常用设置

用 **Line width（线宽）** 和点大小保持清楚。**Smooth（平滑）** 只改变外观；**Stepped（阶梯）** 表示阶段跳变，优先于平滑。趋势线或参考线是计算结果，不是额外观测。写清坐标轴单位，使用左右独立轴时解释各自单位。显示小数位不会改变原值。

## 什么时候换一种图

突出数值量感可用面积图；各列确实组成总量且要看贡献变化时才用堆积面积。无序对象的成对测量用散点图，不要按行随意连线。

## 继续练习

进阶月报含Orders和Revenue，单位不同，只选订单或分别画图。缺失值练习另展示空缺、零和未排序日期。

[全部练习数据](../datasets.md) | [导出与核对](../settings.md)

[全部控件与当前默认值](../controls/line.md)

# 月度订单趋势

[English](../../en/examples/monthly-orders.md)

使用合成[CSV](../../../datasets/practice/line/01-monthly.csv)，或[工作簿](../../../datasets/practice/line/业务场景.xlsx)的`01-monthly`表。

打开[折线编辑器](https://csvgraph.com/line-graph-generator/)，Month作为类别，只选择Orders作为数值。原表Revenue单位不同；复现本例时只复制前两列粘贴，月份保持原顺序。

共24个月，订单从100到294，合计4728。整体上升过程中仍有局部下降，不代表每个月都增长。

把 **Chart title（图标题）** 填为`Monthly orders, 2025–2026`，**Y-axis title（纵轴标题）** 填`Orders`。悬停首尾两点核对100与294。合计在工作簿中对24个Orders单元格求和，不要把总量作为新月份画进图。

下图于2026-12-11按这些设置从实际编辑器下载。中英文资料共用英语标签的图，不代表中文界面截图。

![月度订单](../../../examples/monthly-orders/chart.png)

[PNG](../../../examples/monthly-orders/chart.png) | [SVG](../../../examples/monthly-orders/chart.svg)

这些是合成订单数，不是预测。制作自己的报告时补充标题和单位。

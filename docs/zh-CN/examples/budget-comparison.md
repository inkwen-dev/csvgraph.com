# 预算与实际对比

[English](../../en/examples/budget-comparison.md)

使用合成[CSV数据](../../../datasets/practice/bar/03-budget.csv)，或[工作簿](../../../datasets/practice/bar/业务场景.xlsx)中的`03-budget`表。

打开[柱图编辑器](https://csvgraph.com/bar-chart-generator/)，导入文件，将Department映射为类别，Budget和Actual映射为数值。两者使用相同的演示货币单位，放在同一数值轴上，基线从零开始。

共18个部门，预算合计113310，实际合计114030，实际比预算多720。这是学习数据，不是真实机构支出。

打开 **Customize chart（调整图表）**，把 **Orientation（方向）** 选为 **Horizontal（横向）**，基础字号设为10，让18个部门名称完整显示。标题填`Budget vs actual (illustrative currency units)`，说明使用演示货币单位，不冒充真实币种。预算与实际并排，数值轴从零开始。

检查合计时，在电子表格里分别对18个Budget和Actual单元格求和。图中比较的是各部门，不要把总计再作为一个部门。第1个部门两值为4000和3700，第18个为8590和8970，可以先核对这两组柱。

下图于2026-12-11按这些设置从实际编辑器下载。中英文共用英语标签的图，不代表中文界面截图。

![预算与实际](../../../examples/budget-comparison/chart.png)

[PNG](../../../examples/budget-comparison/chart.png) | [SVG](../../../examples/budget-comparison/chart.svg)

PNG适合文档，SVG适合矢量缩放。复用前核对标签、颜色和单位。

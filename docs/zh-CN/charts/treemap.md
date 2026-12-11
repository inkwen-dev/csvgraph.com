# 矩形树图

[English](../../en/charts/treemap.md)

## 什么时候用

比较部门预算及内部团队构成。

## 每行代表什么

叶节点名称和正数，可选父级列作为Secondary X-Axis。

## 照着小表试一次

<!-- data:table:treemap:start -->
| Department | Team | Budget |
| --- | --- | --- |
| Product | Design | 42 |
| Product | Engineering | 68 |
| Operations | Support | 28 |
| Operations | Success | 22 |
| Sales | Sales | 40 |
<!-- data:table:treemap:end -->

[CSV](../../../datasets/quick-start/treemap.csv) | [CSVGraph](https://csvgraph.com/treemap-generator/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![矩形树图](../../../examples/guides/treemap.png)

## 图表怎样处理

矩形面积表示量，重复父级/叶路径求和，父级是子项合计不重复计数，零无可见面积。

## 常用设置

核父、叶、值列，再调标签字号颜色；不同父级下同名叶不应当一条路径。

[通用设置与导出](../settings.md)

## 容易误读的地方

汇报关系用组织图，不用预算大小代表岗位；少量平面组成可饼/柱，负面积无效。

## 更多练习

[查看本图全部场景](../datasets.md#treemap)

[全部控件与当前默认值](../controls/treemap.md)

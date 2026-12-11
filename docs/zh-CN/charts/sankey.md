# 桑基图

[English](../../en/charts/sankey.md)

## 什么时候用

展示数量在来源、去向和中间阶段间流动。

## 每行代表什么

每行Source、Target、非负Flow，是汇总连接而非单人完整旅程。

## 照着小表试一次

<!-- data:table:sankey:start -->
| Source | Target | Flow |
| --- | --- | --- |
| Search | Product | 60 |
| Social | Product | 40 |
| Product | Cart | 70 |
| Product | Exit | 30 |
| Cart | Purchase | 50 |
| Cart | Exit | 20 |
<!-- data:table:sankey:end -->

[CSV](../../../datasets/quick-start/sankey.csv) | [CSVGraph](https://csvgraph.com/sankey-diagram-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![桑基图](../../../examples/guides/sankey.png)

## 图表怎样处理

同名节点合并，重复边求和，零边省略；必须有向无环，去循环或给重复阶段不同名字。进出不等可以存在，不自动守恒。

## 常用设置

选来源、去向、量，调节点文字、宽度、间距、颜色；别名只改显示，不改身份/流量。

[通用设置与导出](../settings.md)

## 容易误读的地方

跨阶段不能相加当独立人数，小例边量合计270但起点100、购买50；单线阶段总量用漏斗。

## 更多练习

[查看本图全部场景](../datasets.md#sankey)

[全部控件与当前默认值](../controls/sankey.md)

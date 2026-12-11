# 帕累托图

[English](../../en/charts/pareto.md)

## 什么时候用

找出对非负总量贡献最大的原因。

## 每行代表什么

每行原因名称和同单位非负数量，总量需正。

## 照着小表试一次

<!-- data:table:pareto:start -->
| Cause | Count |
| --- | --- |
| Disconnect | 60 |
| Latency | 30 |
| Other | 10 |
<!-- data:table:pareto:end -->

[CSV](../../../datasets/quick-start/pareto.csv) | [CSVGraph](https://csvgraph.com/pareto-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![帕累托图](../../../examples/guides/pareto.png)

## 图表怎样处理

同名原因合并、数值降序、计算累计占比；并列保首次顺序，零排末，负数需修正。60/30/10累计60%、90%、100%。

## 常用设置

左轴读量、右轴读累计百分比，可开累计线和阈值，不另输入累计列；单位设置不能把百分比当次数。

[通用设置与导出](../settings.md)

## 容易误读的地方

不保证80/20规律；只看大小用排序柱图，全零无法计算占比。

## 更多练习

[查看本图全部场景](../datasets.md#pareto)

[全部控件与当前默认值](../controls/pareto.md)

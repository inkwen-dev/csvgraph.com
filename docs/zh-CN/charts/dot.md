# 点图

[English](../../en/charts/dot.md)

## 什么时候用

看清每条观测、重复值与间隔。

## 每行代表什么

每行一个数值，可选组名；重复值保留多行。

## 照着小表试一次

<!-- data:table:dot:start -->
| Group | Value |
| --- | --- |
| Red | 2 |
| Red | 2 |
| Red | 2 |
| Red | 4 |
| Red | 4 |
| Blue | 2 |
| Blue | 2 |
| Blue | 3 |
| Blue | 3 |
| Blue | 3 |
| Blue | 5 |
| Blue | 5 |
<!-- data:table:dot:end -->

[CSV](../../../datasets/quick-start/dot.csv) | [CSVGraph](https://csvgraph.com/dot-plot-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![点图](../../../examples/guides/dot.png)

## 图表怎样处理

每条观测一个点，同值堆叠；不是用一个圆点代表类别均值的棒棒糖图。负数、小数保留。

## 常用设置

选择数值与可选分组，只有业务上合理才关闭分组。调点大小、间距与精度，按已知观测数核点。

[通用设置与导出](../settings.md)

## 容易误读的地方

大批连续分布用直方图，中位数和离散用箱线；不要为美观删离群点。

## 更多练习

[查看本图全部场景](../datasets.md#dot)

[全部控件与当前默认值](../controls/dot.md)

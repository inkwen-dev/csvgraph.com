# 甘特图

[English](../../en/charts/gantt.md)

## 什么时候用

查看任务起止与重叠。

## 每行代表什么

每行任务、起止日期、可选组，优先年月日，斜线明确MDY/DMY。

## 照着小表试一次

<!-- data:table:gantt:start -->
| Task | Start date | End date | Group |
| --- | --- | --- | --- |
| Project kickoff | 2026-01-26 | 2026-01-30 | Planning |
| Requirements review | 2026-01-27 | 2026-02-02 | Planning |
| Build reporting dashboard | 2026-02-02 | 2026-02-10 | Delivery |
| Review and testing | 2026-02-09 | 2026-02-13 | Delivery |
| Launch | 2026-02-16 | 2026-02-20 | Delivery |
<!-- data:table:gantt:end -->

[CSV](../../../datasets/quick-start/gantt.csv) | [CSVGraph](https://csvgraph.com/gantt-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![甘特图](../../../examples/guides/gantt.png)

## 图表怎样处理

起止日均计，同日一天；默认原序或按开始排序。Excel真日期按工作簿格式，不猜普通数值。

## 常用设置

选任务/开始/结束/组，设日期顺序/排序；Fit全览，Full size滚动，下载全图。

[通用设置与导出](../settings.md)

## 容易误读的地方

最多80任务，缺/错日期或结束早于开始阻止导出，改正恢复；静态图不做依赖排程、资源或进度管理。

## 更多练习

[查看本图全部场景](../datasets.md#gantt)

[全部控件与当前默认值](../controls/gantt.md)

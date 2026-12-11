# 组织图

[English](../../en/charts/org.md)

## 什么时候用

说明团队中谁向谁汇报。

## 每行代表什么

姓名/上级，可选职位/员工ID，一个根上级留空；重名选ID，上级整列用ID。

## 照着小表试一次

<!-- data:table:org:start -->
| Name | Reports to | Title | Employee ID |
| --- | --- | --- | --- |
| Alex Morgan |  | Director | E01 |
| Sam Taylor | E01 | Engineering Manager | E02 |
| Jordan Lee | E01 | Operations Lead | E03 |
| Riley Chen | E02 | Software Engineer | E04 |
| Avery Patel | E03 | Project Coordinator | E05 |
| Casey Ross | E03 | Support Specialist | E06 |
<!-- data:table:org:end -->

[CSV](../../../datasets/quick-start/org.csv) | [CSVGraph](https://csvgraph.com/org-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![组织图](../../../examples/guides/org.png)

## 图表怎样处理

引用形成单根树，可指后行；每人最多一上级，去首尾空白精确匹配，不按行序猜。

## 常用设置

选姓名、上级、可选岗位/ID，数据岗位Title区别于图标题；Fit/Full size只改预览，导出全图。

[通用设置与导出](../settings.md)

## 容易误读的地方

最多80人、15叶、16层；缺/重复ID、缺上级、自报、循环、多根需纠正，不暗示多上级、头像、拖拽。

## 更多练习

[查看本图全部场景](../datasets.md#org)

[全部控件与当前默认值](../controls/org.md)

# 世界地图

[English](../../en/charts/map.md)

## 什么时候用

查看国家级指标的地域分布。

## 每行代表什么

每行国家名或受支持两/三字母代码与一个数值，不是经纬度点图。

## 照着小表试一次

<!-- data:table:map:start -->
| Country | Visitors |
| --- | --- |
| USA | 1500 |
| GBR | 1250 |
| DEU | 1100 |
| FRA | 980 |
| CAN | 900 |
| AUS | 780 |
| NLD | 720 |
| CHN | 650 |
| IND | 560 |
| BRA | 430 |
<!-- data:table:map:end -->

[CSV](../../../datasets/quick-start/map.csv) | [CSVGraph](https://csvgraph.com/world-map-generator/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![世界地图](../../../examples/guides/map.png)

## 图表怎样处理

匹配简化国家边界，未知名/无几何小地区提示而不乱分配；重复可求和/平均/最后。总量不自动成人均。

## 常用设置

选国家/值、重复策略、连续/发散色标，核范围、无数据色、边界；负变化可发散色。

[通用设置与导出](../settings.md)

## 容易误读的地方

边界为描述而非争议立场，大国视觉面积更大，精确排名用柱图。

## 更多练习

[查看本图全部场景](../datasets.md#map)

[全部控件与当前默认值](../controls/map.md)

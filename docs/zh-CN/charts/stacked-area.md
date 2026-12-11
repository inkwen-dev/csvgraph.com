# 堆积面积图

[English](../../en/charts/stacked-area.md)

## 什么时候用

查看总量随时间变化及各部分贡献。

## 每行代表什么

一列有序X、至少两列同单位非负数。Category等距保行序，Time/Number按真实间距。

## 照着小表试一次

<!-- data:table:stacked-area:start -->
| Month | Online | Store |
| --- | --- | --- |
| Jan | 20 | 10 |
| Feb | 30 | 15 |
| Mar | 24 | 18 |
<!-- data:table:stacked-area:end -->

[CSV](../../../datasets/quick-start/stacked-area.csv) | [CSVGraph](https://csvgraph.com/stacked-area-chart-maker/)

复制完整表格含表头到编辑器，或下载打开CSV，在Data Source核对所选列。下图为对应页面样例，数值均为虚构练习。

![堆积面积图](../../../examples/guides/stacked-area.png)

## 图表怎样处理

每层厚度是该系列，最上边界是总量。Gap在任一所选值缺测时断开所有累计层；明确选Zero才补零并提示。连续X需唯一递增，或明确排序/汇总。

## 常用设置

明确选择类别、时间或数值X。Absolute看量，100%看完整正总量的组成。换系列顺序只改叠放，不改数量。

[通用设置与导出](../settings.md)

## 容易误读的地方

负组成值拒绝；连续X重复需明确Sum或改Category，不静默合并。零总量不能当100%组成，精确比较系列走势用折线。

## 更多练习

### 时间、重复与缺测

Time只接受明确年月日或带时区时间戳、Excel真实日期；Number要求有限数值。连续X必须唯一递增，Sort by X可明确排序。重复X可选Sum或改Category，不能静默画竖跳。Sum中任一原始组成缺值，该组成的汇总仍缺失；日期显示格式与排序独立。

小表Online为20/30/24，Store为10/15/18，顶部合计30/45/42。100%只对完整且总量大于零的行归一；全零留断点并提示No positive total。改系列顺序不改变原值或稳定颜色。这里不使用平滑、阶梯、趋势、独立右轴或对数轴，避免改变层间加法含义。

[查看本图全部场景](../datasets.md#stacked-area)

[全部控件与当前默认值](../controls/stacked-area.md)

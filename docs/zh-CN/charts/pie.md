# 饼图

[English](../../en/charts/pie.md)

## 适合解决什么问题

展示网站访问量来自哪些渠道。所有扇区必须是同一个整体的组成部分。

## 先看懂表格

一行代表一个来源，Channel是扇区名称，Visits是访问次数。可以直接输入次数，不必先算百分比。

<!-- data:table:traffic-share:start -->
| Channel | Visits |
| --- | --- |
| Search | 50 |
| Direct | 30 |
| Referral | 20 |
<!-- data:table:traffic-share:end -->

[CSV文件](../../../datasets/quick-start/traffic-share.csv)

## 照着做出图

1. [打开编辑器](https://csvgraph.com/pie-chart-generator/).

2. 复制上表并包含表头，粘贴到页面的大输入框；也可以打开CSV文件。

3. 名称列选Channel，数值列选Visits。总量100，Search占50%、Direct占30%、Referral占20%。通过图例或悬停查看颜色与来源的对应关系。

![饼图](../../../examples/guides/pie.png)

## 图表怎样处理数据

图表把每个正值除以总量，用角度表示份额。零没有正值扇区，负数不适合普通占比。不要把合计行和组成项一起画入。

## 常用设置

用 **Show value labels（显示数值标签）** 显示数值，需要时开启百分比。**Start angle（起始角度）** 只改方向，不改份额；扇区间距和拉开效果也不改变数量。悬停效果属于交互，不代表静态导出中也会出现。

## 什么时候换一种图

圆环图表达同一部分与整体关系，中心可留出空间。类别很多或份额接近时，用柱图更容易精确比较。

## 继续练习

进阶渠道数据中Search为500/1000，Unused为零。极小份额数据主项占99%，要检查小正值，不能因扇区小就当零。

[全部练习数据](../datasets.md) | [导出与核对](../settings.md)

[全部控件与当前默认值](../controls/pie.md)

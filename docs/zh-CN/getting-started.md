# 用4行数据做出第一张图

[English](../en/getting-started.md)

你会比较4个地区的订单，再下载一张图。不用准备自己的数据，也不用注册。

## 1. 复制这张小表

<!-- data:csv:regional-orders:start -->
```csv
Region,Orders
North,120
South,160
East,95
West,140
```
<!-- data:csv:regional-orders:end -->

点击代码块的复制按钮，或选中完整5行复制。也可以打开[CSV文件](../../datasets/quick-start/regional-orders.csv)：在GitHub文件页点击 **Download raw file（下载原文件）**；或点击 **Raw** 后保存为`.csv`文件。

## 2. 粘贴到作图工具

打开[柱状图编辑器](https://csvgraph.com/bar-chart-generator/)，把文本粘贴到页面的大表格输入框。保持 **First row has headers（首行是表头）** 勾选，这样Region和Orders会作为列名。

![输入与四根柱](../../examples/tutorial/input.png)

这时应看到4根柱。如果仍是页面原示例，先检查输入框是否已有完整5行文本。

## 3. 检查用了哪两列

展开预览旁的 **Data Source（选择数据列）**，类别列应为Region，数值列应为Orders。South为160，应最高；East为95，应最低。把鼠标移到柱上可以读出数值。网站按钮目前是英文，这里同时给出中文含义。

## 4. 补上标题和单位

打开 **Customize chart（调整图表）**，再展开 **General（通用）**，把 **Chart title（图标题）** 填为`Orders by region`；坐标轴设置中的 **Y-axis title（纵轴标题）** 填`Orders`。保持数值轴从零开始。下图使用这些设置。

![完成后的地区订单图](../../examples/guides/bar.png)

## 5. 下载并打开图片

点击 **Download PNG（下载PNG）**。需要SVG时展开下载选项，再选 **Download SVG**。打开保存的图片，核对4个名称、图标题和订单单位是否清楚。以后改图还需要原表，请自行保留。

先逐项核对柱子的值。如果还想检查总量，可在电子表格里计算120+160+95+140=515；这是额外核对，不要把合计当作第5个地区画进去。

[接着做月度折线图](charts/line.md) | [换成自己的表格](data-preparation.md)

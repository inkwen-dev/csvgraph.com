# CSVGraph｜免费在线 CSV 与 Excel 图表生成器

**把 CSV 或 Excel 数据快速变成清晰图表，用在报告、课堂材料或演示文稿。** CSVGraph 是一款免费的在线图表生成器：在浏览器里粘贴表格或打开文件，选择图表和数据列，检查预览，再下载 PNG 或 SVG。无需注册，不加水印。

[打开 CSVGraph 开始作图](https://csvgraph.com/) · [English](README.md) · [了解 CSVGraph](https://csvgraph.com/about/)

## CSVGraph 是什么？这个仓库有什么？

CSVGraph 帮你把手头的数据表做成容易阅读、方便分享的图。你可以比较不同类别、查看一段时间内的变化、观察数据分布，或展示部分与整体之间的关系。它适合学生和教师制作作业与课件，也适合研究者、运营和营销团队快速整理报告图表。

这个仓库是配套的**双语学习资料和练习库**，不是 CSVGraph 在线工具的应用源码。这里有 25 类图表的使用指南、137 个合成练习场景、可下载的数据表、完整案例，以及数据格式和容量边界说明。每份练习都说明输入列、预期结果和需要留意的地方；部分练习故意放入错误数据，用来练习识别问题。

## 4 步做出第一张图

1. [打开在线作图工具](https://csvgraph.com/)。
2. 粘贴 Excel 或 Google Sheets 中的表格，或打开 CSV、Excel `.xlsx`／`.xls` 文件；也可以先[用 4 行示例数据试做](docs/zh-CN/getting-started.md)。
3. 选择图表类型和要使用的数据列，检查预览并按需要调整标题、单位和样式。
4. 下载 PNG 或 SVG，插入报告、课件或演示文稿。

练习请用虚构数据；不要把私人或机密表格提交到公开仓库。

## 从你的问题开始

| 你想做什么 | 从这里开始 |
| --- | --- |
| 不确定哪种图适合手头的数据 | [按问题选择图表](docs/zh-CN/choosing-a-chart.md) |
| 想了解某一种图怎么准备数据、怎么看结果 | [25 类图表指南](docs/zh-CN/README.md) |
| 需要可复制或下载的练习数据 | [合成数据与完整练习](docs/zh-CN/datasets.md) |
| 数据格式、日期、空值或文件大小有问题 | [格式与容量边界](docs/zh-CN/data-formats.md) · [常见问题](docs/zh-CN/faq.md) |
| 想看一份从表格到成图的完整过程 | [预算与实际案例](docs/zh-CN/examples/budget-comparison.md) · [月度订单案例](docs/zh-CN/examples/monthly-orders.md) |

## 看两个作图例子

下面的图分别展示按地区比较订单，以及查看月度订单变化。点开对应指南，可以查看示例数据、图表选择和设置说明。

**比较类别：各地区订单** · [柱状图指南](docs/zh-CN/charts/bar.md)

![各地区订单柱状图](examples/guides/bar.png)

**查看时间变化：月度订单** · [折线图指南](docs/zh-CN/charts/line.md)

![月度订单折线图](examples/guides/line.png)

## 隐私、数据和许可

在线编辑器在你的浏览器中读取和处理粘贴或打开的表格，图表数据不会上传到 CSVGraph 服务器。网站可能记录页面访问以及图表类型、导入方式、下载类型等一般使用事件；不会把表格单元格内容发送给分析工具。细节见[隐私政策](https://csvgraph.com/privacy/)。

仓库中的指南、合成练习数据、场景说明和原创案例图按 [CC BY 4.0](LICENSE.md) 授权，可按许可条款分享和改编。`tools/` 下独立的资料生成与检查脚本使用 [MIT 许可](tools/LICENSE)。许可不包括 CSVGraph 产品源码、品牌标识或第三方材料。

## 反馈与贡献

发现步骤不清楚、数据例子有问题，或希望增加某类练习？可以[提交问题或建议](https://github.com/inkwen-dev/csvgraph.com/issues/new)。请描述使用的图表、操作步骤和期望结果；用小型虚构数据说明即可，不要公开私人表格。

修改指南或数据前，请阅读[维护说明](MAINTAINING.zh-CN.md)和[贡献指南](CONTRIBUTING.zh-CN.md)，并保持中英文内容一致。

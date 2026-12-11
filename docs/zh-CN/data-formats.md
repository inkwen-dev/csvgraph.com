# 数据格式、常见错误与容量边界

[English](../en/data-formats.md)

## 下载与复制

GitHub文件页用Download raw file下载，或Raw复制CSV/TSV文本。Excel先下载，再选择指定工作表。复制电子表格单元格是制表符文本；文件打开支持CSV/XLSX/XLS，不接受TSV文件。

## 数字与CSV引号

每列保持同一币种与单位，货币符号不换汇。括号可表示会计负数，12%代表0.12；百分数和普通数混列要检查，不能把25擅自认作25%。

名称或千分位数字中的逗号需要CSV引号包住；单元格内双引号写两次。换行也可以在一个引号单元格里，所以物理行数不等于观测条数。故意错误的CSV和修正的TSV/Excel并不相同，不要把它们全部重生成同一种输入。

逗号小数需要明确选择数字格式，不凭一个逗号猜地区。001等类别编码保持文本，零与空白分开；科学计数与编号也不能混淆。

## 日期与Excel真实单元格

优先年-月-日；斜线日期明确月日或日月。显示格式与源值解释不同，Excel日期/金额/百分比存储值与显示文字可能不同。

## 逐项格式练习说明

| 例子 | 应检查什么 |
| --- | --- |
| 美元与千分位 [CSV](../../datasets/supplemental/格式与异常/01-usd.csv) / [TSV](../../datasets/supplemental/格式与异常/01-usd.tsv) | 两值合计3580，含逗号的CSV金额需引号。 |
| 会计负数 [CSV](../../datasets/supplemental/格式与异常/02-accounting.csv) / [TSV](../../datasets/supplemental/格式与异常/02-accounting.tsv) | 值-1234.5、-25.5、0，合计-1260，用支持负值的图。 |
| 名称与数字中的引号 [CSV](../../datasets/supplemental/格式与异常/03-quoted-thousands.csv) / [TSV](../../datasets/supplemental/格式与异常/03-quoted-thousands.tsv) | SKU, A是一格，数值1234.56/2345.44，safe TSV完整加引号。 |
| 百分数与小数 [CSV](../../datasets/supplemental/格式与异常/04-percent.csv) / [TSV](../../datasets/supplemental/格式与异常/04-percent.tsv) | 12%、25%、0%存0.12、0.25、0，不重复乘100。 |
| 百分比与普通数混列 [CSV](../../datasets/supplemental/格式与异常/05-mixed-units.csv) / [TSV](../../datasets/supplemental/格式与异常/05-mixed-units.tsv) | 12%和25是0.12和25，不擅自把25当25%。 |
| 零与空 [CSV](../../datasets/supplemental/格式与异常/06-zero-blank.csv) / [TSV](../../datasets/supplemental/格式与异常/06-zero-blank.tsv) | 零保留0，空白缺测，另一值2。 |
| 引号与单元格换行 [CSV](../../datasets/supplemental/格式与异常/07-quote-newline.csv) / [TSV](../../datasets/supplemental/格式与异常/07-quote-newline.tsv) | 三条观测10、20、30，物理文本行数不等于观测行。 |
| 未加引号的错误CSV [CSV](../../datasets/supplemental/格式与异常/08-bad-unquoted.csv) / [TSV](../../datasets/supplemental/格式与异常/08-bad-unquoted.tsv) | CSV应拒绝额外列，TSV/工作簿是修正后的两列。 |
| 末尾空字段 [CSV](../../datasets/supplemental/格式与异常/09-trailing-empty.csv) / [TSV](../../datasets/supplemental/格式与异常/09-trailing-empty.tsv) | 额外末尾空字段不增加业务列，值12、13。 |
| 额外非空字段 [CSV](../../datasets/supplemental/格式与异常/10-extra-value.csv) / [TSV](../../datasets/supplemental/格式与异常/10-extra-value.tsv) | CSV拒绝多出的99，修正TSV/工作簿为12和13。 |
| 明确逗号小数 [CSV](../../datasets/supplemental/格式与异常/11-decimal-comma.csv) / [TSV](../../datasets/supplemental/格式与异常/11-decimal-comma.tsv) | 明确comma-decimal解释，1,25/2,50成为1.25/2.5。 |
| 前导零标签 [CSV](../../datasets/supplemental/格式与异常/12-identifiers.csv) / [TSV](../../datasets/supplemental/格式与异常/12-identifiers.tsv) | 001、002保留类别名，数值10、20。 |
| 带符号百分比 [CSV](../../datasets/supplemental/格式与异常/13-negative-percent.csv) / [TSV](../../datasets/supplemental/格式与异常/13-negative-percent.tsv) | 成为-0.125和0.005，不是有效饼图份额。 |
| 科学计数 [CSV](../../datasets/supplemental/格式与异常/14-scientific.csv) / [TSV](../../datasets/supplemental/格式与异常/14-scientific.tsv) | 1e3为1000，2.5e-2为0.025，不盲转类别编号。 |
| 长多语言标签 [CSV](../../datasets/supplemental/格式与异常/15-long-unicode.csv) / [TSV](../../datasets/supplemental/格式与异常/15-long-unicode.tsv) | 标签与10、20对应，预览/导出不串列。 |
| 英镑 [CSV](../../datasets/supplemental/格式与异常/16-gbp.csv) / [TSV](../../datasets/supplemental/格式与异常/16-gbp.tsv) | 解析1234.56和2345.44，保持单一币种。 |
| 欧元 [CSV](../../datasets/supplemental/格式与异常/17-eur.csv) / [TSV](../../datasets/supplemental/格式与异常/17-eur.tsv) | 解析同上，不执行汇率换算。 |

工作簿另有真实数值、货币、百分比与日期单元格，选择16-typed-source或17-regional-formats比较存储值和显示格式，与故意错误CSV用途不同。

## 容量练习

通用上限5MiB、2000数据行、50列、50000单元格；部分图型更严格。甘特最多80任务，组织最多80人、15叶、16层。大文件用于验证拒绝提示及恢复，不表示支持该大小。请用虚构数据练习。


## 货币、百分比、引号与地区格式

- [01-usd.csv](../../datasets/supplemental/格式与异常/01-usd.csv)
- [01-usd.tsv](../../datasets/supplemental/格式与异常/01-usd.tsv)
- [02-accounting.csv](../../datasets/supplemental/格式与异常/02-accounting.csv)
- [02-accounting.tsv](../../datasets/supplemental/格式与异常/02-accounting.tsv)
- [03-quoted-thousands-safe.tsv](../../datasets/supplemental/格式与异常/03-quoted-thousands-safe.tsv)
- [03-quoted-thousands.csv](../../datasets/supplemental/格式与异常/03-quoted-thousands.csv)
- [03-quoted-thousands.tsv](../../datasets/supplemental/格式与异常/03-quoted-thousands.tsv)
- [04-percent.csv](../../datasets/supplemental/格式与异常/04-percent.csv)
- [04-percent.tsv](../../datasets/supplemental/格式与异常/04-percent.tsv)
- [05-mixed-units.csv](../../datasets/supplemental/格式与异常/05-mixed-units.csv)
- [05-mixed-units.tsv](../../datasets/supplemental/格式与异常/05-mixed-units.tsv)
- [06-zero-blank.csv](../../datasets/supplemental/格式与异常/06-zero-blank.csv)
- [06-zero-blank.tsv](../../datasets/supplemental/格式与异常/06-zero-blank.tsv)
- [07-quote-newline.csv](../../datasets/supplemental/格式与异常/07-quote-newline.csv)
- [07-quote-newline.tsv](../../datasets/supplemental/格式与异常/07-quote-newline.tsv)
- [08-bad-unquoted.csv](../../datasets/supplemental/格式与异常/08-bad-unquoted.csv)
- [08-bad-unquoted.tsv](../../datasets/supplemental/格式与异常/08-bad-unquoted.tsv)
- [09-trailing-empty.csv](../../datasets/supplemental/格式与异常/09-trailing-empty.csv)
- [09-trailing-empty.tsv](../../datasets/supplemental/格式与异常/09-trailing-empty.tsv)
- [10-extra-value.csv](../../datasets/supplemental/格式与异常/10-extra-value.csv)
- [10-extra-value.tsv](../../datasets/supplemental/格式与异常/10-extra-value.tsv)
- [11-decimal-comma.csv](../../datasets/supplemental/格式与异常/11-decimal-comma.csv)
- [11-decimal-comma.tsv](../../datasets/supplemental/格式与异常/11-decimal-comma.tsv)
- [12-identifiers.csv](../../datasets/supplemental/格式与异常/12-identifiers.csv)
- [12-identifiers.tsv](../../datasets/supplemental/格式与异常/12-identifiers.tsv)
- [13-negative-percent.csv](../../datasets/supplemental/格式与异常/13-negative-percent.csv)
- [13-negative-percent.tsv](../../datasets/supplemental/格式与异常/13-negative-percent.tsv)
- [14-scientific.csv](../../datasets/supplemental/格式与异常/14-scientific.csv)
- [14-scientific.tsv](../../datasets/supplemental/格式与异常/14-scientific.tsv)
- [15-long-unicode.csv](../../datasets/supplemental/格式与异常/15-long-unicode.csv)
- [15-long-unicode.tsv](../../datasets/supplemental/格式与异常/15-long-unicode.tsv)
- [16-gbp.csv](../../datasets/supplemental/格式与异常/16-gbp.csv)
- [16-gbp.tsv](../../datasets/supplemental/格式与异常/16-gbp.tsv)
- [17-eur.csv](../../datasets/supplemental/格式与异常/17-eur.csv)
- [17-eur.tsv](../../datasets/supplemental/格式与异常/17-eur.tsv)
- [单列逗号歧义.tsv](../../datasets/supplemental/格式与异常/单列逗号歧义.tsv)
- [场景目录.json](../../datasets/supplemental/格式与异常/场景目录.json)
- [格式验收.xlsx](../../datasets/supplemental/格式与异常/格式验收.xlsx)

## 图表页面的小样例

- [area-sample.csv](../../datasets/supplemental/页面样例/area-sample.csv)
- [bar-region.csv](../../datasets/supplemental/页面样例/bar-region.csv)
- [bar-sample.csv](../../datasets/supplemental/页面样例/bar-sample.csv)
- [bell-sample.csv](../../datasets/supplemental/页面样例/bell-sample.csv)
- [boxplot-groups.csv](../../datasets/supplemental/页面样例/boxplot-groups.csv)
- [bubble-campaigns.csv](../../datasets/supplemental/页面样例/bubble-campaigns.csv)
- [csv-bom-quotes.csv](../../datasets/supplemental/页面样例/csv-bom-quotes.csv)
- [dot-groups-2.csv](../../datasets/supplemental/页面样例/dot-groups-2.csv)
- [dot-groups.csv](../../datasets/supplemental/页面样例/dot-groups.csv)
- [doughnut-sample.csv](../../datasets/supplemental/页面样例/doughnut-sample.csv)
- [excel-copy-tsv-2.txt](../../datasets/supplemental/页面样例/excel-copy-tsv-2.txt)
- [excel-copy-tsv.txt](../../datasets/supplemental/页面样例/excel-copy-tsv.txt)
- [frequency-channel-2.csv](../../datasets/supplemental/页面样例/frequency-channel-2.csv)
- [frequency-channel.csv](../../datasets/supplemental/页面样例/frequency-channel.csv)
- [funnel-sample.csv](../../datasets/supplemental/页面样例/funnel-sample.csv)
- [gantt-sample.csv](../../datasets/supplemental/页面样例/gantt-sample.csv)
- [grouped-bar-sample.csv](../../datasets/supplemental/页面样例/grouped-bar-sample.csv)
- [heatmap-long.csv](../../datasets/supplemental/页面样例/heatmap-long.csv)
- [heatmap-sample.csv](../../datasets/supplemental/页面样例/heatmap-sample.csv)
- [histogram-minutes-2.csv](../../datasets/supplemental/页面样例/histogram-minutes-2.csv)
- [histogram-minutes.csv](../../datasets/supplemental/页面样例/histogram-minutes.csv)
- [legacy-sales.xls](../../datasets/supplemental/页面样例/legacy-sales.xls)
- [line-orders-2.csv](../../datasets/supplemental/页面样例/line-orders-2.csv)
- [line-orders.csv](../../datasets/supplemental/页面样例/line-orders.csv)
- [map-sample.csv](../../datasets/supplemental/页面样例/map-sample.csv)
- [marketing-report.xlsx](../../datasets/supplemental/页面样例/marketing-report.xlsx)
- [org-sample.csv](../../datasets/supplemental/页面样例/org-sample.csv)
- [pareto-sample.csv](../../datasets/supplemental/页面样例/pareto-sample.csv)
- [paste-tsv.txt](../../datasets/supplemental/页面样例/paste-tsv.txt)
- [pie-channel.csv](../../datasets/supplemental/页面样例/pie-channel.csv)
- [pie-negative.csv](../../datasets/supplemental/页面样例/pie-negative.csv)
- [pie-sample.csv](../../datasets/supplemental/页面样例/pie-sample.csv)
- [polar-sample.csv](../../datasets/supplemental/页面样例/polar-sample.csv)
- [radar-products.csv](../../datasets/supplemental/页面样例/radar-products.csv)
- [report-with-blank-zero.csv](../../datasets/supplemental/页面样例/report-with-blank-zero.csv)
- [sankey-sample.csv](../../datasets/supplemental/页面样例/sankey-sample.csv)
- [scatter-edge.csv](../../datasets/supplemental/页面样例/scatter-edge.csv)
- [scatter-pairs.csv](../../datasets/supplemental/页面样例/scatter-pairs.csv)
- [scatter-sample.csv](../../datasets/supplemental/页面样例/scatter-sample.csv)
- [sheets-copy-tsv-2.txt](../../datasets/supplemental/页面样例/sheets-copy-tsv-2.txt)
- [sheets-copy-tsv.txt](../../datasets/supplemental/页面样例/sheets-copy-tsv.txt)
- [stacked-area-sample.csv](../../datasets/supplemental/页面样例/stacked-area-sample.csv)
- [stacked-bar-sample.csv](../../datasets/supplemental/页面样例/stacked-bar-sample.csv)
- [too-many-columns.csv](../../datasets/supplemental/页面样例/too-many-columns.csv)
- [treemap-sample.csv](../../datasets/supplemental/页面样例/treemap-sample.csv)
- [two-sheets.xlsx](../../datasets/supplemental/页面样例/two-sheets.xlsx)

## 有独立已知答案的小表

- [Bar.csv](../../datasets/supplemental/精确断言/Bar.csv)
- [Bar.tsv](../../datasets/supplemental/精确断言/Bar.tsv)
- [Dot.csv](../../datasets/supplemental/精确断言/Dot.csv)
- [Dot.tsv](../../datasets/supplemental/精确断言/Dot.tsv)
- [Frequency.csv](../../datasets/supplemental/精确断言/Frequency.csv)
- [Frequency.tsv](../../datasets/supplemental/精确断言/Frequency.tsv)
- [Histogram.csv](../../datasets/supplemental/精确断言/Histogram.csv)
- [Histogram.tsv](../../datasets/supplemental/精确断言/Histogram.tsv)
- [Line.csv](../../datasets/supplemental/精确断言/Line.csv)
- [Line.tsv](../../datasets/supplemental/精确断言/Line.tsv)
- [Pie.csv](../../datasets/supplemental/精确断言/Pie.csv)
- [Pie.tsv](../../datasets/supplemental/精确断言/Pie.tsv)
- [Scatter.csv](../../datasets/supplemental/精确断言/Scatter.csv)
- [Scatter.tsv](../../datasets/supplemental/精确断言/Scatter.tsv)
- [七图业务验收.xlsx](../../datasets/supplemental/精确断言/七图业务验收.xlsx)
- [期望结果.json](../../datasets/supplemental/精确断言/期望结果.json)

## 地区报表与工作簿示例

- [01-精确样本.csv](../../datasets/supplemental/区域月报/01-精确样本.csv)
- [02-区域月报-粘贴.tsv](../../datasets/supplemental/区域月报/02-区域月报-粘贴.tsv)
- [02-区域月报.csv](../../datasets/supplemental/区域月报/02-区域月报.csv)
- [02-区域月报.xlsx](../../datasets/supplemental/区域月报/02-区域月报.xlsx)
- [03-重复分类.csv](../../datasets/supplemental/区域月报/03-重复分类.csv)
- [预期结果.json](../../datasets/supplemental/区域月报/预期结果.json)

## 补充报表与粘贴示例

- [01-粘贴用文本/01-Sheets复制-周零售流水.txt](../../datasets/supplemental/既有业务场景/01-粘贴用文本/01-Sheets复制-周零售流水.txt)
- [01-粘贴用文本/02-Excel复制-SaaS月报.txt](../../datasets/supplemental/既有业务场景/01-粘贴用文本/02-Excel复制-SaaS月报.txt)
- [01-粘贴用文本/03-逗号文本-广告活动.csv](../../datasets/supplemental/既有业务场景/01-粘贴用文本/03-逗号文本-广告活动.csv)
- [02-CSV文件/bar-区域季度营收.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/bar-区域季度营收.csv)
- [02-CSV文件/dot-班级测验分数.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/dot-班级测验分数.csv)
- [02-CSV文件/frequency-客服工单主题.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/frequency-客服工单主题.csv)
- [02-CSV文件/histogram-会话时长分钟.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/histogram-会话时长分钟.csv)
- [02-CSV文件/line-近三年月订单.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/line-近三年月订单.csv)
- [02-CSV文件/pie-网站流量来源.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/pie-网站流量来源.csv)
- [02-CSV文件/scatter-广告花费与注册.csv](../../datasets/supplemental/既有业务场景/02-CSV文件/scatter-广告花费与注册.csv)
- [03-Excel工作簿/多表-店铺经营看板.xlsx](../../datasets/supplemental/既有业务场景/03-Excel工作簿/多表-店铺经营看板.xlsx)
- [03-Excel工作簿/多表-课程成绩与出勤.xlsx](../../datasets/supplemental/既有业务场景/03-Excel工作簿/多表-课程成绩与出勤.xlsx)

## 完整场景示例图

- [area.svg](../../datasets/supplemental/示例图/area.svg)
- [bar.svg](../../datasets/supplemental/示例图/bar.svg)
- [bell.svg](../../datasets/supplemental/示例图/bell.svg)
- [boxplot.svg](../../datasets/supplemental/示例图/boxplot.svg)
- [bubble.svg](../../datasets/supplemental/示例图/bubble.svg)
- [dot.svg](../../datasets/supplemental/示例图/dot.svg)
- [doughnut.svg](../../datasets/supplemental/示例图/doughnut.svg)
- [frequency.svg](../../datasets/supplemental/示例图/frequency.svg)
- [funnel.svg](../../datasets/supplemental/示例图/funnel.svg)
- [gantt.svg](../../datasets/supplemental/示例图/gantt.svg)
- [grouped-bar.svg](../../datasets/supplemental/示例图/grouped-bar.svg)
- [heatmap.svg](../../datasets/supplemental/示例图/heatmap.svg)
- [histogram.svg](../../datasets/supplemental/示例图/histogram.svg)
- [line.svg](../../datasets/supplemental/示例图/line.svg)
- [map.svg](../../datasets/supplemental/示例图/map.svg)
- [org.svg](../../datasets/supplemental/示例图/org.svg)
- [pareto.svg](../../datasets/supplemental/示例图/pareto.svg)
- [pie.svg](../../datasets/supplemental/示例图/pie.svg)
- [polar.svg](../../datasets/supplemental/示例图/polar.svg)
- [radar.svg](../../datasets/supplemental/示例图/radar.svg)
- [sankey.svg](../../datasets/supplemental/示例图/sankey.svg)
- [scatter.svg](../../datasets/supplemental/示例图/scatter.svg)
- [stacked-area.svg](../../datasets/supplemental/示例图/stacked-area.svg)
- [stacked-bar.svg](../../datasets/supplemental/示例图/stacked-bar.svg)
- [treemap.svg](../../datasets/supplemental/示例图/treemap.svg)

## 限内边界与故意超限输入

- [labels-1500x3.csv](../../datasets/supplemental/容量与性能/labels-1500x3.csv)
- [matrix-1000x50.csv](../../datasets/supplemental/容量与性能/matrix-1000x50.csv)
- [rows-10000.csv](../../datasets/supplemental/容量与性能/rows-10000.csv)
- [rows-100000.csv](../../datasets/supplemental/容量与性能/rows-100000.csv)
- [rows-200000.csv](../../datasets/supplemental/容量与性能/rows-200000.csv)
- [rows-30000.csv](../../datasets/supplemental/容量与性能/rows-30000.csv)
- [rows-50000.csv](../../datasets/supplemental/容量与性能/rows-50000.csv)
- [sales-2000x12.csv](../../datasets/supplemental/容量与性能/sales-2000x12.csv)
- [wide-1200x50.csv](../../datasets/supplemental/容量与性能/wide-1200x50.csv)
- [复杂规模目录.json](../../datasets/supplemental/容量与性能/复杂规模目录.json)
- [规模目录.json](../../datasets/supplemental/容量与性能/规模目录.json)
- [边界/cells-1961x26.csv](../../datasets/supplemental/容量与性能/边界/cells-1961x26.csv)
- [边界/cells-1999x25.csv](../../datasets/supplemental/容量与性能/边界/cells-1999x25.csv)
- [边界/cells-2000x25.csv](../../datasets/supplemental/容量与性能/边界/cells-2000x25.csv)
- [边界/cols-3x49.csv](../../datasets/supplemental/容量与性能/边界/cols-3x49.csv)
- [边界/cols-3x50.csv](../../datasets/supplemental/容量与性能/边界/cols-3x50.csv)
- [边界/cols-3x51.csv](../../datasets/supplemental/容量与性能/边界/cols-3x51.csv)
- [边界/rows-1999x3.csv](../../datasets/supplemental/容量与性能/边界/rows-1999x3.csv)
- [边界/rows-2000x3.csv](../../datasets/supplemental/容量与性能/边界/rows-2000x3.csv)
- [边界/rows-2001x3.csv](../../datasets/supplemental/容量与性能/边界/rows-2001x3.csv)

[全部图表数据](datasets.md)

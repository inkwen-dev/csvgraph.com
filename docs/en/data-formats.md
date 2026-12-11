# Data formats, mistakes and size limits

[简体中文](../zh-CN/data-formats.md)

## Download and copy

On GitHub open a CSV/TSV file and choose Download raw file, or Raw to copy the text. Download Excel files and select the named sheet. Copying spreadsheet cells uses tab-separated text; the file picker accepts CSV/XLSX/XLS, not TSV files.

## Numbers and CSV quoting

Use a consistent currency and unit per column. Currency symbols do not convert exchange rates. Parentheses can express accounting negatives; percentages represent fractions (12%=0.12). Mixed percentages and ordinary numbers need review, not an automatic assumption that 25 means 25%.

Commas inside names or thousands-formatted values belong inside quoted CSV cells. A quote inside a quoted cell is doubled. A newline can also belong to one quoted cell, so physical text lines are not the observation count. Malformed examples deliberately differ between CSV and corrected TSV/Excel; do not regenerate them all as identical inputs.

For comma-decimal numbers choose the explicit number-format mode. Do not guess a locale from a comma. Keep category codes such as 001 as text, preserve zero separately from blank, and inspect scientific notation before treating an identifier as a number.

## Dates and Excel cells

Prefer year-month-day dates. For slash dates explicitly choose month/day or day/month. Display formatting is different from interpreting source values. Excel numeric/date/percentage cells retain typed source values; display strings are not necessarily the stored values.

## Format exercises explained

| Example | What to check |
| --- | --- |
| USD currency and thousands [CSV](../../datasets/supplemental/格式与异常/01-usd.csv) / [TSV](../../datasets/supplemental/格式与异常/01-usd.tsv) | 1234.56 + 2345.44 = 3580; quote CSV cells containing commas. |
| Accounting negatives [CSV](../../datasets/supplemental/格式与异常/02-accounting.csv) / [TSV](../../datasets/supplemental/格式与异常/02-accounting.tsv) | Values -1234.5, -25.5, 0; total -1260. Use a chart that permits signed values. |
| Quoted names and numbers [CSV](../../datasets/supplemental/格式与异常/03-quoted-thousands.csv) / [TSV](../../datasets/supplemental/格式与异常/03-quoted-thousands.tsv) | SKU, A is one cell; values 1234.56 and 2345.44. The safe TSV quotes every cell. |
| Percentages as fractions [CSV](../../datasets/supplemental/格式与异常/04-percent.csv) / [TSV](../../datasets/supplemental/格式与异常/04-percent.tsv) | 12%,25%,0% represent 0.12,0.25,0; do not multiply twice. |
| Mixed percent and count [CSV](../../datasets/supplemental/格式与异常/05-mixed-units.csv) / [TSV](../../datasets/supplemental/格式与异常/05-mixed-units.tsv) | 12% and 25 are 0.12 and 25, not automatically 12% and 25%. |
| Zero versus blank [CSV](../../datasets/supplemental/格式与异常/06-zero-blank.csv) / [TSV](../../datasets/supplemental/格式与异常/06-zero-blank.tsv) | Zero remains 0; blank remains missing; another value is 2. |
| Quotes and embedded newline [CSV](../../datasets/supplemental/格式与异常/07-quote-newline.csv) / [TSV](../../datasets/supplemental/格式与异常/07-quote-newline.tsv) | Three observations with values 10,20,30; physical line count is not row count. |
| Broken unquoted CSV [CSV](../../datasets/supplemental/格式与异常/08-bad-unquoted.csv) / [TSV](../../datasets/supplemental/格式与异常/08-bad-unquoted.tsv) | CSV must reject extra columns. TSV/workbook are the corrected two-column version. |
| Trailing empty fields [CSV](../../datasets/supplemental/格式与异常/09-trailing-empty.csv) / [TSV](../../datasets/supplemental/格式与异常/09-trailing-empty.tsv) | Extra trailing empty fields do not create extra business columns; values 12,13. |
| Unexpected non-empty field [CSV](../../datasets/supplemental/格式与异常/10-extra-value.csv) / [TSV](../../datasets/supplemental/格式与异常/10-extra-value.tsv) | CSV rejects the unexpected 99; corrected TSV/workbook keep 12 and 13. |
| Explicit decimal comma [CSV](../../datasets/supplemental/格式与异常/11-decimal-comma.csv) / [TSV](../../datasets/supplemental/格式与异常/11-decimal-comma.tsv) | Choose comma-decimal interpretation: 1,25 and 2,50 become 1.25 and 2.5. |
| Leading-zero labels [CSV](../../datasets/supplemental/格式与异常/12-identifiers.csv) / [TSV](../../datasets/supplemental/格式与异常/12-identifiers.tsv) | 001 and 002 remain category names; values 10 and 20. |
| Signed percentages [CSV](../../datasets/supplemental/格式与异常/13-negative-percent.csv) / [TSV](../../datasets/supplemental/格式与异常/13-negative-percent.tsv) | -12.5% and 0.5% become -0.125 and 0.005; not valid pie shares. |
| Scientific notation [CSV](../../datasets/supplemental/格式与异常/14-scientific.csv) / [TSV](../../datasets/supplemental/格式与异常/14-scientific.tsv) | 1e3=1000, 2.5e-2=0.025; do not convert category identifiers blindly. |
| Long multilingual labels [CSV](../../datasets/supplemental/格式与异常/15-long-unicode.csv) / [TSV](../../datasets/supplemental/格式与异常/15-long-unicode.tsv) | Labels must remain attached to values 10 and 20 in preview/export. |
| GBP currency [CSV](../../datasets/supplemental/格式与异常/16-gbp.csv) / [TSV](../../datasets/supplemental/格式与异常/16-gbp.tsv) | Amounts parse as 1234.56 and 2345.44, keeping one currency. |
| EUR currency [CSV](../../datasets/supplemental/格式与异常/17-eur.csv) / [TSV](../../datasets/supplemental/格式与异常/17-eur.tsv) | Amounts parse as 1234.56 and 2345.44; no currency conversion occurs. |

The workbook adds typed numeric, currency, percentage and date cells. Select sheet 16-typed-source or 17-regional-formats to compare stored values with display formats. Their purpose differs from deliberately malformed CSV.

## Capacity exercises

General limits are 5 MiB, 2000 data rows, 50 columns and 50000 cells; individual chart types can be tighter. Gantt accepts at most 80 tasks; organization charts at most 80 people, 15 leaves and 16 levels. Large rejection files demonstrate a warning and recovery, not support for that size. Do not upload private data for experimentation.


## Currency, percentage, quoting and locale examples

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

## Small examples used by chart pages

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

## Small tables with independently known results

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

## Regional reports and typed workbook examples

- [01-精确样本.csv](../../datasets/supplemental/区域月报/01-精确样本.csv)
- [02-区域月报-粘贴.tsv](../../datasets/supplemental/区域月报/02-区域月报-粘贴.tsv)
- [02-区域月报.csv](../../datasets/supplemental/区域月报/02-区域月报.csv)
- [02-区域月报.xlsx](../../datasets/supplemental/区域月报/02-区域月报.xlsx)
- [03-重复分类.csv](../../datasets/supplemental/区域月报/03-重复分类.csv)
- [预期结果.json](../../datasets/supplemental/区域月报/预期结果.json)

## Additional report and paste examples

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

## Full scenario result illustrations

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

## Accepted boundaries and deliberately rejected inputs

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

[All chart datasets](datasets.md)

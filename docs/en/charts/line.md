# Line charts

[简体中文](../../zh-CN/charts/line.md)

## What to use it for

Compare online and store orders month by month. A line helps you see direction, turning points and the gap between two measurements.

## Read the input

Each row is one month. Month supplies the order of labels. Online orders and Store orders are both order counts; each column becomes a separate line.

<!-- data:table:monthly-orders:start -->
| Month | Online orders | Store orders |
| --- | --- | --- |
| Jan | 120 | 95 |
| Feb | 145 | 110 |
| Mar | 132 | 125 |
| Apr | 170 | 118 |
| May | 158 | 140 |
| Jun | 190 | 152 |
<!-- data:table:monthly-orders:end -->

[CSV file](../../../datasets/quick-start/monthly-orders.csv)

## Make the chart

1. [Open the editor](https://csvgraph.com/line-graph-generator/).

2. Copy the table including its headers, then paste it into the large data box. Or open the CSV file.

3. Choose Month for the category and both order columns for values. Six months and two lines should appear. In June online orders are 190 and store orders are 152. Online orders fall from 145 in February to 132 in March, so an overall rise does not mean every month rises.

![Line charts](../../../examples/guides/line.png)

## How the chart treats your data

Points are connected in input order. The editor does not automatically sort dates or add the lines together. Date formatting changes labels; it does not put an unsorted table in chronological order. Missing measurements create gaps rather than becoming measured zeros.

## Useful settings

Use **Line width** and point size to keep lines readable. **Smooth** changes appearance; **Stepped** represents step changes and takes precedence over smoothing. A trend or reference line is calculated, not an extra observation. Choose clear axis titles and explain any separate left/right axes. Display formatting and decimal places do not change source values.

## When another chart is better

Choose an area chart to emphasize magnitude. Choose stacked area only when the series form a meaningful total and you want its composition over time. Use scatter for unordered paired measurements; do not connect unrelated objects in row order.

## More practice

The advanced monthly workbook contains Orders and Revenue, which have different units. Select Orders alone or draw separate charts. The missing-data exercise distinguishes gaps from zero and deliberately unsorted dates.

[All practice datasets](../datasets.md) | [Export and check](../settings.md)

[All available controls and current defaults](../controls/line.md)

# Bar charts

[简体中文](../../zh-CN/charts/bar.md)

## What to use it for

Compare orders across regions, or compare budget and spending for each department. The length of each bar represents a value you already have.

## Read the input

Each row is one region. Region names identify the bars; Orders is the number of orders. With several numeric columns, each column becomes a colored set of bars (a series).

<!-- data:table:regional-orders:start -->
| Region | Orders |
| --- | --- |
| North | 120 |
| South | 160 |
| East | 95 |
| West | 140 |
<!-- data:table:regional-orders:end -->

[CSV file](../../../datasets/quick-start/regional-orders.csv)

## Make the chart

1. [Open the editor](https://csvgraph.com/bar-chart-generator/).

2. Copy the table including its headers, then paste it into the large data box. Or open the CSV file.

3. In **Data Source**, choose Region as the category column and Orders as the value. Keep **First row has headers** enabled. Four bars should appear. South has 160 orders, North 120, West 140 and East 95. South is highest; East is lowest.

![Bar charts](../../../examples/guides/bar.png)

## How the chart treats your data

A bar chart uses your supplied values; it does not count how often a raw response appears. Duplicate category names remain separate unless you explicitly choose a supported aggregation. Do not silently merge them.

## Useful settings

Use **Orientation → Horizontal** for long names. Keep **Start at zero** enabled when comparing lengths. Change **Sort** to order whole categories. With two value columns, use grouped bars to compare them and stacked bars only when they are meaningful parts of one total. Add units with the axis title; colors and display names do not change the values.

## When another chart is better

Use a frequency chart to count repeated raw text responses. Use a line chart for ordered change. Budget and Actual use one currency unit; Orders and Revenue do not. Show unlike units separately or use clearly explained independent axes.

## More practice

Start with four categories here. Continue with the budget case for multiple series, long labels and differences. In the regional report, counts and revenue must not be interpreted as the same measurement.

[All practice datasets](../datasets.md) | [Export and check](../settings.md)

[All available controls and current defaults](../controls/bar.md)

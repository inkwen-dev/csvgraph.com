# Polar area charts

[简体中文](../../zh-CN/charts/polar.md)

## When to use it

Show categories around a circle with equal angles and varying radii.

## What each row means

A category and non-negative numeric value per row.

## Try the table

<!-- data:table:polar:start -->
| Season | Value |
| --- | --- |
| Spring | 40 |
| Summer | 70 |
| Autumn | 55 |
| Winter | 30 |
<!-- data:table:polar:end -->

[CSV](../../../datasets/quick-start/polar.csv) | [CSVGraph](https://csvgraph.com/polar-chart-generator/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Polar area charts](../../../examples/guides/polar.png)

## How the chart treats it

In this editor radius grows linearly with value, so sector area grows with radius squared. It is not area-proportional encoding and is not a pie share. Percentage labels use the sum of valid values without changing radius.

## Useful controls

Choose labels and values; adjust start angle, opacity, radial bounds and scale labels. Exact values should be read from labels or hover, not estimated from area.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use pie for parts of a whole or bars for accurate magnitude comparisons. Seasonal labels do not require a polar chart.

## More examples

[Browse every scenario for this chart](../datasets.md#polar)

[All available controls and current defaults](../controls/polar.md)

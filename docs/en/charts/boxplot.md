# Box plots

[简体中文](../../zh-CN/charts/boxplot.md)

## When to use it

Compare typical values, spread and outliers across groups.

## What each row means

Raw mode takes group and numeric observation columns. Summary mode takes Group, Min, Q1, Median, Q3 and Max; choose the mode explicitly.

## Try the table

<!-- data:table:boxplot:start -->
| Group | Value |
| --- | --- |
| Class A | 8 |
| Class A | 12 |
| Class A | 16 |
| Class A | 20 |
| Class A | 25 |
| Class B | 12 |
| Class B | 17 |
| Class B | 21 |
| Class B | 25 |
| Class B | 30 |
| Class C | 10 |
| Class C | 15 |
| Class C | 20 |
| Class C | 24 |
| Class C | 29 |
<!-- data:table:boxplot:end -->

[CSV](../../../datasets/quick-start/boxplot.csv) | [CSVGraph](https://csvgraph.com/box-plot-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Box plots](../../../examples/guides/boxplot.png)

## How the chart treats it

Raw mode calculates quartiles and whiskers under the selected quartile rule. Summary mode displays supplied ordered five-number summaries and cannot recover individual observations. Small samples can differ between quartile methods.

## Useful controls

Choose raw or summary input, map the appropriate columns and select the quartile method for raw observations. Inspect outlier points; adjust boxes and labels without changing the measured data.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Five numbers must be ordered. A box does not establish normality or show the full distribution. Use histogram for shape and dot plot for individual observations.

## More examples

[Browse every scenario for this chart](../datasets.md#boxplot)

[All available controls and current defaults](../controls/boxplot.md)

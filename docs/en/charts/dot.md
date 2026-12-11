# Dot plots

[简体中文](../../zh-CN/charts/dot.md)

## When to use it

See every observation, repeated values and gaps in a small dataset.

## What each row means

One numeric observation per row and an optional group column. Repeated values remain separate rows.

## Try the table

<!-- data:table:dot:start -->
| Group | Value |
| --- | --- |
| Red | 2 |
| Red | 2 |
| Red | 2 |
| Red | 4 |
| Red | 4 |
| Blue | 2 |
| Blue | 2 |
| Blue | 3 |
| Blue | 3 |
| Blue | 3 |
| Blue | 5 |
| Blue | 5 |
<!-- data:table:dot:end -->

[CSV](../../../datasets/quick-start/dot.csv) | [CSVGraph](https://csvgraph.com/dot-plot-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Dot plots](../../../examples/guides/dot.png)

## How the chart treats it

Each observation becomes one dot; equal values stack. This is a stacked-observation dot plot, not a category mean shown as a lollipop. Negative values and decimals retain their identity.

## Useful controls

Select the value and optional group. Turn grouping off only when combining the groups is meaningful. Adjust point size, spacing and precision, then count dots against known observations.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use histogram for larger continuous distributions, box plot for median/spread, and retain outliers rather than deleting them to improve appearance.

## More examples

[Browse every scenario for this chart](../datasets.md#dot)

[All available controls and current defaults](../controls/dot.md)

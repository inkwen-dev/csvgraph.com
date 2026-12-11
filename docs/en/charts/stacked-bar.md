# Stacked bars

[简体中文](../../zh-CN/charts/stacked-bar.md)

## When to use it

Compare category totals and see the contribution of each channel.

## What each row means

One category and multiple numeric columns measured in the same unit. Adding them must have a business meaning.

## Try the table

<!-- data:table:stacked-bar:start -->
| Month | Online | Store | Wholesale |
| --- | --- | --- | --- |
| Jan | 20 | 10 | 8 |
| Feb | 30 | 15 | 9 |
| Mar | 24 | 18 | 12 |
| Apr | 38 | 14 | 10 |
| May | 44 | 20 | 16 |
| Jun | 52 | 23 | 18 |
<!-- data:table:stacked-bar:end -->

[CSV](../../../datasets/quick-start/stacked-bar.csv) | [CSVGraph](https://csvgraph.com/stacked-bar-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Stacked bars](../../../examples/guides/stacked-bar.png)

## How the chart treats it

Absolute mode stacks positives and negatives separately around zero. The net sum differs from positive or negative stack height. Missing values remain missing; a partial sum is a Known total, not a complete total. Percentage mode needs non-negative values and a positive complete total. Zero-total categories remain gaps.

## Useful controls

Choose Absolute or 100%, then check series order, totals and label formatting. Repeated categories can be explicitly summed; a missing source value must not silently become zero during aggregation.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use grouped bars for exact comparisons of interior segments. Do not add counts and prices. Do not read a negative net result as the height of a single stack.

## More examples

### Totals and percentages

North has Online 30 and Store 20: total 50, shares 60%/40%. South has 40 and 15: total 55, shares about 72.727%/27.273%. Percentages use original numbers, not rounded display labels.

Absolute mode accumulates positives and negatives separately. Distinguish positive total, negative total and net amount. With a missing component, the sum is only a Known total; percentage mode cannot present the known part as a complete 100%. Explicit duplicate summation must preserve missing components. If percentage mode is invalid, correct the input or choose a different mode rather than silently switching the displayed meaning.

[Browse every scenario for this chart](../datasets.md#stacked-bar)

[All available controls and current defaults](../controls/stacked-bar.md)

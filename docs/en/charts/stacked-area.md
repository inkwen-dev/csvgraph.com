# Stacked area charts

[简体中文](../../zh-CN/charts/stacked-area.md)

## When to use it

Show a changing total and the contribution of each component over time.

## What each row means

One ordered X column and at least two same-unit non-negative series. Category mode preserves row order and equal spacing. Time/Number mode uses actual spacing.

## Try the table

<!-- data:table:stacked-area:start -->
| Month | Online | Store |
| --- | --- | --- |
| Jan | 20 | 10 |
| Feb | 30 | 15 |
| Mar | 24 | 18 |
<!-- data:table:stacked-area:end -->

[CSV](../../../datasets/quick-start/stacked-area.csv) | [CSVGraph](https://csvgraph.com/stacked-area-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Stacked area charts](../../../examples/guides/stacked-area.png)

## How the chart treats it

Layer thickness is a series value; the top boundary is the total. Gap policy breaks all cumulative layers when a selected value is missing. Explicit Zero policy fills missing values with a warning. Continuous X must be unique and increasing or explicitly sorted/aggregated.

## Useful controls

Choose Category, Time or Number deliberately. Use Absolute for quantities or 100% for composition at positive complete totals. Reordering series changes layer position, not the amount.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Negative parts are rejected. Repeated continuous X needs Sum or Category, not silent merging. A zero total is not a meaningful 100% composition. Use lines to compare exact series trends.

## More examples

### Time, duplicate X and missing components

Time requires unambiguous dates, timezone-qualified timestamps or real Excel dates; Number requires finite numbers. Continuous X must be unique and increasing, with Sort by X available as an explicit choice. For duplicates use Sum or Category instead of silent vertical jumps. In Sum, any missing source component leaves that aggregated component missing. Date display formatting is separate from sorting.

Online values 20/30/24 and Store values 10/15/18 produce top boundaries 30/45/42. Percentage mode normalizes only complete rows with positive totals; an all-zero row remains a gap with No positive total. Series reordering changes neither values nor stable colors. Smoothing, steps, extra trends, independent right axes and log scales are not used here because they can distort the meaning of additive layers.

[Browse every scenario for this chart](../datasets.md#stacked-area)

[All available controls and current defaults](../controls/stacked-area.md)

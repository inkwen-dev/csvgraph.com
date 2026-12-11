# Funnel charts

[简体中文](../../zh-CN/charts/funnel.md)

## When to use it

Inspect how many people remain at successive process stages.

## What each row means

One stage and non-negative value per row, in process order and with the same population/time scope.

## Try the table

<!-- data:table:funnel:start -->
| Stage | People |
| --- | --- |
| Visited | 1000 |
| Viewed product | 720 |
| Added to cart | 410 |
| Checkout | 240 |
| Purchased | 180 |
<!-- data:table:funnel:end -->

[CSV](../../../datasets/quick-start/funnel.csv) | [CSVGraph](https://csvgraph.com/funnel-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Funnel charts](../../../examples/guides/funnel.png)

## How the chart treats it

Stages retain input order rather than sorting by value. Normal widths use original values. Logarithmic Graph uses log(1+value); hover retains real values and percentages refer to the first stage.

## Useful controls

Choose stage/value, then labels at Center or Right. Inspect a log transformation explicitly: apparent width is no longer proportional to the count.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use Sankey for branching flows. Stage totals do not identify individual paths, and a rising stage may reflect a different population rather than conversion improvement.

## More examples

[Browse every scenario for this chart](../datasets.md#funnel)

[All available controls and current defaults](../controls/funnel.md)

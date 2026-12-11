# Doughnut charts

[简体中文](../../zh-CN/charts/doughnut.md)

## When to use it

Show parts of one whole while leaving room for a total in the center.

## What each row means

A label and non-negative amount per row. At least one amount must be positive.

## Try the table

<!-- data:table:doughnut:start -->
| Channel | Visits |
| --- | --- |
| Search | 50 |
| Direct | 30 |
| Email | 12 |
| Social | 8 |
<!-- data:table:doughnut:end -->

[CSV](../../../datasets/quick-start/doughnut.csv) | [CSVGraph](https://csvgraph.com/donut-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Doughnut charts](../../../examples/guides/doughnut.png)

## How the chart treats it

Slices show shares of the valid total. Repeated labels remain separate slices: combine them before importing if they are the same part. Zero has no visible area.

## Useful controls

Choose Label and Value, then adjust inner radius, total, value labels, percentage labels and legend. The center total is a display option, not another data row.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use a pie for the same relationship without a center opening. Many close shares are easier to compare as bars. Negative or all-zero input needs correction.

## More examples

[Browse every scenario for this chart](../datasets.md#doughnut)

[All available controls and current defaults](../controls/doughnut.md)

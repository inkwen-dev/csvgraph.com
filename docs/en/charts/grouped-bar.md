# Grouped bars

[简体中文](../../zh-CN/charts/grouped-bar.md)

## When to use it

Compare last year and this year within each region.

## What each row means

One category column and two or more comparable numeric columns. A single numeric column also works in the shared bar editor.

## Try the table

<!-- data:table:grouped-bar:start -->
| Region | 2025 orders | 2026 orders |
| --- | --- | --- |
| North | 120 | 150 |
| South | 160 | 145 |
| East | 95 | 125 |
| West | 140 | 170 |
<!-- data:table:grouped-bar:end -->

[CSV](../../../datasets/quick-start/grouped-bar.csv) | [CSVGraph](https://csvgraph.com/grouped-bar-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Grouped bars](../../../examples/guides/grouped-bar.png)

## How the chart treats it

Each category has a fixed position for every selected series. A missing value leaves its slot rather than shifting the next bar. Zero remains a real value. Duplicate categories stay as separate rows unless you explicitly select Sum.

## Useful controls

Select the category and the value columns in Data Source. Use grouped presentation, a zero baseline and readable orientation. Series order determines the side-by-side order. Labels, spacing and colors change appearance, not values.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Stack only when the values are parts of one total. Different units need separate charts or explicitly explained axes. This page and ordinary Bar use the same editor, not different calculations.

## More examples

[Browse every scenario for this chart](../datasets.md#grouped-bar)

[All available controls and current defaults](../controls/grouped-bar.md)

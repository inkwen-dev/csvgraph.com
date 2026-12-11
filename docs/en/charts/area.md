# Area charts

[简体中文](../../zh-CN/charts/area.md)

## When to use it

Emphasize the magnitude of a measure over ordered time points.

## What each row means

Ordered labels and one or more numeric series. Keep rows in the intended time order.

## Try the table

<!-- data:table:area:start -->
| Month | Online | Retail |
| --- | --- | --- |
| Jan | 25 | 15 |
| Feb | 38 | 22 |
| Mar | 34 | 20 |
| Apr | 52 | 31 |
| May | 65 | 40 |
<!-- data:table:area:end -->

[CSV](../../../datasets/quick-start/area.csv) | [CSVGraph](https://csvgraph.com/area-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Area charts](../../../examples/guides/area.png)

## How the chart treats it

Fill runs between each line and its baseline. Ordinary overlapping areas are not added together. Missing values create gaps; negative values remain negative. Dates are not automatically sorted.

## Useful controls

Adjust fill opacity so overlaps remain visible. Smooth controls curve appearance; Stepped takes precedence. Per-series settings can inherit or override the global choice. Colors and number formatting do not alter observations.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use lines for precise turning points. Use stacked area only for meaningful parts of a total; never read overlap height as a total.

## More examples

[Browse every scenario for this chart](../datasets.md#area)

[All available controls and current defaults](../controls/area.md)

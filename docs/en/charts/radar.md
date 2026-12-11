# Radar charts

[简体中文](../../zh-CN/charts/radar.md)

## When to use it

Compare a few products across shared rating dimensions.

## What each row means

One row per shared metric and one numeric column per compared object. Use comparable scales and explain normalization.

## Try the table

<!-- data:table:radar:start -->
| Metric | Product A | Product B |
| --- | --- | --- |
| Quality | 85 | 72 |
| Speed | 74 | 90 |
| Support | 92 | 70 |
| Value | 80 | 88 |
| Ease of use | 88 | 82 |
<!-- data:table:radar:end -->

[CSV](../../../datasets/quick-start/radar.csv) | [CSVGraph](https://csvgraph.com/radar-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Radar charts](../../../examples/guides/radar.png)

## How the chart treats it

Values appear on radial axes and connect into a profile. Shape depends on dimension order; polygon area is not an overall score. Missing, duplicate dimensions or invalid negative ratings need correction.

## Useful controls

Select metric and object columns, set valid radial min/max and readable dimension labels, then line/fill/points. Keep the same scale for all objects. Percentage display has its own series denominator.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use grouped bars for exact comparisons. Do not add price, time and satisfaction directly on an unexplained common scale.

## More examples

[Browse every scenario for this chart](../datasets.md#radar)

[All available controls and current defaults](../controls/radar.md)

# Bubble charts

[简体中文](../../zh-CN/charts/bubble.md)

## When to use it

Compare campaign spend, signups and customers at the same time.

## What each row means

Numeric X, numeric Y and a third non-negative size value on each row; an optional label identifies the observation.

## Try the table

<!-- data:table:bubble:start -->
| Spend | Signups | Customers | Campaign |
| --- | --- | --- | --- |
| 1200 | 42 | 10 | Search |
| 2500 | 76 | 25 | Email |
| 4200 | 110 | 45 | Social |
| 6500 | 150 | 70 | Partners |
<!-- data:table:bubble:end -->

[CSV](../../../datasets/quick-start/bubble.csv) | [CSVGraph](https://csvgraph.com/bubble-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Bubble charts](../../../examples/guides/bubble.png)

## How the chart treats it

X/Y locate a point; bubble size encodes the third quantity. Screen radius is not the raw value itself. Missing coordinates or invalid sizes cannot form a visible bubble; negative X/Y can be valid.

## Useful controls

Check X, Y, size and label selections. Adjust opacity and size to inspect overlaps, and label axes with their separate units. Multiple outcomes must stay attached to the same row.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use scatter when only two measurements matter. Do not compare apparent circle area as a precise numeric ratio without checking labels. A zero size may be invisible.

## More examples

[Browse every scenario for this chart](../datasets.md#bubble)

[All available controls and current defaults](../controls/bubble.md)

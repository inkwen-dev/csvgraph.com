# Treemaps

[简体中文](../../zh-CN/charts/treemap.md)

## When to use it

Compare department budgets and the teams within each department.

## What each row means

A leaf label and positive value with an optional parent column selected as Secondary X-Axis.

## Try the table

<!-- data:table:treemap:start -->
| Department | Team | Budget |
| --- | --- | --- |
| Product | Design | 42 |
| Product | Engineering | 68 |
| Operations | Support | 28 |
| Operations | Success | 22 |
| Sales | Sales | 40 |
<!-- data:table:treemap:end -->

[CSV](../../../datasets/quick-start/treemap.csv) | [CSVGraph](https://csvgraph.com/treemap-generator/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Treemaps](../../../examples/guides/treemap.png)

## How the chart treats it

Rectangle area encodes amount. Duplicate parent/leaf pairs are summed, and parents equal the sum of children rather than being counted again. Zero contributes no visible area.

## Useful controls

Check parent, leaf and value columns, then labels, font and colors. Distinct parents can contain equally named leaves without becoming one path.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Use an org chart for reporting lines, not budget size. A flat small whole may be easier to show as pie or bars. Negative areas are invalid.

## More examples

[Browse every scenario for this chart](../datasets.md#treemap)

[All available controls and current defaults](../controls/treemap.md)

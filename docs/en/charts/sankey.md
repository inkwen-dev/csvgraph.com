# Sankey diagrams

[简体中文](../../zh-CN/charts/sankey.md)

## When to use it

Show quantities moving between sources, destinations and intermediate stages.

## What each row means

Source, Target and non-negative Flow per row. Each row is an aggregated connection, not a full person journey.

## Try the table

<!-- data:table:sankey:start -->
| Source | Target | Flow |
| --- | --- | --- |
| Search | Product | 60 |
| Social | Product | 40 |
| Product | Cart | 70 |
| Product | Exit | 30 |
| Cart | Purchase | 50 |
| Cart | Exit | 20 |
<!-- data:table:sankey:end -->

[CSV](../../../datasets/quick-start/sankey.csv) | [CSVGraph](https://csvgraph.com/sankey-diagram-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Sankey diagrams](../../../examples/guides/sankey.png)

## How the chart treats it

Same-name nodes merge and repeated links sum. Zero links are omitted. Connections must form a directed acyclic graph; remove loops or give repeated stages distinct names. Unequal in/out totals are allowed and not automatically balanced.

## Useful controls

Select source, target and flow; adjust node labels, width, spacing and colors. Display aliases change text, not node identity or quantities.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Do not sum flows across stages as unique people. The small example totals 270 link-units but starts with 100 visits and ends with 50 purchases. Use funnel for unbranched stage totals.

## More examples

[Browse every scenario for this chart](../datasets.md#sankey)

[All available controls and current defaults](../controls/sankey.md)

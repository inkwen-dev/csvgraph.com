# Pareto charts

[简体中文](../../zh-CN/charts/pareto.md)

## When to use it

Find which causes contribute most to a non-negative total.

## What each row means

A cause label and same-unit non-negative value per row. Total must be positive.

## Try the table

<!-- data:table:pareto:start -->
| Cause | Count |
| --- | --- |
| Disconnect | 60 |
| Latency | 30 |
| Other | 10 |
<!-- data:table:pareto:end -->

[CSV](../../../datasets/quick-start/pareto.csv) | [CSVGraph](https://csvgraph.com/pareto-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Pareto charts](../../../examples/guides/pareto.png)

## How the chart treats it

Repeated causes are combined, values sorted descending, and cumulative percentages calculated. Equal values keep stable first-seen order. Zero stays last; negative values require correction. 60/30/10 yields 60%,90%,100%.

## Useful controls

Read quantities on the left axis and cumulative percentage on the right. Toggle cumulative line and threshold as needed; do not input a second cumulative series. Formatting units must not turn percentages into quantities.

[Common settings and export](../settings.md)

## Mistakes and alternatives

A Pareto chart does not guarantee an 80/20 pattern. Use sorted bars when you do not need cumulative contribution. All-zero totals cannot define percentages.

## More examples

[Browse every scenario for this chart](../datasets.md#pareto)

[All available controls and current defaults](../controls/pareto.md)

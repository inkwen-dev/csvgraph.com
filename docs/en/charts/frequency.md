# Frequency charts

[简体中文](../../zh-CN/charts/frequency.md)

## When to use it

Count how often survey answers or support topics occur.

## What each row means

One raw response per row in the selected column. Keep repeated answers; do not supply a Count column as though it were raw observations.

## Try the table

<!-- data:table:frequency:start -->
| Channel |
| --- |
| Email |
| Search |
| Email |
| Referral |
| Search |
| Email |
<!-- data:table:frequency:end -->

[CSV](../../../datasets/quick-start/frequency.csv) | [CSVGraph](https://csvgraph.com/frequency-chart-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Frequency charts](../../../examples/guides/frequency.png)

## How the chart treats it

Leading/trailing whitespace is trimmed, blanks skipped, and exact text labels counted. Different case can remain different labels. Email, Search, Email gives Email=2, Search=1.

## Useful controls

Choose the response column, then sort categories or use horizontal bars for long labels. Counts are integers. Styling never deduplicates the original observations.

[Common settings and export](../settings.md)

## Mistakes and alternatives

If your table already contains Category and Count, use a bar chart. For continuous raw measurements grouped into intervals, use a histogram.

## More examples

[Browse every scenario for this chart](../datasets.md#frequency)

[All available controls and current defaults](../controls/frequency.md)

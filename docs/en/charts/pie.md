# Pie charts

[简体中文](../../zh-CN/charts/pie.md)

## What to use it for

Show how website visits are split among traffic sources. All slices must be parts of the same total.

## Read the input

Each row is a source. Channel names the slice and Visits supplies its count. You may enter counts; you do not need to calculate percentages first.

<!-- data:table:traffic-share:start -->
| Channel | Visits |
| --- | --- |
| Search | 50 |
| Direct | 30 |
| Referral | 20 |
<!-- data:table:traffic-share:end -->

[CSV file](../../../datasets/quick-start/traffic-share.csv)

## Make the chart

1. [Open the editor](https://csvgraph.com/pie-chart-generator/).

2. Copy the table including its headers, then paste it into the large data box. Or open the CSV file.

3. Choose Channel as the label and Visits as the value. The total is 100: Search is 50%, Direct 30% and Referral 20%. Look at the legend or hover to match a color to its source.

![Pie charts](../../../examples/guides/pie.png)

## How the chart treats your data

The chart divides each positive value by the total and represents its share with an angle. A zero has no positive slice. Negative values do not define ordinary shares. Do not add a Total row alongside its components.

## Useful settings

Use **Show value labels** to display numbers and the percentage setting when appropriate. **Start angle** changes orientation, not the share. Slice spacing and explode effects separate shapes, not quantities. Hover effects are interactive and are not evidence of what appears in a static export.

## When another chart is better

A doughnut chart expresses the same parts-to-whole relationship and leaves room in the center. Use bars when many categories or very close shares need precise comparison.

## More practice

Try the advanced traffic workbook: Search is 500 out of 1000 and Unused is zero. The tiny-slices example has a 99% main segment; inspect small positive slices carefully instead of assuming they are zero.

[All practice datasets](../datasets.md) | [Export and check](../settings.md)

[All available controls and current defaults](../controls/pie.md)

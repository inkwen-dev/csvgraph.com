# Scatter plots

[简体中文](../../zh-CN/charts/scatter.md)

## What to use it for

Explore whether study hours and scores tend to increase together. Each dot represents the same student's paired measurements.

## Read the input

Hours is the numeric X position; Score is the numeric Y position. Both values on a row must belong to the same observation. A label column is optional.

<!-- data:table:study-scores:start -->
| Hours | Score |
| --- | --- |
| 1 | 42 |
| 1.5 | 45 |
| 2 | 50 |
| 2.5 | 53 |
| 3 | 58 |
| 3.5 | 61 |
| 4 | 66 |
<!-- data:table:study-scores:end -->

[CSV file](../../../datasets/quick-start/study-scores.csv)

## Make the chart

1. [Open the editor](https://csvgraph.com/scatter-plot-generator/).

2. Copy the table including its headers, then paste it into the large data box. Or open the CSV file.

3. Choose Hours for X and Score for Y. Seven points should appear, including (1,42) and (4,66). Points are not connected in row order. The upward pattern describes this example, not a causal experiment.

![Scatter plots](../../../examples/guides/scatter.png)

## How the chart treats your data

Every valid numeric pair becomes one point. A missing coordinate means that pair cannot be placed; negative coordinates and zero can be valid. A label must stay attached to its own observation when data is reordered.

## Useful settings

Use point size and opacity to reveal overlaps. Set numeric X and Y ranges deliberately. A fitted trend uses real numeric X values; changing row order must not change the relationship. Include measurement units in axis titles.

## When another chart is better

Use a bubble chart if a third quantity should control size. Use a line chart for ordered change through time. A relationship between study hours and score does not prove that extra study alone caused the score.

## More practice

The calibration exercise has 21 points satisfying Y=2X+3, including X=0,Y=3. The lab exercise includes negative coordinates, missing responses and sample names.

[All practice datasets](../datasets.md) | [Export and check](../settings.md)

[All available controls and current defaults](../controls/scatter.md)

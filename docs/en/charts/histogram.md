# Histograms

[简体中文](../../zh-CN/charts/histogram.md)

## What to use it for

Find where waiting times cluster. A histogram groups raw measurements into numeric intervals, then counts the observations in each interval.

## Read the input

Each row is one waiting time in minutes. Supply raw measurements, not a pre-counted table of intervals and people.

<!-- data:table:waiting-times:start -->
| Minutes |
| --- |
| 12 |
| 14 |
| 15 |
| 15 |
| 16 |
| 17 |
| 18 |
| 19 |
| 20 |
| 22 |
| 24 |
| 25 |
<!-- data:table:waiting-times:end -->

[CSV file](../../../datasets/quick-start/waiting-times.csv)

## Make the chart

1. [Open the editor](https://csvgraph.com/histogram-maker/).

2. Copy the table including its headers, then paste it into the large data box. Or open the CSV file.

3. Choose Minutes as the value column. Twelve observations should be counted. The shortest is 12 minutes and the longest 25. The sum of all bar counts must be 12, regardless of the chosen bin count.

![Histograms](../../../examples/guides/histogram.png)

## How the chart treats your data

Bins are continuous intervals. The number of bins changes the visible distribution, so do not infer a precise pattern from one arbitrary bin choice. Boundary values must be counted once, including the maximum in the last interval.

## Useful settings

Try **Bins** on Auto and a supported explicit number. Compare the shape while keeping the total count unchanged. Bar gap and color affect appearance only. Label X as waiting time in minutes and Y as number of observations.

## When another chart is better

Use a frequency chart for exact repeated labels, a dot plot to show individual repeated observations and gaps, or bars for already summarized interval counts.

## More practice

The advanced duration exercise contains 180 observations from 0.07 to 52.93 minutes. The boundary exercise with five bins has counts 2,1,2,1,2. Forty identical values must still count as 40 observations rather than producing an invalid zero-width chart.

[All practice datasets](../datasets.md) | [Export and check](../settings.md)

[All available controls and current defaults](../controls/histogram.md)

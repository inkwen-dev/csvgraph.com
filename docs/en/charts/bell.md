# Bell curves

[简体中文](../../zh-CN/charts/bell.md)

## When to use it

Compare observations with a normal model, or explore a model from a mean and standard deviation.

## What each row means

Raw mode requires at least two valid numeric observations with positive standard deviation. Mean and SD mode uses a finite mean and positive SD without inventing observations.

## Try the table

<!-- data:table:bell:start -->
| Score |
| --- |
| 52 |
| 58 |
| 62 |
| 64 |
| 68 |
| 70 |
| 71 |
| 73 |
| 74 |
| 75 |
| 76 |
| 77 |
| 79 |
| 80 |
| 82 |
| 86 |
| 90 |
<!-- data:table:bell:end -->

[CSV](../../../datasets/quick-start/bell.csv) | [CSVGraph](https://csvgraph.com/bell-curve-maker/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Bell curves](../../../examples/guides/bell.png)

## How the chart treats it

Sample SD divides squared deviations by n−1; population SD uses n. Density is exp(−z²/2)/(SD√(2π)). Raw count scale uses n×bin width×density, an expected count per bin rather than exact interval probability. A fitted bell does not prove normality.

## Useful controls

Choose Raw or Mean and SD near the input, then SD method, histogram visibility, density/count, bins, mean/SD markers and statistics. New pasted observations return to Raw. Check an accidentally enabled header if the first cell is numeric.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Zero variance and one observation cannot produce a valid fitted SD. Parameters must remain finite and SD positive. Use histogram to describe observations without a normal model.

## More examples

### Checks you can calculate and recovery

For 9,10,10,10,11 the mean is 10, sample SD about 0.7071067812 and population SD about 0.6324555320. A standard normal model with mean 0 and SD 1 peaks near 0.3989422804. Blank and non-numeric observations are skipped with a count; negative observations can be valid. Constant or single-observation input must not be silently changed to SD 1.

The default X range covers mean±4SD and observed extremes. Manual bounds must be finite and increasing. Density histogram height is count/(sample size×bin width), so total bar area can be checked against 1. Count-curve conversion uses a common bin width. Parameter mode shows theoretical density without a fictional sample count. Changing mode retains the table, while new pasted/imported data returns to Raw. Invalid parameters must be corrected before export rather than downloading an old model.

[Browse every scenario for this chart](../datasets.md#bell)

[All available controls and current defaults](../controls/bell.md)

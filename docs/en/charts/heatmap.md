# Heatmaps

[简体中文](../../zh-CN/charts/heatmap.md)

## When to use it

Compare one measure across two dimensions and locate high values or missing cells.

## What each row means

Matrix mode: first column contains unique row names, remaining selected columns numeric cells. Long table mode: choose X, Y and Value columns.

## Try the table

<!-- data:table:heatmap:start -->
| Store | Jan | Feb | Mar | Apr | May |
| --- | --- | --- | --- | --- | --- |
| North | 12 | 0 | 28 | 33 | 24 |
| South | 8 |  | 19 | 25 | 17 |
| West | 21 | 16 | 11 | 14 | 22 |
| Central | 6 | 10 | 15 | 29 | 31 |
<!-- data:table:heatmap:end -->

[CSV](../../../datasets/quick-start/heatmap.csv) | [CSVGraph](https://csvgraph.com/heatmap-generator/)

Copy the complete table including the header into the editor, or download/open the CSV. Check the selected columns in Data Source. The image shows the matching page example; all values are synthetic.

![Heatmaps](../../../examples/guides/heatmap.png)

## How the chart treats it

Zero is a value; blank is missing. Long-table duplicate coordinates can use Sum, Mean, valid-value Count, First or Last. Matrix duplicate row labels are rejected; repeated column headings get identifiable display names, not silently merged.

## Useful controls

Choose sequential or diverging colors. Actual range is the observed range; Color domain controls colors and can be symmetrically expanded. Manual min/mid/max must be ordered. Out-of-domain values keep their real values while colors clamp. Missing color does not fill data with zero.

[Common settings and export](../settings.md)

## Mistakes and alternatives

Do not mix unrelated units in one color scale. Dense charts may require explicit export confirmation; input capacity includes label cells. Use maps for geography and bars for precise small comparisons.

## More examples

### Color domains and repeated coordinates

For North/Jan values 2 and 3, Sum is 5, Mean 2.5 and valid numeric Count 2. First/Last follow valid observation order. Missing coordinates are skipped and reported. Display aliases do not change coordinate identity.

An automatic diverging midpoint is zero when the observed range crosses zero, otherwise the midpoint of the observed minimum and maximum. The automatic domain expands symmetrically around it. Constant values of 5 may use a color domain of 4–6 while the real values remain 5. Manual domains are not expanded and must be ordered. Out-of-domain colors clamp with a count warning; values remain unchanged. Missing cells are neither filled with zero nor interpolated.

Matrix label identity is case-sensitive; duplicate-column display suffixes do not merge columns. Long data accepts at most 2000 valid coordinates rather than allocating a huge empty matrix. The 50000-cell input budget includes labels. Read dense-export confirmation prompts; no cells should be silently dropped.

[Browse every scenario for this chart](../datasets.md#heatmap)

[All available controls and current defaults](../controls/heatmap.md)

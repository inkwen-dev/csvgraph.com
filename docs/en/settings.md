# Customize, read and export a chart

[简体中文](../zh-CN/settings.md)

## Start with the data

In **Data Source**, check headers and the meaning of every selected column. A series is one measured column, such as Online orders. Multiple series must use meaningful units. Do not assume a year or ID is an extra measurement. A second category, if selected, labels the same rows rather than automatically pivoting or aggregating the table.

## Make the result readable

- **Chart title**, **X-axis title**, **Y-axis title**: explain the subject and units. A displayed name is not a calculation.
- **Show value labels**: adds values near the marks. With many observations reduce labels and use hover or the summary to inspect details.
- **Color set**, custom colors and **Reset colors**: distinguish measurements; never use color as the only explanation. Custom overrides can survive a palette change, so reset them explicitly when needed.
- **Show legend** and its position: explain the colors. For a single series, the title and axis may be enough.
- Font sizes, grid lines, label angles and orientation: improve legibility without changing data. Long text must still be checked in the downloaded image.

## Axes, numbers and dates

Bar lengths normally need a zero baseline. Custom minimum/maximum values can clip marks, so inspect warnings. Logarithmic axes require positive values; zero/negative observations cannot be shown on that scale. Separate axes require clear unit labels and should not imply comparable slopes.

Decimals, thousands separators, prefixes and suffixes change display. They do not convert currencies or modify stored values. A blank per-series override inherits the chart or axis setting. Date formatting changes text, not input ordering or missing observations. Sort whole rows before comparing a time sequence.

## Check and export

Hover to read values, inspect the legend and open the summary when available. Compare known values from your table. **Download PNG** makes a raster image; **Download SVG** preserves vector shapes. Use the download options for background and scale. Transparent output may need a suitable background in your document. Copy image support depends on the browser.

A failed new file may leave the previous valid chart intact. Read the source/error message before downloading. Invalid replacement text can instead disable export. Correct the input rather than assuming an old visible chart belongs to the new data.

[Choose a chart](choosing-a-chart.md) | [Troubleshooting](faq.md)

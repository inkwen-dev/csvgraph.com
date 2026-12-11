# Make your first chart with four rows

[简体中文](../zh-CN/getting-started.md)

You will compare orders in four regions and download a chart. You do not need your own data or an account.

## 1. Copy this table

<!-- data:csv:regional-orders:start -->
```csv
Region,Orders
North,120
South,160
East,95
West,140
```
<!-- data:csv:regional-orders:end -->

Use the copy button on this code block, or select and copy all five lines. Alternatively open [the CSV file](../../datasets/quick-start/regional-orders.csv); on GitHub use **Download raw file**, or **Raw** then save the text as a `.csv` file.

## 2. Paste it into CSVGraph

Open [the bar chart editor](https://csvgraph.com/bar-chart-generator/). Paste into the large table input. Leave **First row has headers** checked so Region and Orders are column names rather than values.

![Input and four bars](../../examples/tutorial/input.png)

You should now see four bars. If you see a sample rather than your table, check that the input contains all five lines.

## 3. Check which columns are used

Open **Data Source** beside the preview. Region is the category column and Orders is the value column. South should be highest at 160 and East lowest at 95. Hover a bar to read its value.

## 4. Give the chart a title

Open **Customize chart**, then **General**. Set **Chart title** to `Orders by region`. Under the axis settings set **Y-axis title** to `Orders`. Keep the axis starting at zero. The chart below uses these settings.

![Finished chart](../../examples/guides/bar.png)

## 5. Download and open the image

Click **Download PNG**. For SVG, expand the download options and choose **Download SVG**. Open the saved image: all four labels, the title and the Orders unit should be readable. Keep your original table so you can edit it later.

You can check the values individually on the chart. If you also want a total, add 120+160+95+140=515 in your spreadsheet; the total is an extra check, not a fifth region.

[Try a monthly trend](charts/line.md) | [Use your own table](data-preparation.md)

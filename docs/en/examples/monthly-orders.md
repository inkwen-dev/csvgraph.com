# Monthly orders

[简体中文](../../zh-CN/examples/monthly-orders.md)

Use the synthetic [CSV](../../../datasets/practice/line/01-monthly.csv), or the `01-monthly` sheet in the [workbook](../../../datasets/practice/line/业务场景.xlsx).

Open [the line editor](https://csvgraph.com/line-graph-generator/). Select Month as the category and Orders as the only value series. The source contains Revenue with a different unit. To reproduce this example, copy only the first two columns and paste them. Keep months in source order.

There are 24 monthly observations. Orders start at 100 and end at 294. Their sum is 4728. Local decreases occur despite the overall increase; a trend does not mean every month rises.

Set **Chart title** to `Monthly orders, 2025–2026` and **Y-axis title** to `Orders`. Hover the first and last points to check 100 and 294. To check the total, sum the 24 Orders cells in the workbook; do not add a total row to the time sequence.

This result was downloaded from the actual editor on 2026-12-11 with those settings. Both documentation languages share the same English-labeled chart.

![Monthly orders](../../../examples/monthly-orders/chart.png)

[PNG](../../../examples/monthly-orders/chart.png) | [SVG](../../../examples/monthly-orders/chart.svg)

These are synthetic monthly order counts, not a forecast. Add a title and units when preparing your own report.

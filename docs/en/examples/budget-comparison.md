# Budget versus actual

[简体中文](../../zh-CN/examples/budget-comparison.md)

Use the synthetic [CSV](../../../datasets/practice/bar/03-budget.csv) or the `03-budget` sheet in the [workbook](../../../datasets/practice/bar/业务场景.xlsx).

Open [the bar editor](https://csvgraph.com/bar-chart-generator/), import the file, then map Department to categories and Budget and Actual to values. Both series share one illustrative currency unit. Keep them on the same axis and keep the baseline at zero.

There are 18 departments. Budget totals 113310 and Actual totals 114030. Actual is 720 higher. These are learning figures, not a real organization's spending.

Open **Customize chart**, set **Orientation** to **Horizontal**, and use a base font size of 10 so all 18 department names fit. Set the title to `Budget vs actual (illustrative currency units)`. This states the unit without claiming a real currency. Keep Budget and Actual together and the numeric axis starting at zero.

To check totals, open the workbook in your spreadsheet application and sum the 18 Budget and Actual cells separately. The chart compares individual departments; it does not display the grand total as another department. At Department 1 the bars are 4000 and 3700, while Department 18 is 8590 and 8970.

The following result was downloaded from the actual editor on 2026-12-11 with these settings. English labels are shared by both language guides.

![Budget and actual](../../../examples/budget-comparison/chart.png)

[PNG](../../../examples/budget-comparison/chart.png) | [SVG](../../../examples/budget-comparison/chart.svg)

PNG suits slides; SVG supports vector scaling. Check labels, colors and units before reuse.

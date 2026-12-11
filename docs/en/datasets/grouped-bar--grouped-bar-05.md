# Repeated categories and explicit sums

[简体中文](../../zh-CN/datasets/grouped-bar--grouped-bar-05.md)

Use this example to explore grouped bars. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `grouped-bar-05`.

[CSV](../../../datasets/practice/grouped-bar/grouped-bar-05.csv) | [TSV](../../../datasets/practice/grouped-bar/grouped-bar-05.tsv) | [Excel](../../../datasets/practice/grouped-bar/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Region`, `Actual`, `Target`

One category column and two or more comparable numeric columns. A single numeric column also works in the shared bar editor.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/grouped-bar.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

Keep rows first, then choose duplicate-category Sum explicitly and compare the grouped values.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Sum a | `[25, 25]` |
| Sum b | `[30, 40]` |
| Keep rows | `3` |

[Back to examples](../datasets.md#grouped-bar)

# Department and team budget

[简体中文](../../zh-CN/datasets/treemap--01-budget.md)

Use this example to explore treemaps. Read the chart guide before changing settings.

**Rows:** 4. **Sheet:** `01-budget`.

[CSV](../../../datasets/practice/treemap/01-budget.csv) | [TSV](../../../datasets/practice/treemap/01-budget.tsv) | [Excel](../../../datasets/practice/treemap/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Team`, `Department`, `Budget`

A leaf label and positive value with an optional parent column selected as Secondary X-Axis.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/treemap.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Expected nodes | `[{"name": "Product", "value": 60, "children": [{"name": "Dev", "value": 40}, {"name": "Design", "value": 20}]}, {"name": "Operations", "value": 40, "children": [{"name": "Support", "value": 30}, {"name": "Finance", "value": 10}]}]` |

[Back to examples](../datasets.md#treemap)

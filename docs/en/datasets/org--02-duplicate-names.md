# Duplicate names with unique IDs

[简体中文](../../zh-CN/datasets/org--02-duplicate-names.md)

Use this example to explore organization charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `02-duplicate-names`.

[CSV](../../../datasets/practice/org/02-duplicate-names.csv) | [TSV](../../../datasets/practice/org/02-duplicate-names.tsv) | [Excel](../../../datasets/practice/org/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Name`, `Reports to`, `Title`, `Employee ID`

Name and Reports to, optional Title and Employee ID. One root has a blank manager. When names repeat, choose IDs and use IDs consistently for managers.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/org.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Ok | `true` |
| Depth | `3` |
| Nodes | `3` |

[Back to examples](../datasets.md#org)

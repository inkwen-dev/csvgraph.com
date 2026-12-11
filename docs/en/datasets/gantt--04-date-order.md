# Explicit month/day date order

[简体中文](../../zh-CN/datasets/gantt--04-date-order.md)

Use this example to explore gantt charts. Read the chart guide before changing settings.

**Rows:** 1. **Sheet:** `04-date-order`.

[CSV](../../../datasets/practice/gantt/04-date-order.csv) | [TSV](../../../datasets/practice/gantt/04-date-order.tsv) | [Excel](../../../datasets/practice/gantt/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Task`, `Start`, `End`, `Group`

Task, start and end date per row; optional group. Use year-month-day dates or explicitly select MDY/DMY for slash dates.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/gantt.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

Use these explicit options:

```json
{
  "ganttDateOrder": "mdy"
}
```

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Ok | `true` |
| Durations | `[3]` |

[Back to examples](../datasets.md#gantt)

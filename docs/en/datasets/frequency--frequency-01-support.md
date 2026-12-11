# Support topics with blanks

[简体中文](../../zh-CN/datasets/frequency--frequency-01-support.md)

Use this example to explore frequency charts. Read the chart guide before changing settings.

**Rows:** 240. **Sheet:** `01-support`.

[CSV](../../../datasets/practice/frequency/01-support.csv) | [TSV](../../../datasets/practice/frequency/01-support.tsv) | [Excel](../../../datasets/practice/frequency/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Topic`

One raw response per row in the selected column. Keep repeated answers; do not supply a Count column as though it were raw observations.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/frequency.md)

Inspect the values, grouping, order and warnings below. Some cases include missing values, duplicates or a choice of mode; do not assume default settings answer every check.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Rows | `240` |
| Parsed rows | `206` |
| Columns | `1` |
| Counts | `{"Billing": 69, "Login": 69, "Shipping": 34, "退款": 34}` |

[Back to examples](../datasets.md#frequency)

# No visible bubble sizes

[简体中文](../../zh-CN/datasets/bubble--05-no-visible-radius.md)

Use this example to explore bubble charts. Read the chart guide before changing settings.

**Rows:** 2. **Sheet:** `No visible radius`.

[CSV](../../../datasets/practice/bubble/05-no-visible-radius.csv) | [TSV](../../../datasets/practice/bubble/05-no-visible-radius.tsv) | [Excel](../../../datasets/practice/bubble/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`X`, `Y`, `Radius`

Numeric X, numeric Y and a third non-negative size value on each row; an optional label identifies the observation.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/bubble.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"bubble_empty"` |

[Back to examples](../datasets.md#bubble)

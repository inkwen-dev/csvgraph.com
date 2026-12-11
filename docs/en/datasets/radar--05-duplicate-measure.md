# Repeated metric names

[简体中文](../../zh-CN/datasets/radar--05-duplicate-measure.md)

Use this example to explore radar charts. Read the chart guide before changing settings.

**Rows:** 3. **Sheet:** `Duplicate measure`.

[CSV](../../../datasets/practice/radar/05-duplicate-measure.csv) | [TSV](../../../datasets/practice/radar/05-duplicate-measure.tsv) | [Excel](../../../datasets/practice/radar/业务场景.xlsx)

On GitHub select Download raw file. For CSV/TSV you can select Raw and copy the text. TSV is for pasting, not file upload.

## Columns and meaning

`Metric`, `Score`

One row per shared metric and one numeric column per compared object. Use comparable scales and explain normalization.

Synthetic numeric quantities have illustrative units unless the column states a count, date, percentage or duration. Keep one consistent unit within each selected measure; no currency conversion is performed.

## Setup and expected behavior

[Chart instructions](../charts/radar.md)

This input is deliberately invalid. Expect a clear error and disabled export until corrected. Replace it with the first valid dataset to check recovery.

## Independent check values

The exact check structure is supplied below; these are expected outcomes, not additional rows to plot. False/true indicate whether a condition is expected. Null means missing. A sum in the check can be calculated in your spreadsheet.

| Check | Expected result |
| --- | --- |
| Error | `"radar_measures"` |

[Back to examples](../datasets.md#radar)

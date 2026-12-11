# Practice missing values and zero

[简体中文](../zh-CN/edge-cases.md)

Use [line/02-missing.csv](../../datasets/practice/line/02-missing.csv) or the `02-missing` sheet in [the workbook](../../datasets/practice/line/业务场景.xlsx). Select Date and Visits only. Dates are deliberately out of order. Sort the whole table if you want chronological presentation.

There are six rows. Visits are 20, 10, blank, 0, 18, 30 in original order. The known Visits total is 78, not evidence that the blank observation was zero. The zero on 2026-01-15 is real; the missing Visits on 2026-01-08 should remain distinguishable. Inspect gaps and labels rather than assuming a continuous measurement.

Other workbook sheets cover long labels, negative coordinates, tiny pie slices and constant numeric observations. Expected values are in [the explained dataset list](datasets.md). Error and boundary exercises have a different purpose from ordinary demonstration data.

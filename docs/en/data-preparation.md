# Prepare a table for charting

[简体中文](../zh-CN/data-preparation.md)

Use a single header row with short, unique names. Keep one observation per row and one variable per column. Remove decorative titles, merged cells and subtotal rows from the selected range. Do not add a total row to a pie chart when its parts already sum to that total.

Use ISO dates such as 2026-01-15 to avoid month/day ambiguity. Sort rows chronologically before drawing a time sequence. CSV numbers should use a dot decimal separator and no thousands separators. Quote text containing commas, quotes or newlines using normal CSV rules. In spreadsheet software, keep values as numbers rather than formatted text when possible.

A blank measurement is unknown, while zero is a measured value. Decide and disclose any missing-data treatment. Do not combine currencies or counts as if they were the same unit. In the advanced Month/Orders/Revenue workbook select Orders alone for the monthly worked example. The introductory Online orders and Store orders columns both count orders and can be compared directly.

Current general import limits are 5 MiB, 2000 data rows, 50 columns and 50000 cells. Individual chart types can have tighter limits. TSV files in this repository are for copying text into the input, not for the file picker. XLSX/XLS workbooks can contain multiple sheets; select the intended sheet.

[Practice files](datasets.md) | [Missing values exercise](edge-cases.md)

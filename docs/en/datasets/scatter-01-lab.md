# Lab measurements with missing responses

[简体中文](../../zh-CN/datasets/scatter-01-lab.md)

Keep each sample name attached to its numeric pair; missing Y pairs cannot be plotted.

## Get the file

[CSV](../../../datasets/practice/scatter/01-lab.csv) | [TSV](../../../datasets/practice/scatter/01-lab.tsv) | [Excel](../../../datasets/practice/scatter/业务场景.xlsx)

On the GitHub file page choose **Download raw file**. For CSV/TSV you may choose **Raw**, then copy the text. To use a workbook, download it and select the sheet below. TSV is for text pasting, not the file picker.

**Sheet**: `01-lab`. **Rows**: 60.

## Columns and units

Temperature and Response: synthetic measurement units, not calibrated physical units; Sample: observation ID.

## Make and read the chart

Follow [scatter](../charts/scatter.md) and choose the matching columns. Select only comparable units.

## What to check

60 rows, 56 valid coordinate pairs. Negative X and Y are valid.

These are independent check values, not additional rows to plot. Count and sum in your spreadsheet if the chart does not display a total.

[Back to sample data](../datasets.md)

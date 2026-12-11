# Frequently asked questions

[简体中文](../zh-CN/faq.md)

### Do I need an account or payment?
CSVGraph is free to use without an account. PNG and SVG exports have no watermark.

### Where is my table processed?
The chart editor processes table data in your browser. Keep your own copies; there is no cloud project storage. See the [privacy policy](https://csvgraph.com/privacy/) for the full service policy.

### Which inputs can I use?
Paste spreadsheet cells or CSV text, or open CSV, XLSX and XLS files. Select the correct Excel sheet. TSV practice files are for text copying, not file upload.

### Why are my columns or series wrong?
Check the delimiter, first-row header setting and Data Source mappings. Years and identifiers can look numeric. A column name alone does not prove that the selected measurement is the one you intend.

### Why did blank values change the chart?
Missing values and zero have different meanings. See [data preparation](data-preparation.md) and [the missing-data exercise](edge-cases.md).

### Why does a failed file leave the old chart visible?
A failed new file can preserve the previous valid chart. Read the message and confirm the displayed source before exporting. Correcting or replacing the data is different from successfully importing that failed file.

### Which export should I choose?
PNG is convenient for slides and documents. SVG supports vector scaling. Open your export to inspect labels, background and clipping. Image copying depends on browser support.

### Can I import a URL, use an API or embed a live chart?
Those capabilities are not provided by this guide or the current editor. Downloadable data examples are not a built-in template library.

### Are these real business figures?
No. These are synthetic practice datasets with explicit expected results.

### How can I report a problem?
[Open an issue](https://github.com/inkwen-dev/csvgraph.com/issues/new) with the chart type, steps and a small non-sensitive example. Never upload private spreadsheets or credentials.

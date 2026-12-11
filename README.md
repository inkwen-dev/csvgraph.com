# CSVGraph — Free CSV & Excel Chart Maker

**Turn your CSV or Excel data into a clear chart for a report, lesson, or presentation in seconds.** CSVGraph is a free online chart maker. Paste a table or open a file in your browser, choose a chart and the columns to plot, check the preview, then download a PNG or SVG. You can use it without an account, and downloads have no watermark.

[Open CSVGraph and make a chart](https://csvgraph.com/) · [简体中文](README.zh-CN.md) · [About CSVGraph](https://csvgraph.com/about/)

## What is CSVGraph? What is this repository for?

CSVGraph helps you turn a spreadsheet into a chart that is easier to read and share. Compare categories, follow change over time, explore a distribution, or show how parts contribute to a whole. It is useful for students and teachers preparing assignments and lessons, researchers reviewing measurements, and operations or marketing teams preparing reports.

This repository is the **bilingual guide and practice library** for the online tool. It does not contain the CSVGraph application source code. You will find guides for 25 chart types, 137 synthetic practice scenarios, downloadable tables, worked examples, and notes about data formats and input limits. Each exercise explains its columns, expected result, and points to check. Some examples deliberately contain invalid data so you can learn to recognize a problem.

## Make your first chart in four steps

1. [Open the online chart maker](https://csvgraph.com/).
2. Paste cells from Excel or Google Sheets, or open a CSV or Excel `.xlsx` / `.xls` file. You can also [start with a four-row example](docs/en/getting-started.md).
3. Choose a chart type and the columns to plot. Check the preview and adjust the title, units, or style as needed.
4. Download a PNG or SVG for your report, lesson, or presentation.

Use fictional data while practicing. Do not commit private or confidential spreadsheets to this public repository.

## Start with what you need

| Your goal | Start here |
| --- | --- |
| I am not sure which chart fits my data | [Choose a chart by question](docs/en/choosing-a-chart.md) |
| I want to learn how to prepare and read a chart | [Guides to all 25 chart types](docs/en/README.md) |
| I need practice data to copy or download | [Synthetic datasets and full exercises](docs/en/datasets.md) |
| I have a question about formats, dates, missing values, or file limits | [Formats and limits](docs/en/data-formats.md) · [FAQ](docs/en/faq.md) |
| I want to follow a complete example | [Budget and actual](docs/en/examples/budget-comparison.md) · [Monthly orders](docs/en/examples/monthly-orders.md) |

## See two chart examples

These examples compare orders across regions and show how orders change by month. Open each guide for its sample data, chart choice, and settings.

**Compare categories: orders by region** · [Bar chart guide](docs/en/charts/bar.md)

![Bar chart of orders by region](examples/guides/bar.png)

**Follow change over time: monthly orders** · [Line chart guide](docs/en/charts/line.md)

![Line chart of monthly orders](examples/guides/line.png)

## Privacy, data, and licenses

The online editor reads and processes pasted or opened spreadsheets in your browser. Chart data is not uploaded to CSVGraph servers. The website may record page visits and general usage events, such as chart type, import method, and download type; it does not send spreadsheet cell contents to analytics tools. See the [Privacy Policy](https://csvgraph.com/privacy/) for details.

The guides, synthetic practice data, scenario notes, and original example charts in this repository are licensed under [CC BY 4.0](LICENSE.md). The independent resource-building and checking scripts in `tools/` use the [MIT License](tools/LICENSE). These licenses do not cover the CSVGraph application source code, brand assets, or third-party materials.

## Feedback and contributions

Found an unclear step or data issue, or want another practice example? [Open an issue](https://github.com/inkwen-dev/csvgraph.com/issues/new). Include the chart, the steps you followed, and what you expected. A small fictional example is enough; do not post private spreadsheet data.

Before changing guides or datasets, read the [maintenance guide](MAINTAINING.md) and [contribution guide](CONTRIBUTING.md). Keep the English and Chinese resources aligned.

# Maintaining the learning resources

[简体中文](MAINTAINING.zh-CN.md)

## One editable source per kind of content

Edit user-facing guides in `docs/en` and `docs/zh-CN`. Use the same relative path for corresponding topics. Keep terms in `i18n/glossary.json`; do not create a copy of the guides in the application repository.

Keep the project introduction in this repository's README aligned with the live product's homepage hero, SEO title/description and About page. Verify feature and privacy claims against the current product before changing them. Use the product's real phrases naturally; do not add a detached keyword list or promise unsupported features. The README must also say that this repository is the learning-resource library, not the production application's source. When the product site links to this README or a guide, verify the destination after the resource repository is published.

For the 137 chart scenarios, edit data values only in the 25 `datasets/practice/*/业务场景.xlsx` workbooks. Each named sheet is one scenario. `datasets/expectations.json` owns the independently checked answers and metadata; it contains no duplicated data rows. Do not calculate an expected answer from the chart output. Small introductory tables are authored in `datasets/starters.json`.

Install Python 3.10+ and run `python -m pip install -r tools/requirements.txt`, then `python tools/build_resources.py`. This reads workbooks and creates CSV, TSV and catalogs. Run `python tools/build_resources.py --check` to reject stale generated files. It does not rewrite the workbooks, access accounts or publish anything. Workbooks are values-only inputs, not formula models; review edits in a spreadsheet application and compare known answers after changes.

The public collection can be maintained without the production source repository. The application repository consumes reviewed data outputs through its own version/hash lock; it does not generate the public catalog. Changed guide text does not change the application's data dependency.

When a guide changes, check the other language against the same meaning, examples and figures. Refresh the translation ledger using `python tools/check_content.py --update-ledger`, then run `python tools/check_content.py`. The ledger records file correspondence, not a claim of human translation approval. Future languages are added only when real translated pages exist.

Chart images are real PNG/SVG exports from CSVGraph. Record matching input and settings in the worked example. Re-export when the data or instructions change. A release is approved separately; building or checking does not publish it.

Supplemental resources preserve deliberately different source encodings, typed Excel cells, error inputs and size boundaries byte-for-byte. Edit their canonical public files only, and review the matching expected behavior. They are not automatically normalized. Generated chart-page images and control tables are read-only application snapshots; application maintainers export them from the same registry/rendering sources, then review and update the public release. Do not hand-edit a second table of defaults.

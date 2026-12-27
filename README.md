# Smart Pivot Table Generator: Question to Pivot

A command line sketch that turns natural language questions plus CSV column names into a pandas pivot configuration, runs the pivot, and writes a multi sheet Excel workbook with a raw data sample.

Write-up with honest limits: https://muhammadrauf.com/smart-pivot-table-generator-question-to-pivot/

## Honest scope

- Skeleton credit: JSON mode at temperature zero, aggregation allowlist sum mean count max min, column existence checked, raw sample sheet plus one sheet per question.
- Without an API key, every question silently becomes Category by Month Revenue sum, unlabelled, whatever was asked. Verified directly. No key should fail before writing any workbook.
- Validation deletes columns instead of objecting. Verified: hallucinated index column silently dropped. Verified: missing, empty or string values widens the pivot to every remaining column, text concatenated like JanFeb, under a success message.
- Unknown aggregation silently becomes mean, workbook never told, median request returns mean. Verified null or list aggregation crashes the engine. String index iterated character by character. Duplicate or overlapping columns fail inside pandas.
- Model sees column names only, no types, samples or distinct counts. Dates never parsed, months sort alphabetically, filters, top N and percentages cannot be expressed, blank cells where zero belongs.
- Verified all questions failing export: workbook contains only Raw Data Sample, still success messages and success exit. Sheets record no question or configuration, fixed output filename overwrites silently, first hundred raw rows shipped in every workbook, static values not a refreshable Excel pivot.
- Tests: happy path plus mean substitution only, parser fallback exporter untested, suite not run in this check because pytest, model library and dotenv are not installed.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Pivot-Table-Generator.git
cd Smart-Pivot-Table-Generator
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.excel_exporter data.csv 'total revenue by category and month; average revenue by region'
```

## Usage

Use it to draft pivot shapes for inspection, never as an unexamined finance report. Check every sheet against the question, the aggregation and the source totals before forwarding the workbook.

## Testing

Syntax checks passed on all four Python files on 28 December 2026. The pivot engine and multi sheet exporter were executed directly with pandas and openpyxl, covering hallucinated columns, empty and string values, invalid null and list aggregations, duplicate columns and an all failing export. The no key fallback was executed with stubbed dependencies. The existing pytest suite was not run because pytest, the model library and dotenv are not installed in this check. No live model was called.

## Build order

1. Refuse to run without a key, or label demo output.
2. Reject unknown columns by name, suggest close matches.
3. Reject empty values instead of pivoting everything.
4. Reject unknown aggregation, never substitute mean.
5. Validate configuration types against a real schema.
6. Send types and distinct counts with column names.
7. Parse dates, order months, support simple filters.
8. Record question and configuration on every sheet.
9. Exit non zero when any question fails.
10. Let the user choose output path, warn on overwrite.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).

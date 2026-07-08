# CSV Insight CLI

A command-line tool for quickly exploring a CSV file: summary statistics, missing-value reports, and ad-hoc SQL queries, without opening a spreadsheet. Built to practice Python packaging and SQL.

## Features

- Summary report: row/column counts, inferred column types, missing-value counts, numeric stats (min/max/mean/median/stdev), and top values for categorical columns
- `--query` mode: loads the CSV into an in-memory SQLite table (named `data`) and runs a raw SQL `SELECT` against it
- `--output report.md`: writes the summary as a Markdown report instead of printing it

## Installation

```bash
pip install -e .
```

This installs a `csv-insight` command on your PATH.

## Usage

```bash
# Print a summary report
csv-insight examples/sample.csv

# Run a SQL query against the CSV
csv-insight examples/sample.csv --query "SELECT name FROM data WHERE score > 70"

# Write the summary as Markdown instead of printing it
csv-insight examples/sample.csv --output report.md
```

### Example output

```
Rows: 8  Columns: 4

name (text) - missing: 0 (0.0%)
  top values: Alice (1), Bob (1), Carla (1), Diego (1), Elena (1)
subject (text) - missing: 0 (0.0%)
  top values: Math (4), Science (4)
score (numeric) - missing: 2 (25.0%)
  min=54.0 max=92.0 mean=75.83 median=77.0 stdev=12.9
passed (text) - missing: 0 (0.0%)
  top values: yes (5), no (3)
```

## Running tests

```bash
pip install -e ".[dev]"
pytest
```

## Project structure

```
src/csv_insight/cli.py       # argument parsing and command entry point
src/csv_insight/summary.py    # column type inference, missing values, numeric stats
src/csv_insight/query.py      # loads CSV rows into in-memory SQLite for ad-hoc queries
examples/sample.csv           # sample dataset for trying the tool
tests/                        # pytest suite
```

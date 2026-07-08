from pathlib import Path

from csv_insight.summary import load_rows, summarize

FIXTURE = Path(__file__).parent / 'fixtures' / 'sample.csv'


def test_load_rows_returns_all_rows_and_fieldnames():
    rows, fieldnames = load_rows(FIXTURE)
    assert len(rows) == 8
    assert fieldnames == ['name', 'subject', 'score', 'passed']


def test_summarize_counts_rows_and_columns():
    rows, fieldnames = load_rows(FIXTURE)
    result = summarize(rows, fieldnames)
    assert result['row_count'] == 8
    assert result['column_count'] == 4


def test_summarize_detects_numeric_column():
    rows, fieldnames = load_rows(FIXTURE)
    result = summarize(rows, fieldnames)
    assert result['columns']['score']['dtype'] == 'numeric'


def test_summarize_counts_missing_values():
    rows, fieldnames = load_rows(FIXTURE)
    result = summarize(rows, fieldnames)
    assert result['columns']['score']['missing_count'] == 2
    assert result['columns']['score']['missing_pct'] == 25.0


def test_summarize_numeric_stats():
    rows, fieldnames = load_rows(FIXTURE)
    result = summarize(rows, fieldnames)
    score = result['columns']['score']
    assert score['min'] == 54.0
    assert score['max'] == 92.0


def test_summarize_top_values_for_categorical_column():
    rows, fieldnames = load_rows(FIXTURE)
    result = summarize(rows, fieldnames)
    top = dict(result['columns']['subject']['top_values'])
    assert top['Math'] == 4
    assert top['Science'] == 4

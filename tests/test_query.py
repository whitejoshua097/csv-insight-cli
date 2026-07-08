from pathlib import Path

from csv_insight.summary import load_rows
from csv_insight.query import run_sql_query

FIXTURE = Path(__file__).parent / 'fixtures' / 'sample.csv'


def test_run_sql_query_filters_by_text_column():
    rows, fieldnames = load_rows(FIXTURE)
    _, result_rows = run_sql_query(rows, fieldnames, "SELECT name FROM data WHERE subject = 'Math'")
    names = sorted(r[0] for r in result_rows)
    assert names == ['Alice', 'Bob', 'Carla', 'Grace']


def test_run_sql_query_supports_numeric_comparison():
    rows, fieldnames = load_rows(FIXTURE)
    _, result_rows = run_sql_query(rows, fieldnames, 'SELECT name FROM data WHERE score > 70')
    names = sorted(r[0] for r in result_rows)
    assert names == ['Alice', 'Diego', 'Farid', 'Grace']


def test_run_sql_query_counts_rows():
    rows, fieldnames = load_rows(FIXTURE)
    _, result_rows = run_sql_query(rows, fieldnames, 'SELECT COUNT(*) FROM data')
    assert result_rows[0][0] == 8

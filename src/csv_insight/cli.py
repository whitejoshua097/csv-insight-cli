import argparse
import sys

from .summary import load_rows, summarize
from .query import run_sql_query


def format_markdown_report(summary_data):
    lines = ['# CSV Summary Report', '', f"- Rows: {summary_data['row_count']}", f"- Columns: {summary_data['column_count']}", '']

    for col, info in summary_data['columns'].items():
        lines.append(f'## {col}')
        lines.append(f"- Type: {info['dtype']}")
        lines.append(f"- Missing: {info['missing_count']} ({info['missing_pct']}%)")
        if info['dtype'] == 'numeric' and 'mean' in info:
            lines.append(f"- Min / Max: {info['min']} / {info['max']}")
            lines.append(f"- Mean / Median: {info['mean']} / {info['median']}")
            lines.append(f"- Std dev: {info['stdev']}")
        elif 'top_values' in info:
            top_str = ', '.join(f'{v} ({c})' for v, c in info['top_values'])
            lines.append(f'- Top values: {top_str}')
        lines.append('')

    return '\n'.join(lines)


def print_summary(summary_data):
    print(f"Rows: {summary_data['row_count']}  Columns: {summary_data['column_count']}\n")
    for col, info in summary_data['columns'].items():
        print(f"{col} ({info['dtype']}) - missing: {info['missing_count']} ({info['missing_pct']}%)")
        if info['dtype'] == 'numeric' and 'mean' in info:
            print(f"  min={info['min']} max={info['max']} mean={info['mean']} median={info['median']} stdev={info['stdev']}")
        elif 'top_values' in info:
            top_str = ', '.join(f'{v} ({c})' for v, c in info['top_values'])
            print(f'  top values: {top_str}')


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog='csv-insight', description='Explore and summarize CSV datasets.'
    )
    parser.add_argument('csv_path', help='Path to the CSV file')
    parser.add_argument('--query', help="Run a raw SQL SELECT against the CSV (table name: 'data')")
    parser.add_argument('--output', help='Write the summary report to a Markdown file')
    args = parser.parse_args(argv)

    try:
        rows, fieldnames = load_rows(args.csv_path)
    except FileNotFoundError:
        print(f'Error: file not found: {args.csv_path}', file=sys.stderr)
        return 1

    if not fieldnames:
        print('Error: CSV file has no columns.', file=sys.stderr)
        return 1

    if args.query:
        try:
            col_names, result_rows = run_sql_query(rows, fieldnames, args.query)
        except Exception as exc:  # sqlite3 raises several distinct error types
            print(f'Query error: {exc}', file=sys.stderr)
            return 1
        print(' | '.join(col_names))
        for row in result_rows:
            print(' | '.join(str(v) for v in row))
        return 0

    summary_data = summarize(rows, fieldnames)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(format_markdown_report(summary_data))
        print(f'Report written to {args.output}')
    else:
        print_summary(summary_data)

    return 0


if __name__ == '__main__':
    sys.exit(main())

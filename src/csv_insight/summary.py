import csv
import statistics
from collections import Counter


def load_rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader), reader.fieldnames


def infer_type(values):
    non_empty = [v for v in values if v not in (None, '')]
    if not non_empty:
        return 'empty'
    try:
        for v in non_empty:
            float(v)
        return 'numeric'
    except ValueError:
        return 'text'


def summarize(rows, fieldnames):
    row_count = len(rows)
    columns = {}

    for col in fieldnames:
        values = [row.get(col, '') for row in rows]
        missing = sum(1 for v in values if v in (None, ''))
        col_type = infer_type(values)

        col_summary = {
            'dtype': col_type,
            'missing_count': missing,
            'missing_pct': round((missing / row_count) * 100, 1) if row_count else 0.0,
        }

        if col_type == 'numeric':
            nums = [float(v) for v in values if v not in (None, '')]
            if nums:
                col_summary.update(
                    {
                        'min': min(nums),
                        'max': max(nums),
                        'mean': round(statistics.mean(nums), 2),
                        'median': round(statistics.median(nums), 2),
                        'stdev': round(statistics.pstdev(nums), 2) if len(nums) > 1 else 0.0,
                    }
                )
        else:
            counts = Counter(v for v in values if v not in (None, ''))
            col_summary['top_values'] = counts.most_common(5)

        columns[col] = col_summary

    return {
        'row_count': row_count,
        'column_count': len(fieldnames),
        'columns': columns,
    }

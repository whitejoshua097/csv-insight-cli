import sqlite3

from .summary import infer_type


def run_sql_query(rows, fieldnames, sql):
    conn = sqlite3.connect(':memory:')
    cur = conn.cursor()

    col_defs = []
    for col in fieldnames:
        values = [row.get(col, '') for row in rows]
        sql_type = 'REAL' if infer_type(values) == 'numeric' else 'TEXT'
        col_defs.append(f'"{col}" {sql_type}')
    cur.execute(f'CREATE TABLE data ({", ".join(col_defs)})')

    placeholders = ', '.join('?' for _ in fieldnames)
    cur.executemany(
        f'INSERT INTO data VALUES ({placeholders})',
        [[(row.get(col) or None) for col in fieldnames] for row in rows],
    )
    conn.commit()

    cur.execute(sql)
    col_names = [d[0] for d in cur.description] if cur.description else []
    result_rows = cur.fetchall()
    conn.close()

    return col_names, result_rows

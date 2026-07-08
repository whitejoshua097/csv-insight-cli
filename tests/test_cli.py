from pathlib import Path

from csv_insight.cli import main

FIXTURE = Path(__file__).parent / 'fixtures' / 'sample.csv'


def test_main_prints_summary(capsys):
    exit_code = main([str(FIXTURE)])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert 'Rows: 8' in captured.out


def test_main_writes_markdown_report(tmp_path):
    output_path = tmp_path / 'report.md'
    exit_code = main([str(FIXTURE), '--output', str(output_path)])
    assert exit_code == 0
    content = output_path.read_text(encoding='utf-8')
    assert '# CSV Summary Report' in content


def test_main_returns_error_for_missing_file():
    exit_code = main(['does-not-exist.csv'])
    assert exit_code == 1

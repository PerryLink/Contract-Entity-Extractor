"""CLI and directory handling tests."""

import io
from pathlib import Path

from rich.console import Console
from typer.testing import CliRunner

from contract_entity_extractor import cli as cli_module
from contract_entity_extractor.models import ContractEntity
from contract_entity_extractor.utils import collect_pdf_files

runner = CliRunner()


def test_directory_expands_pdf_files_recursively(tmp_path, monkeypatch):
    (tmp_path / "a.pdf").write_text("x")
    (tmp_path / "b.PDF").write_text("x")
    (tmp_path / "notes.txt").write_text("x")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "c.pdf").write_text("x")

    processed = []

    def fake_process(self, path):
        processed.append(Path(path).name)
        return ContractEntity(party_a="测试甲方", source_file=path)

    monkeypatch.setattr(cli_module.ContractExtractor, "process_file", fake_process)
    result = runner.invoke(cli_module.app, [str(tmp_path)])

    assert result.exit_code == 0
    assert sorted(processed) == ["a.pdf", "b.PDF", "c.pdf"]
    assert "测试甲方" in result.stdout


def test_collect_pdf_files_sorted_and_filtered(tmp_path):
    (tmp_path / "z.pdf").write_text("x")
    (tmp_path / "a.PDF").write_text("x")
    (tmp_path / "readme.md").write_text("x")

    assert [Path(p).name for p in collect_pdf_files(str(tmp_path))] == ["a.PDF", "z.pdf"]


def test_invalid_format_exits_nonzero():
    result = runner.invoke(cli_module.app, ["contract.pdf", "--format", "xml"])
    assert result.exit_code == 2
    assert "无效的输出格式" in result.stdout


def test_csv_without_output_exits_nonzero():
    result = runner.invoke(cli_module.app, ["contract.pdf", "--format", "csv"])
    assert result.exit_code == 2
    assert "--output" in result.stdout


def test_display_table_escapes_markup(monkeypatch):
    console = Console(file=io.StringIO(), force_terminal=False, width=120)
    monkeypatch.setattr(cli_module, "console", console)

    cli_module.display_table([
        ContractEntity(
            party_a="北京[/red]科技",
            party_b="上海[bold]贸易",
            source_file="contract[red].pdf",
        )
    ])

    output = console.file.getvalue()
    assert "北京[/red]科技" in output
    assert "contract[red].pdf" in output

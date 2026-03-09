import typer
from pathlib import Path
from typing import List
from rich.console import Console
from rich.table import Table
from rich.progress import track
from .core import ContractExtractor
from .utils import validate_pdf, export_to_csv, export_to_json

app = typer.Typer(help="合同实体提取工具")
console = Console()


def display_table(entities: List):
    """使用Rich显示提取结果表格"""
    table = Table(title="合同实体提取结果", show_header=True, header_style="bold magenta")
    table.add_column("文件名", style="cyan")
    table.add_column("甲方", style="green")
    table.add_column("乙方", style="green")
    table.add_column("金额", style="yellow")
    table.add_column("签订日期", style="blue")
    table.add_column("违约金", style="red")

    for entity in entities:
        table.add_row(
            Path(entity.source_file).name if entity.source_file else "-",
            entity.party_a or "-",
            entity.party_b or "-",
            entity.amount or "-",
            entity.contract_date or "-",
            entity.penalty_rate or "-",
        )

    console.print(table)


@app.command()
def extract(
    files: List[Path] = typer.Argument(..., help="PDF文件路径"),
    output: Path = typer.Option(None, "--output", "-o", help="导出文件路径"),
    format: str = typer.Option("table", "--format", "-f", help="输出格式: table/csv/json"),
):
    """从PDF合同中提取实体信息"""

    # 验证文件
    valid_files = []
    for file in files:
        if validate_pdf(str(file)):
            valid_files.append(str(file))
        else:
            console.print(f"[red]跳过无效文件: {file}[/red]")

    if not valid_files:
        console.print("[red]没有有效的PDF文件[/red]")
        raise typer.Exit(1)

    # 提取实体
    extractor = ContractExtractor()
    entities = []

    for file_path in track(valid_files, description="处理中..."):
        try:
            entity = extractor.process_file(file_path)
            entities.append(entity)
        except Exception as e:
            console.print(f"[red]处理文件 {file_path} 时出错: {e}[/red]")

    # 输出结果
    if format == "table":
        display_table(entities)
    elif format == "csv" and output:
        export_to_csv(entities, str(output))
        console.print(f"[green]已导出到: {output}[/green]")
    elif format == "json" and output:
        export_to_json(entities, str(output))
        console.print(f"[green]已导出到: {output}[/green]")
    else:
        console.print("[red]无效的格式或缺少输出路径[/red]")


if __name__ == "__main__":
    app()

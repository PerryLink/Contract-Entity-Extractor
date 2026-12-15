import typer
from pathlib import Path
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.progress import track
from rich.markup import escape
from .core import ContractExtractor
from .utils import validate_pdf, collect_pdf_files, export_to_csv, export_to_json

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
            escape(Path(entity.source_file).name if entity.source_file else "-"),
            escape(entity.party_a or "-"),
            escape(entity.party_b or "-"),
            escape(entity.amount or "-"),
            escape(entity.contract_date or "-"),
            escape(entity.penalty_rate or "-"),
        )

    console.print(table)


@app.command()
def extract(
    files: List[Path] = typer.Argument(..., help="PDF文件路径或目录"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="导出文件路径"),
    format: str = typer.Option("table", "--format", "-f", help="输出格式: table/csv/json"),
):
    """从PDF合同中提取实体信息"""

    if format not in ("table", "csv", "json"):
        console.print(
            f"[red]无效的输出格式: {escape(format)}（可选: table/csv/json）[/red]"
        )
        raise typer.Exit(2)

    if format in ("csv", "json") and not output:
        console.print(f"[red]输出格式 {format} 需要指定 --output[/red]")
        raise typer.Exit(2)

    # 验证文件
    valid_files = []
    for input_path in files:
        if input_path.is_dir():
            found = collect_pdf_files(str(input_path))
            if found:
                valid_files.extend(found)
            else:
                console.print(
                    f"[yellow]目录中没有PDF文件: {escape(str(input_path))}[/yellow]"
                )
        elif validate_pdf(str(input_path)):
            valid_files.append(str(input_path))
        else:
            console.print(f"[red]跳过无效文件: {escape(str(input_path))}[/red]")

    # 同一文件可能被目录和显式参数重复列出。
    valid_files = list(dict.fromkeys(valid_files))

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
            console.print(
                f"[red]处理文件 {escape(file_path)} 时出错: {escape(str(e))}[/red]"
            )

    # 输出结果
    if format == "table":
        display_table(entities)
    elif format == "csv":
        export_to_csv(entities, str(output))
        console.print(f"[green]已导出到: {escape(str(output))}[/green]")
    else:  # json (validated above)
        export_to_json(entities, str(output))
        console.print(f"[green]已导出到: {escape(str(output))}[/green]")


if __name__ == "__main__":
    app()

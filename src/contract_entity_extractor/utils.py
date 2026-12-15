import json
import csv
from pathlib import Path
from typing import List
from .models import ContractEntity


def validate_pdf(file_path: str) -> bool:
    """验证文件是否为有效的PDF"""
    path = Path(file_path)
    return path.exists() and path.suffix.lower() == '.pdf'


def collect_pdf_files(directory: str) -> List[str]:
    """递归收集目录下的 PDF 文件，按路径排序返回。"""
    root = Path(directory)
    if not root.is_dir():
        return []
    return sorted(
        str(path)
        for path in root.rglob('*')
        if path.is_file() and path.suffix.lower() == '.pdf'
    )


def export_to_csv(entities: List[ContractEntity], output_path: str):
    """导出为CSV文件"""
    with open(output_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['文件名', '甲方', '乙方', '金额', '签订日期', '生效日期', '终止日期', '违约金', '合同编号'])
        for entity in entities:
            writer.writerow([
                Path(entity.source_file).name if entity.source_file else '-',
                entity.party_a or '-',
                entity.party_b or '-',
                entity.amount or '-',
                entity.contract_date or '-',
                entity.start_date or '-',
                entity.end_date or '-',
                entity.penalty_rate or '-',
                entity.contract_number or '-',
            ])


def export_to_json(entities: List[ContractEntity], output_path: str):
    """导出为JSON文件"""
    data = []
    for entity in entities:
        data.append({
            '文件名': Path(entity.source_file).name if entity.source_file else None,
            '甲方': entity.party_a,
            '乙方': entity.party_b,
            '金额': entity.amount,
            '签订日期': entity.contract_date,
            '生效日期': entity.start_date,
            '终止日期': entity.end_date,
            '违约金': entity.penalty_rate,
            '合同编号': entity.contract_number,
        })
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

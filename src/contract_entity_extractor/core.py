import pdfplumber
from pathlib import Path
from typing import List
from .models import ContractEntity
from . import patterns


class ContractExtractor:
    """合同实体提取器"""

    def extract_text(self, pdf_path: str) -> str:
        """从PDF提取文本"""
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text

    def _extract_field(self, text: str, pattern_list: List) -> str:
        """使用正则模式列表提取字段"""
        for pattern in pattern_list:
            match = pattern.search(text)
            if match:
                return match.group(1).strip()
        return None

    def extract_entities(self, text: str, source_file: str) -> ContractEntity:
        """从文本中提取实体"""
        return ContractEntity(
            party_a=self._extract_field(text, patterns.PARTY_A_PATTERNS),
            party_b=self._extract_field(text, patterns.PARTY_B_PATTERNS),
            amount=self._extract_field(text, patterns.AMOUNT_PATTERNS),
            contract_date=self._extract_field(text, patterns.CONTRACT_DATE_PATTERNS),
            start_date=self._extract_field(text, patterns.START_DATE_PATTERNS),
            end_date=self._extract_field(text, patterns.END_DATE_PATTERNS),
            penalty_rate=self._extract_field(text, patterns.PENALTY_PATTERNS),
            contract_number=self._extract_field(text, patterns.CONTRACT_NUMBER_PATTERNS),
            source_file=source_file,
        )

    def process_file(self, pdf_path: str) -> ContractEntity:
        """处理单个PDF文件"""
        text = self.extract_text(pdf_path)
        return self.extract_entities(text, pdf_path)

    def process_batch(self, pdf_paths: List[str]) -> List[ContractEntity]:
        """批量处理多个PDF文件"""
        return [self.process_file(path) for path in pdf_paths]

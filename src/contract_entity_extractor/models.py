from dataclasses import dataclass
from typing import Optional


@dataclass
class ContractEntity:
    """合同实体数据类"""
    party_a: Optional[str] = None
    party_b: Optional[str] = None
    amount: Optional[str] = None
    contract_date: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    penalty_rate: Optional[str] = None
    contract_number: Optional[str] = None
    source_file: Optional[str] = None

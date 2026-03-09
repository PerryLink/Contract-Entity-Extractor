import pytest
from contract_entity_extractor.core import ContractExtractor
from contract_entity_extractor.models import ContractEntity


def test_extract_entities():
    extractor = ContractExtractor()
    text = """
    合同编号：ABC-2024-001
    甲方：北京科技有限公司
    乙方：上海贸易有限公司
    合同金额：500万元
    签订日期：2024年1月1日
    违约金：20%
    """

    entity = extractor.extract_entities(text, "test.pdf")

    assert entity.party_a == "北京科技有限公司"
    assert entity.party_b == "上海贸易有限公司"
    assert "500万" in entity.amount
    assert entity.contract_date == "2024年1月1日"
    assert "20" in entity.penalty_rate
    assert entity.contract_number == "ABC-2024-001"


def test_extract_entities_missing_fields():
    extractor = ContractExtractor()
    text = "甲方：测试公司"

    entity = extractor.extract_entities(text, "test.pdf")

    assert entity.party_a == "测试公司"
    assert entity.party_b is None
    assert entity.amount is None

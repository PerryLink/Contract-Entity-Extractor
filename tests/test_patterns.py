import pytest
from contract_entity_extractor.patterns import (
    PARTY_A_PATTERNS, PARTY_B_PATTERNS, AMOUNT_PATTERNS,
    CONTRACT_DATE_PATTERNS, PENALTY_PATTERNS, CONTRACT_NUMBER_PATTERNS
)


def test_party_a_extraction():
    text = "甲方：北京科技有限公司"
    for pattern in PARTY_A_PATTERNS:
        match = pattern.search(text)
        if match:
            assert match.group(1).strip() == "北京科技有限公司"
            break


def test_party_b_extraction():
    text = "乙方：上海贸易有限公司"
    for pattern in PARTY_B_PATTERNS:
        match = pattern.search(text)
        if match:
            assert match.group(1).strip() == "上海贸易有限公司"
            break


def test_amount_extraction():
    text = "合同金额：500万元"
    for pattern in AMOUNT_PATTERNS:
        match = pattern.search(text)
        if match:
            assert "500万" in match.group(1)
            break


def test_date_extraction():
    text = "签订日期：2024年1月1日"
    for pattern in CONTRACT_DATE_PATTERNS:
        match = pattern.search(text)
        if match:
            assert match.group(1) == "2024年1月1日"
            break


def test_penalty_extraction():
    text = "违约金：20%"
    for pattern in PENALTY_PATTERNS:
        match = pattern.search(text)
        if match:
            assert "20" in match.group(1)
            break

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


def test_party_names_keep_spaces():
    """英文/多词公司名不应在第一个空格处被截断。"""
    text_a = "甲方：Acme Corp Ltd\n"
    match = PARTY_A_PATTERNS[0].search(text_a)
    assert match is not None
    assert match.group(1).strip() == "Acme Corp Ltd"

    text_b = "乙方：Beta Holdings Inc\n"
    match = PARTY_B_PATTERNS[0].search(text_b)
    assert match is not None
    assert match.group(1).strip() == "Beta Holdings Inc"


def test_party_name_stops_before_parenthesis():
    """公司名后的括号说明不应被吞入。"""
    match = PARTY_A_PATTERNS[0].search("甲方：Acme Corp Ltd（以下简称甲方）\n")
    assert match is not None
    assert match.group(1).strip() == "Acme Corp Ltd"


def test_contract_date_does_not_capture_unrelated_dates():
    """兜底日期模式不应把生效/终止日期抓成签订日期。"""
    for pattern in CONTRACT_DATE_PATTERNS:
        assert pattern.search("生效日期：2024年2月1日") is None


def test_contract_date_contextual_fallback():
    """带签订上下文的日期仍可被兜底提取。"""
    for text, expected in [
        ("本合同于2023年5月6日签订", "2023年5月6日"),
        ("签订日期为2024年1月15日", "2024年1月15日"),
    ]:
        found = None
        for pattern in CONTRACT_DATE_PATTERNS:
            match = pattern.search(text)
            if match:
                found = match.group(1)
                break
        assert found == expected

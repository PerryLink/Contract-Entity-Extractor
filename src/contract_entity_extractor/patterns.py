import re

# 甲方/乙方提取模式
PARTY_A_PATTERNS = [
    re.compile(r'甲方[：:]\s*([^\n（(]+?)(?:\s|$|（|\(|甲方)'),
    re.compile(r'甲方名称[：:]\s*([^\n]+?)(?:\s|$)'),
    re.compile(r'甲\s*方[：:]\s*([^\n]+?)(?:\s|$)'),
]

PARTY_B_PATTERNS = [
    re.compile(r'乙方[：:]\s*([^\n（(]+?)(?:\s|$|（|\(|乙方)'),
    re.compile(r'乙方名称[：:]\s*([^\n]+?)(?:\s|$)'),
    re.compile(r'乙\s*方[：:]\s*([^\n]+?)(?:\s|$)'),
]

# 金额提取模式
AMOUNT_PATTERNS = [
    re.compile(r'合同金额[：:]\s*([^\n]+?)(?:元|$)'),
    re.compile(r'总价[：:]\s*(?:人民币)?([^\n]+?)(?:元|$)'),
    re.compile(r'金额[：:]\s*([^\n]+?)(?:元|$)'),
]

# 日期提取模式
CONTRACT_DATE_PATTERNS = [
    re.compile(r'签订日期[：:]\s*(\d{4}年\d{1,2}月\d{1,2}日)'),
    re.compile(r'签订日期[：:]\s*(\d{4}[-/]\d{1,2}[-/]\d{1,2})'),
    re.compile(r'(\d{4}年\d{1,2}月\d{1,2}日)'),
]

START_DATE_PATTERNS = [
    re.compile(r'生效日期[：:]\s*(\d{4}年\d{1,2}月\d{1,2}日)'),
    re.compile(r'生效日期[：:]\s*(\d{4}[-/]\d{1,2}[-/]\d{1,2})'),
]

END_DATE_PATTERNS = [
    re.compile(r'终止日期[：:]\s*(\d{4}年\d{1,2}月\d{1,2}日)'),
    re.compile(r'终止日期[：:]\s*(\d{4}[-/]\d{1,2}[-/]\d{1,2})'),
    re.compile(r'有效期至[：:]\s*(\d{4}年\d{1,2}月\d{1,2}日)'),
]

# 违约金提取模式
PENALTY_PATTERNS = [
    re.compile(r'违约金[：:]\s*(\d+(?:\.\d+)?%?)'),
    re.compile(r'违约责任.*?(\d+(?:\.\d+)?%?)'),
]

# 合同编号提取模式
CONTRACT_NUMBER_PATTERNS = [
    re.compile(r'合同编号[：:]\s*([^\n]+?)(?:\s|$)'),
    re.compile(r'编号[：:]\s*([^\n]+?)(?:\s|$)'),
]

# tests/test_validator.py
import pytest
from scripts.validator import Validator

def test_validate_analysis_result():
    validator = Validator()
    valid_result = {
        "dailySummary": "测试摘要",
        "topPicks": [{"title": "测试推荐", "platform": "测试", "opportunityScore": 80}],
        "platformInsights": {"douyin": "洞察"},
        "contentAngles": "角度",
        "riskNotes": "风险"
    }
    
    assert validator.validate(valid_result) == True

def test_validate_invalid_result():
    validator = Validator()
    invalid_result = {"missing": "fields"}
    
    assert validator.validate(invalid_result) == False
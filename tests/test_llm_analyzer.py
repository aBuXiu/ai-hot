# tests/test_llm_analyzer.py
import pytest
from scripts.llm_analyzer import LlmAnalyzer

def test_analyzer_initialization():
    analyzer = LlmAnalyzer("test_api_key", "test_model")
    assert analyzer.api_key == "test_api_key"
    assert analyzer.model == "test_model"

def test_analyze_data():
    analyzer = LlmAnalyzer("test_api_key", "test_model")
    sample_data = {
        "douyin": [{"title": "AI测试视频", "likes": 1000}],
        "xiaohongshu": [{"title": "AI测试笔记", "likes": 500}],
        "wechat": [{"title": "AI测试文章", "readCount": 10000}]
    }
    
    # 模拟LLM分析
    result = analyzer.analyze(sample_data)
    assert "dailySummary" in result
    assert "topPicks" in result
    assert "platformInsights" in result
# tests/test_redfox_collector.py
import pytest
from unittest.mock import patch, MagicMock
from scripts.redfox_collector import RedFoxCollector

def test_collector_initialization():
    collector = RedFoxCollector("test_api_key")
    assert collector.api_key == "test_api_key"
    assert collector.base_url == "https://redfox.hk"

def test_search_wechat_articles():
    collector = RedFoxCollector("test_api_key")
    
    # 模拟API响应
    mock_response = {
        "code": 2000,
        "msg": "成功",
        "data": {
            "total": 10,
            "hasMore": True,
            "list": [
                {
                    "title": "测试文章",
                    "author": "测试作者",
                    "readCount": 100001,
                    "likeCount": 606,
                    "commentCount": 3,
                    "shareCount": 2613,
                    "publishTime": "2026-06-07 18:00:00",
                    "workUrl": "https://mp.weixin.qq.com/s/xxx"
                }
            ]
        }
    }
    
    with patch.object(collector, '_make_request', return_value=mock_response):
        result = collector.search_wechat_articles("AI", limit=5)
        assert "list" in result
        assert len(result["list"]) <= 5
        assert result["list"][0]["title"] == "测试文章"
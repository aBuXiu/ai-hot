# scripts/redfox_collector.py
import json
import urllib.request
import urllib.parse
import time
from typing import Dict, List, Any

class RedFoxCollector:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://redfox.hk"
        self.delay = 0.2  # API调用间隔
    
    def _make_request(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        headers = {
            "Content-Type": "application/json",
            "X-API-KEY": self.api_key
        }
        
        req = urllib.request.Request(
            url,
            data=json.dumps(data).encode('utf-8'),
            headers=headers,
            method='POST'
        )
        
        try:
            with urllib.request.urlopen(req) as response:
                return json.loads(response.read().decode('utf-8'))
        except Exception as e:
            print(f"API request failed: {e}")
            return {"code": 500, "msg": str(e), "data": {"list": []}}
    
    def search_wechat_articles(self, keyword: str, limit: int = 5) -> Dict[str, Any]:
        data = {
            "keyword": keyword,
            "offset": 0,
            "sortType": "_4",  # 按阅读数倒序
            "limit": limit
        }
        
        result = self._make_request("/story/api/gzhData/searchArticle", data)
        time.sleep(self.delay)
        
        return result.get("data", {"list": []})
    
    def search_wechat_accounts(self, keyword: str, limit: int = 5) -> Dict[str, Any]:
        data = {
            "keyword": keyword,
            "offset": 0,
            "limit": limit
        }
        
        result = self._make_request("/story/api/gzhData/searchAccount", data)
        time.sleep(self.delay)
        
        return result.get("data", {"list": []})
    
    def search_xiaohongshu_notes(self, keyword: str, limit: int = 5) -> Dict[str, Any]:
        data = {
            "keyword": keyword,
            "offset": 0,
            "limit": limit
        }
        
        result = self._make_request("/story/api/xhsData/searchNote", data)
        time.sleep(self.delay)
        
        return result.get("data", {"list": []})
    
    def search_douyin_videos(self, keyword: str, limit: int = 5) -> Dict[str, Any]:
        data = {
            "keyword": keyword,
            "offset": 0,
            "limit": limit
        }
        
        result = self._make_request("/story/api/dyData/searchVideo", data)
        time.sleep(self.delay)
        
        return result.get("data", {"list": []})
    
    def get_douyin_video_detail(self, video_id: str) -> Dict[str, Any]:
        data = {"videoId": video_id}
        
        result = self._make_request("/story/api/dyData/queryWork", data)
        time.sleep(self.delay)
        
        return result.get("data", {})
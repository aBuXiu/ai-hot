# scripts/llm_analyzer.py
import json
from typing import Dict, Any, List

class LlmAnalyzer:
    def __init__(self, api_key: str, model: str = "deepseek-v4-pro"):
        self.api_key = api_key
        self.model = model
        self.base_url = "https://api.deepseek.com"  # 默认DeepSeek API
    
    def analyze(self, platform_data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
        """分析三平台数据，生成结构化报告"""
        
        # 构建提示词
        prompt = self._build_analysis_prompt(platform_data)
        
        # 调用LLM（这里简化处理，实际需要调用API）
        # 在真实实现中，这里会调用OpenAI-compatible API
        analysis_result = self._call_llm(prompt)
        
        return analysis_result
    
    def _build_analysis_prompt(self, platform_data: Dict[str, List[Dict[str, Any]]]) -> str:
        prompt = """你是一个AI热点分析专家。请分析以下三个平台的AI相关数据，生成结构化分析报告。

## 抖音数据
"""
        for item in platform_data.get("douyin", []):
            prompt += f"- {item.get('title', '无标题')}: 点赞{item.get('likes', 0)}，评论{item.get('comments', 0)}\n"
        
        prompt += "\n## 小红书数据\n"
        for item in platform_data.get("xiaohongshu", []):
            prompt += f"- {item.get('title', '无标题')}: 点赞{item.get('likes', 0)}，收藏{item.get('collects', 0)}\n"
        
        prompt += "\n## 公众号数据\n"
        for item in platform_data.get("wechat", []):
            prompt += f"- {item.get('title', '无标题')}: 阅读{item.get('readCount', 0)}，点赞{item.get('likeCount', 0)}\n"
        
        prompt += """
请生成以下JSON格式的分析结果：
{
    "dailySummary": "今日AI热点概述",
    "topPicks": [
        {
            "title": "推荐标题",
            "platform": "平台",
            "opportunityScore": 85,
            "contentAngle": "内容角度建议",
            "riskNote": "风险提示"
        }
    ],
    "platformInsights": {
        "douyin": "抖音平台洞察",
        "xiaohongshu": "小红书平台洞察",
        "wechat": "公众号平台洞察"
    },
    "contentAngles": "整体内容切入角度",
    "riskNotes": "整体风险提醒"
}
"""
        return prompt
    
    def _call_llm(self, prompt: str) -> Dict[str, Any]:
        """调用LLM API（简化版本）"""
        # 这里应该调用真实的LLM API
        # 由于没有API密钥，返回模拟数据
        return {
            "dailySummary": "今日AI热点主要集中在大模型应用和AI工具使用方面",
            "topPicks": [
                {
                    "title": "AI工具使用技巧",
                    "platform": "公众号",
                    "opportunityScore": 85,
                    "contentAngle": "拆解AI工具的实际应用场景",
                    "riskNote": "注意工具版本更新频繁"
                }
            ],
            "platformInsights": {
                "douyin": "抖音AI内容以教程类为主",
                "xiaohongshu": "小红书AI笔记以实用技巧为主",
                "wechat": "公众号AI文章以深度分析为主"
            },
            "contentAngles": "从实用角度切入，提供可操作的AI使用指南",
            "riskNotes": "注意AI技术更新快，内容需要及时更新"
        }
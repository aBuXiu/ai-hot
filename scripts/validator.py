# scripts/validator.py
from typing import Dict, Any

class Validator:
    def validate(self, data: Dict[str, Any]) -> bool:
        """验证分析结果是否符合要求"""
        required_fields = [
            "dailySummary",
            "topPicks",
            "platformInsights",
            "contentAngles",
            "riskNotes"
        ]
        
        # 检查必填字段
        for field in required_fields:
            if field not in data:
                return False
        
        # 检查字段类型
        if not isinstance(data["dailySummary"], str):
            return False
        if not isinstance(data["topPicks"], list):
            return False
        if not isinstance(data["platformInsights"], dict):
            return False
        if not isinstance(data["contentAngles"], str):
            return False
        if not isinstance(data["riskNotes"], str):
            return False
        
        # 检查topPicks结构
        for pick in data["topPicks"]:
            required_pick_fields = ["title", "platform", "opportunityScore"]
            for field in required_pick_fields:
                if field not in pick:
                    return False
        
        return True
    
    def fix_invalid_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """修复无效数据，填充默认值"""
        fixed = data.copy()
        
        # 填充缺失字段
        if "dailySummary" not in fixed:
            fixed["dailySummary"] = "暂无摘要"
        if "topPicks" not in fixed:
            fixed["topPicks"] = []
        if "platformInsights" not in fixed:
            fixed["platformInsights"] = {}
        if "contentAngles" not in fixed:
            fixed["contentAngles"] = "暂无角度建议"
        if "riskNotes" not in fixed:
            fixed["riskNotes"] = "暂无风险提醒"
        
        return fixed
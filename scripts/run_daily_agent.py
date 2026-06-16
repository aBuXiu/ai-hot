# scripts/run_daily_agent.py
import os
import json
import sys
from pathlib import Path
from datetime import datetime

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from scripts.skill_loader import SkillLoader
from scripts.redfox_collector import RedFoxCollector
from scripts.llm_analyzer import LlmAnalyzer
from scripts.validator import Validator
from scripts.site_builder import SiteBuilder

class DailyAgentRunner:
    def __init__(self):
        self.skills_dir = project_root / "skills"
        self.dist_dir = project_root / "dist"
        
        # 从环境变量获取配置
        self.redfox_api_key = os.getenv("REDFOX_API_KEY", "")
        self.llm_api_key = os.getenv("LLM_API_KEY", "")
        self.llm_model = os.getenv("LLM_MODEL", "deepseek-v4-pro")
    
    def run(self):
        """执行每日数据采集和分析"""
        print(f"[{datetime.now()}] 开始执行AI-Hot数据采集...")
        
        # 1. 加载技能
        print("1. 加载技能配置...")
        skill_loader = SkillLoader(self.skills_dir)
        skills = skill_loader.load_all()
        print(f"   加载了 {len(skills)} 个技能")
        
        # 2. 采集数据
        print("2. 采集三平台数据...")
        collector = RedFoxCollector(self.redfox_api_key)
        platform_data = self._collect_data(collector, skills)
        
        # 3. LLM分析
        print("3. 执行LLM分析...")
        analyzer = LlmAnalyzer(self.llm_api_key, self.llm_model)
        analysis_result = analyzer.analyze(platform_data)
        
        # 4. 校验数据
        print("4. 校验分析结果...")
        validator = Validator()
        if not validator.validate(analysis_result):
            print("   分析结果校验失败，使用默认数据")
            analysis_result = validator.fix_invalid_data(analysis_result)
        
        # 5. 生成站点
        print("5. 生成静态网站...")
        builder = SiteBuilder(self.dist_dir)
        builder.build(analysis_result)
        
        print(f"[{datetime.now()}] 数据采集和分析完成！")
        print(f"   输出目录：{self.dist_dir}")
        
        return analysis_result
    
    def _collect_data(self, collector: RedFoxCollector, skills: dict) -> dict:
        """采集三平台数据"""
        platform_data = {
            "douyin": [],
            "xiaohongshu": [],
            "wechat": []
        }
        
        # 采集抖音数据
        try:
            print("   采集抖音数据...")
            douyin_data = collector.search_douyin_videos("AI", limit=5)
            platform_data["douyin"] = douyin_data.get("list", [])
            print(f"   抖音采集到 {len(platform_data['douyin'])} 条数据")
        except Exception as e:
            print(f"   抖音采集失败：{e}")
        
        # 采集小红书数据
        try:
            print("   采集小红书数据...")
            xiaohongshu_data = collector.search_xiaohongshu_notes("AI", limit=5)
            platform_data["xiaohongshu"] = xiaohongshu_data.get("list", [])
            print(f"   小红书采集到 {len(platform_data['xiaohongshu'])} 条数据")
        except Exception as e:
            print(f"   小红书采集失败：{e}")
        
        # 采集公众号数据
        try:
            print("   采集公众号数据...")
            wechat_data = collector.search_wechat_articles("AI", limit=5)
            platform_data["wechat"] = wechat_data.get("list", [])
            print(f"   公众号采集到 {len(platform_data['wechat'])} 条数据")
        except Exception as e:
            print(f"   公众号采集失败：{e}")
        
        return platform_data

def main():
    runner = DailyAgentRunner()
    result = runner.run()
    
    # 输出结果摘要
    print("\n=== 采集结果摘要 ===")
    print(f"抖音：{len(result.get('topPicks', []))} 条推荐")
    print(f"小红书：{len(result.get('platformInsights', {}).get('xiaohongshu', ''))} 条洞察")
    print(f"公众号：{len(result.get('platformInsights', {}).get('wechat', ''))} 条洞察")

if __name__ == "__main__":
    main()
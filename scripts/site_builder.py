# scripts/site_builder.py
import json
import shutil
from pathlib import Path
from datetime import datetime

class SiteBuilder:
    def __init__(self, dist_dir: str):
        self.dist_dir = Path(dist_dir)
        self.data_dir = self.dist_dir / "data"
        self.archive_dir = self.dist_dir / "archive"
    
    def build(self, analysis_data: dict):
        """生成静态网站"""
        # 创建目录
        self.dist_dir.mkdir(parents=True, exist_ok=True)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.archive_dir.mkdir(parents=True, exist_ok=True)
        
        # 保存latest.json
        with open(self.data_dir / "latest.json", 'w', encoding='utf-8') as f:
            json.dump(analysis_data, f, ensure_ascii=False, indent=2)
        
        # 归档到日期文件
        today = datetime.now().strftime("%Y-%m-%d")
        archive_file = self.archive_dir / f"{today}.json"
        with open(archive_file, 'w', encoding='utf-8') as f:
            json.dump(analysis_data, f, ensure_ascii=False, indent=2)
        
        # 生成HTML
        self._generate_html(analysis_data)
    
    def _generate_html(self, data: dict):
        """生成index.html"""
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI-Hot：AI热点雷达</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <h1>AI-Hot：AI热点雷达</h1>
        <p class="date">数据更新时间：{datetime.now().strftime("%Y-%m-%d %H:%M")}</p>
    </header>
    
    <main>
        <section class="summary">
            <h2>每日摘要</h2>
            <p>{data.get('dailySummary', '暂无摘要')}</p>
        </section>
        
        <section class="top-picks">
            <h2>Agent精选推荐</h2>
            <div class="picks-grid">
                {self._render_top_picks(data.get('topPicks', []))}
            </div>
        </section>
        
        <section class="platforms">
            <h2>平台洞察</h2>
            <div class="platform-cards">
                {self._render_platform_insights(data.get('platformInsights', {}))}
            </div>
        </section>
        
        <section class="content-angles">
            <h2>内容角度建议</h2>
            <p>{data.get('contentAngles', '暂无建议')}</p>
        </section>
        
        <section class="risk-notes">
            <h2>风险提醒</h2>
            <p>{data.get('riskNotes', '暂无风险提醒')}</p>
        </section>
    </main>
    
    <script src="app.js"></script>
</body>
</html>"""
        
        with open(self.dist_dir / "index.html", 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def _render_top_picks(self, picks: list) -> str:
        if not picks:
            return "<p>暂无推荐</p>"
        
        html = ""
        for pick in picks:
            html += f"""
            <div class="pick-card">
                <h3>{pick.get('title', '无标题')}</h3>
                <p class="platform">平台：{pick.get('platform', '未知')}</p>
                <p class="score">机会评分：{pick.get('opportunityScore', 0)}</p>
                <p class="angle">内容角度：{pick.get('contentAngle', '无')}</p>
                <p class="risk">风险提示：{pick.get('riskNote', '无')}</p>
            </div>"""
        return html
    
    def _render_platform_insights(self, insights: dict) -> str:
        if not insights:
            return "<p>暂无平台洞察</p>"
        
        html = ""
        platform_names = {
            "douyin": "抖音",
            "xiaohongshu": "小红书",
            "wechat": "公众号"
        }
        
        for platform, insight in insights.items():
            platform_name = platform_names.get(platform, platform)
            html += f"""
            <div class="platform-card">
                <h3>{platform_name}</h3>
                <p>{insight}</p>
            </div>"""
        return html
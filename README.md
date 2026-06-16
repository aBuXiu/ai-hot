# AI-Hot：AI热点雷达平台

基于红狐数据API，自动采集抖音、小红书、公众号AI相关热点数据，使用LLM分析生成每日热点报告。

## 功能特性

- 每日自动采集三个平台的AI热点数据
- LLM结构化分析，生成机会评分
- 静态网站展示每日热点报告
- 在线API查询功能
- GitHub Actions每日自动化

## 技术栈

- Python 3.11+
- OpenAI-compatible API
- HTML/CSS/JS
- GitHub Actions
- GitHub Pages

## 快速开始

1. 克隆仓库
2. 安装依赖：`pip install -r requirements.txt`
3. 配置环境变量（见.env.example）
4. 运行：`python scripts/run_daily_agent.py`

## 部署

项目通过GitHub Actions自动部署到GitHub Pages。
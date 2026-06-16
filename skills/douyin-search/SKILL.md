# 抖音搜索技能

## 概述
搜索抖音平台AI相关的热门作品，获取点赞数、评论数、分享数等完整互动数据。

## 功能
- 关键词搜索抖音热门作品
- 获取作品详情（点赞、评论、分享、收藏）
- 支持泛化词自动扩展为多个细分关键词

## API调用
使用红狐数据API：
- 搜索接口：`POST https://redfox.hk/story/api/douyin/searchWork`
- 详情接口：`POST https://redfox.hk/story/api/douyin/queryWork`

## 关键词配置
默认关键词：AI
扩展关键词：AI工具、AI编程、AI智能体、Agent、大模型

## 输出格式
返回JSON数组，每条包含：
- title: 作品标题
- author: 作者信息
- likeCount: 点赞数
- commentCount: 评论数
- shareCount: 分享数
- collectCount: 收藏数
- commentHotWords: 评论热词
- coverUrl: 封面图URL
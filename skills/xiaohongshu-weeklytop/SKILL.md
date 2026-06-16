# 小红书爆款笔记技能

## 概述
查询小红书平台过去7天各领域的爆款笔记，覆盖多个垂直分类。

## 功能
- 查询过去7天爆款笔记TOP50
- 支持25个垂直分类筛选
- 获取笔记完整互动数据

## API调用
使用红狐数据API：
- 查询接口：`POST https://redfox.hk/story/api/xhs/queryHotNotes`

## 关键词配置
默认关键词：AI工具、AI编程、AI智能体、Agent、大模型

## 输出格式
返回JSON数组，每条包含：
- title: 笔记标题
- author: 作者信息
- likeCount: 点赞数
- commentCount: 评论数
- shareCount: 分享数
- collectCount: 收藏数
- coverUrl: 封面图URL
- publishTime: 发布时间
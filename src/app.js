// src/app.js
document.addEventListener('DOMContentLoaded', function() {
    // 加载数据
    loadData();
    
    // 初始化查询卡片
    initQueryCards();
    
    // 初始化平台切换
    initPlatformTabs();
});

async function loadData() {
    try {
        const response = await fetch('data/latest.json');
        const data = await response.json();
        
        // 渲染摘要
        renderSummary(data.dailySummary);
        
        // 渲染精选推荐
        renderTopPicks(data.topPicks);
        
        // 渲染平台数据
        renderPlatformData(data);
        
    } catch (error) {
        console.error('加载数据失败:', error);
        document.getElementById('summary-content').textContent = '数据加载失败，请稍后重试';
    }
}

function renderSummary(summary) {
    const summaryElement = document.getElementById('summary-content');
    summaryElement.innerHTML = `<p>${summary}</p>`;
}

function renderTopPicks(picks) {
    const picksGrid = document.getElementById('picks-grid');
    
    if (!picks || picks.length === 0) {
        picksGrid.innerHTML = '<p>暂无推荐数据</p>';
        return;
    }
    
    picksGrid.innerHTML = picks.map(pick => `
        <div class="pick-card">
            <h3>${pick.title || '无标题'}</h3>
            <p><strong>平台：</strong>${pick.platform || '未知'}</p>
            <p><strong>机会评分：</strong>${pick.opportunityScore || 0}</p>
            <p><strong>内容角度：</strong>${pick.contentAngle || '无'}</p>
            <p><strong>风险提示：</strong>${pick.riskNote || '无'}</p>
        </div>
    `).join('');
}

function renderPlatformData(data) {
    // 默认显示抖音数据
    renderPlatform('douyin', data);
}

function renderPlatform(platform, data) {
    const platformContent = document.getElementById('platform-content');
    
    // 这里应该根据平台渲染不同的数据
    // 简化处理，显示平台洞察
    const insights = data.platformInsights || {};
    const insight = insights[platform] || '暂无数据';
    
    platformContent.innerHTML = `
        <div class="platform-insight">
            <h3>${getPlatformName(platform)}平台洞察</h3>
            <p>${insight}</p>
        </div>
    `;
}

function getPlatformName(platform) {
    const names = {
        'douyin': '抖音',
        'xiaohongshu': '小红书',
        'wechat': '公众号'
    };
    return names[platform] || platform;
}

function initPlatformTabs() {
    const tabBtns = document.querySelectorAll('.tab-btn');
    
    tabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            // 移除所有active类
            tabBtns.forEach(b => b.classList.remove('active'));
            
            // 添加active类到当前按钮
            this.classList.add('active');
            
            // 获取平台名称
            const platform = this.dataset.platform;
            
            // 加载对应平台数据
            loadPlatformData(platform);
        });
    });
}

async function loadPlatformData(platform) {
    try {
        const response = await fetch('data/latest.json');
        const data = await response.json();
        renderPlatform(platform, data);
    } catch (error) {
        console.error('加载平台数据失败:', error);
    }
}

function initQueryCards() {
    const queryCards = document.getElementById('query-cards');
    
    // 定义查询卡片
    const cards = [
        { title: '搜索公众号文章', endpoint: '/api/gzh/searchArticle', params: ['keyword'] },
        { title: '搜索公众号', endpoint: '/api/gzh/searchAccount', params: ['keyword'] },
        { title: '查询文章列表', endpoint: '/api/gzh/listArticles', params: ['accountId'] },
        { title: '查询文章详情', endpoint: '/api/gzh/articleDetail', params: ['url'] },
        { title: '查询公众号信息', endpoint: '/api/gzh/accountInfo', params: ['wechatId'] },
        { title: '查询作品详情', endpoint: '/api/gzh/workDetail', params: ['uuid'] },
        { title: '查询抖音作品', endpoint: '/api/dy/queryWork', params: ['videoId'] },
        { title: '查询抖音账号', endpoint: '/api/dy/accountInfo', params: ['accountId'] },
        { title: '查询小红书账号', endpoint: '/api/xhs/accountInfo', params: ['accountId'] }
    ];
    
    queryCards.innerHTML = cards.map(card => `
        <div class="query-card">
            <h3>${card.title}</h3>
            ${card.params.map(param => `
                <input type="text" placeholder="${param}" id="${param}-${card.endpoint}">
            `).join('')}
            <button onclick="executeQuery('${card.endpoint}', ${JSON.stringify(card.params)})">查询</button>
        </div>
    `).join('');
}

async function executeQuery(endpoint, params) {
    // 收集参数
    const paramValues = {};
    params.forEach(param => {
        const input = document.getElementById(`${param}-${endpoint}`);
        paramValues[param] = input ? input.value : '';
    });
    
    // 构建请求
    const url = new URL(endpoint, window.location.origin);
    Object.entries(paramValues).forEach(([key, value]) => {
        url.searchParams.append(key, value);
    });
    
    try {
        const response = await fetch(url);
        const data = await response.json();
        
        // 显示结果（简化处理）
        console.log('查询结果:', data);
        alert(`查询成功！请查看控制台输出。`);
        
    } catch (error) {
        console.error('查询失败:', error);
        alert('查询失败，请稍后重试');
    }
}
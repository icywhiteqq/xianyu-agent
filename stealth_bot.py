#!/usr/bin/env python3
"""闲鱼 Agent - 超级反检测版 v5"""
import asyncio
import random
import json
from pathlib import Path
from playwright.async_api import async_playwright

USER_DATA = '/root/.openclaw/workspace/xianyu-agent/browser-data'

# 真实浏览器 User-Agent
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
]

async def human_delay(min_sec=1.5, max_sec=4):
    await asyncio.sleep(random.uniform(min_sec, max_sec))

async def create_stealth_browser():
    """创建超级反检测浏览器"""
    pw = await async_playwright().start()
    
    ua = random.choice(USER_AGENTS)
    width = random.randint(1366, 1920)
    height = random.randint(768, 1080)
    
    # 启动浏览器
    browser = await pw.chromium.launch(
        headless=True,
        args=[
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-dev-shm-usage',
            '--disable-gpu',
            '--disable-blink-features=AutomationControlled',
            '--disable-features=IsolateOrigins,site-per-process',
            '--disable-web-security',
            '--disable-extensions',
            '--disable-plugins',
            '--single-process',
            '--window-size=1920,1080',
        ]
    )
    
    # 创建上下文
    ctx = await browser.new_context(
        viewport={'width': width, 'height': height},
        user_agent=ua,
        locale='zh-CN',
        timezone_id='Asia/Shanghai',
        permissions=['geolocation'],
        extra_http_headers={
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
            'Upgrade-Insecure-Requests': '1',
        },
    )
    
    # 注入反检测脚本
    await ctx.add_init_script("""
        // 移除 webdriver
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
            configurable: true
        });
        
        // 模拟真实 chrome
        window.chrome = { runtime: {} };
        
        // 修改 plugins
        Object.defineProperty(navigator, 'plugins', {
            get: () => [1, 2, 3, 4, 5],
            configurable: true
        });
        
        // 修改 languages
        Object.defineProperty(navigator, 'languages', {
            get: () => ['zh-CN', 'zh', 'en-US', 'en'],
            configurable: true
        });
        
        // 修改 hardware
        Object.defineProperty(navigator, 'hardwareConcurrency', {
            get: () => 8,
            configurable: true
        });
        
        Object.defineProperty(navigator, 'deviceMemory', {
            get: () => 8,
            configurable: true
        });
        
        // 模拟连接
        Object.defineProperty(navigator, 'connection', {
            get: () => ({
                downlink: 10,
                effectiveType: '4g',
                rtt: 50,
                saveData: false
            }),
            configurable: true
        });
        
        // 修改 platform
        Object.defineProperty(navigator, 'platform', {
            get: () => 'Win32',
            configurable: true
        });
        
        // 修改 permissions
        const originalQuery = window.navigator.permissions.query;
        window.navigator.permissions.query = (parameters) => (
            parameters.name === 'notifications' ?
                Promise.resolve({ state: Notification.permission }) :
                originalQuery(parameters)
        );
        
        // 移除自动化特征
        window.navigator.webdriver = undefined;
        
        // 模拟 screen
        Object.defineProperty(window, 'screen', {
            get: () => ({
                availWidth: 1920,
                availHeight: 1080,
                width: 1920,
                height: 1080,
                colorDepth: 24,
                pixelDepth: 24
            }),
            configurable: true
        });
        
        // 模拟 innerWidth/innerHeight
        Object.defineProperty(window, 'innerWidth', { get: () => 1920, configurable: true });
        Object.defineProperty(window, 'innerHeight', { get: () => 969, configurable: true });
        
        // 覆盖 toString
        window.navigator.__defineGetter__('toString', () => function() { return '[object Navigator]'; });
        
        // 修改 PermissionStatus
        if (window.PermissionStatus) {
            window.PermissionStatus.prototype.__defineGetter__('state', () => 'granted');
        }
    """)
    
    page = await ctx.new_page()
    
    # 设置默认超时
    page.set_default_timeout(30000)
    
    return pw, browser, ctx, page

async def test_xianyu():
    """测试闲鱼"""
    pw, browser, ctx, page = await create_stealth_browser()
    
    try:
        print('📍 访问闲鱼...')
        
        # 先访问搜索引擎，模拟真实用户
        await page.goto('https://www.baidu.com', wait_until='domcontentloaded')
        await human_delay(2, 4)
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/baidu_test.png')
        
        print('📍 从百度进入闲鱼...')
        # 模拟从百度搜索进入闲鱼
        await page.goto('https://2.taobao.com', wait_until='domcontentloaded')
        await human_delay(3, 5)
        
        # 随机滚动
        for _ in range(3):
            await page.evaluate(f'window.scrollBy(0, {random.randint(200, 500)})')
            await human_delay(0.8, 1.5)
        
        # 截图
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/result.png', full_page=True)
        
        title = await page.title()
        print(f'标题: {title}')
        
        # 检查内容
        text = await page.evaluate('document.body.innerText')
        
        if '异常' in text or '风险' in text:
            print('⚠️ 被风控拦截')
        elif '登录' in title or '登录' in text[:500]:
            print('⚠️ 需要登录')
        else:
            print('✅ 正常访问')
            
    except Exception as e:
        print(f'错误: {e}')
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/error.png')
    
    await ctx.close()
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(test_xianyu())
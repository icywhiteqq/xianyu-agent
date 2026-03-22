#!/usr/bin/env python3
"""闲鱼 Agent - 超级反检测版 v6"""
import asyncio
from playwright.async_api import async_playwright

USER_DATA = '/root/.openclaw/workspace/xianyu-agent/browser-data'

async def main():
    pw = await async_playwright().start()
    
    browser = await pw.chromium.launch_persistent_context(
        user_data_dir=USER_DATA,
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
            '--disable-background-networking',
            '--disable-default-apps',
            '--disable-sync',
            '--metrics-recording-only',
            '--no-first-run',
            '--safebrowsing-disable-auto-update',
        ],
        viewport={'width': 1920, 'height': 1080},
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
        locale='zh-CN',
        timezone_id='Asia/Shanghai',
        permissions=['geolocation', 'notifications'],
        ignore_https_errors=True,
    )
    
    page = await browser.new_page()
    
    # 超级反检测脚本
    await page.add_init_script("""
        // 移除 webdriver
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
            configurable: true,
            enumerable: true
        });
        
        // 模拟 chrome
        window.chrome = { 
            runtime: {}, 
            loadTimes: function() { return {}; }, 
            csi: function() { return {}; } 
        };
        
        // 修改 plugins
        Object.defineProperty(navigator, 'plugins', {
            get: () => [1, 2, 3, 4, 5],
            configurable: true,
            enumerable: true
        });
        
        // 修改 languages
        Object.defineProperty(navigator, 'languages', {
            get: () => ['zh-CN', 'zh', 'en-US', 'en'],
            configurable: true,
            enumerable: true
        });
        
        // 修改 hardware
        Object.defineProperty(navigator, 'hardwareConcurrency', {
            get: () => 8,
            configurable: true,
            enumerable: true
        });
        
        Object.defineProperty(navigator, 'deviceMemory', {
            get: () => 8,
            configurable: true,
            enumerable: true
        });
        
        // 修改 platform
        Object.defineProperty(navigator, 'platform', {
            get: () => 'Win32',
            configurable: true,
            enumerable: true
        });
        
        // 模拟网络连接
        Object.defineProperty(navigator, 'connection', {
            get: () => ({
                downlink: 10,
                effectiveType: '4g',
                rtt: 50,
                saveData: false,
                onchange: null,
                addEventListener: function() {},
                removeEventListener: function() {}
            }),
            configurable: true,
            enumerable: true
        });
        
        // 修改 permissions query
        const originalQuery = window.navigator.permissions.query;
        window.navigator.permissions.query = function(parameters) {
            if (parameters.name === 'notifications') {
                return Promise.resolve({ state: Notification.permission });
            }
            return originalQuery(parameters);
        };
        
        // 模拟 screen
        Object.defineProperty(window, 'screen', {
            get: () => ({
                availWidth: 1920,
                availHeight: 1040,
                width: 1920,
                height: 1080,
                colorDepth: 24,
                pixelDepth: 24,
                onchange: null
            }),
            configurable: true
        });
        
        // 模拟 innerWidth/Height
        Object.defineProperty(window, 'innerWidth', { 
            get: () => 1920, 
            configurable: true,
            enumerable: true 
        });
        Object.defineProperty(window, 'innerHeight', { 
            get: () => 969, 
            configurable: true,
            enumerable: true 
        });
        
        // 移除自动化特征
        window.navigator.webdriver = undefined;
        window.navigator.__proto__.webdriver = undefined;
        
        // 删除可能的自动化变量
        delete window.cdc_adoQPoasnfa80pfcLmcFG7XSYxfukn6GJ7FgQqDARymf8;
        delete window.clank;
        delete window.duplicate;
        delete window.firebug;
        
        // 覆盖 toString
        try {
            Object.defineProperty(navigator, 'toString', {
                get: function() { return function() { return '[object Navigator]'; }; },
                configurable: true
            });
        } catch(e) {}
        
        // 修改 PermissionStatus
        if (window.PermissionStatus) {
            try {
                Object.defineProperty(PermissionStatus.prototype, 'state', {
                    get: function() { return 'granted'; },
                    configurable: true
                });
            } catch(e) {}
        }
        
        // 模拟 document.hidden
        Object.defineProperty(document, 'hidden', {
            get: () => false,
            configurable: true
        });
        
        // 模拟 visibilityState
        Object.defineProperty(document, 'visibilityState', {
            get: () => 'visible',
            configurable: true
        });
    """)
    
    try:
        # 先访问淘宝
        print("📍 访问淘宝...")
        await page.goto('https://www.taobao.com', wait_until='domcontentloaded', timeout=30000)
        await asyncio.sleep(3)
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/taobao.png')
        
        # 再进入闲鱼
        print("📍 进入闲鱼...")
        await page.goto('https://2.taobao.com', wait_until='domcontentloaded', timeout=30000)
        await asyncio.sleep(4)
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/xianyu_v6.png', full_page=True)
        
        title = await page.title()
        print(f"标题: {title}")
        
        text = await page.evaluate('document.body.innerText')
        
        if '非法' in text or '异常' in text or '风险' in text or '保障' in text:
            print("⚠️ 被拦截")
            print(text[:300])
        else:
            print("✅ 正常")
            
            # 进入消息
            print("📍 进入消息...")
            await page.goto('https://2.taobao.com/im/', wait_until='domcontentloaded', timeout=30000)
            await asyncio.sleep(4)
            await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/msg_v6.png', full_page=True)
            
            msg_text = await page.evaluate('document.body.innerText')
            print("="*50)
            print("💬 消息:")
            print("="*50)
            print(msg_text[:3000])
        
    except Exception as e:
        print(f"错误: {e}")
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/error.png')
    
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(main())
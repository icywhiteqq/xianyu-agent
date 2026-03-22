#!/usr/bin/env python3
"""闲鱼 Agent - 查看消息"""
import asyncio
import random
from playwright.async_api import async_playwright

async def human_delay(min_sec=1, max_sec=3):
    await asyncio.sleep(random.uniform(min_sec, max_sec))

async def create_stealth_browser():
    pw = await async_playwright().start()
    
    browser = await pw.chromium.launch(
        headless=True,
        args=['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage', '--disable-gpu', '--disable-blink-features=AutomationControlled']
    )
    
    ctx = await browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
        locale='zh-CN',
    )
    
    await ctx.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
        window.chrome = { runtime: {} };
    """)
    
    page = await ctx.new_page()
    return pw, browser, ctx, page

async def check_messages():
    pw, browser, ctx, page = await create_stealth_browser()
    
    try:
        print("📍 访问消息中心...")
        await page.goto('https://2.taobao.com/im/user/chat', wait_until='domcontentloaded')
        await human_delay(3, 5)
        
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/messages.png', full_page=True)
        
        text = await page.evaluate('document.body.innerText')
        
        print("="*50)
        print("💬 消息列表:")
        print("="*50)
        print(text[:3000])
        
    except Exception as e:
        print(f"错误: {e}")
    
    await ctx.close()
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(check_messages())
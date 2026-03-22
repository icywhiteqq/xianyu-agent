#!/usr/bin/env python3
"""闲鱼 Agent - 查看已登录后的消息"""
import asyncio
import random
from playwright.async_api import async_playwright

USER_DATA = '/root/.openclaw/workspace/xianyu-agent/browser-data'

async def human_delay(min_sec=1, max_sec=3):
    await asyncio.sleep(random.uniform(min_sec, max_sec))

async def check_with_login():
    pw = await async_playwright().start()
    
    browser = await pw.chromium.launch_persistent_context(
        user_data_dir=USER_DATA,
        headless=True,
        args=['--no-sandbox', '--disable-setuid-sandbox', '--disable-blink-features=AutomationControlled']
    )
    
    page = await browser.new_page()
    
    try:
        print("📍 进入消息中心...")
        await page.goto('https://2.taobao.com/im/user/chat', wait_until='networkidle', timeout=30000)
        await human_delay(2, 4)
        
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/my_msgs_logged.png', full_page=True)
        
        text = await page.evaluate('document.body.innerText')
        
        print("="*50)
        print("💬 你的消息:")
        print("="*50)
        print(text[:4000])
        
    except Exception as e:
        print(f"错误: {e}")
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/msg_error.png')
    
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(check_with_login())
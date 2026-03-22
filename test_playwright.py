"""使用 playwright 控制浏览器 - 无头模式"""
import asyncio
from playwright.async_api import async_playwright
import os

USER_DATA_DIR = "/root/.openclaw/workspace/xianyu-agent/browser-data"

async def test_playwright():
    print("🚀 启动浏览器测试（无头模式）...")
    
    async with async_playwright() as p:
        # 启动浏览器 - 无头模式
        browser = await p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=True,  # 无头模式
            args=['--disable-blink-features=AutomationControlled', '--no-sandbox']
        )
        
        # 创建新页面
        page = await browser.new_page()
        
        # 访问百度
        print("📍 访问百度...")
        await page.goto("https://www.baidu.com")
        await page.wait_for_load_state("networkidle")
        
        # 截图
        print("📸 截图...")
        await page.screenshot(path="/root/.openclaw/workspace/xianyu-agent/test.png")
        
        # 获取标题
        title = await page.title()
        print(f"✅ 页面标题: {title}")
        
        # 获取一些页面内容
        content = await page.content()
        print(f"📄 页面长度: {len(content)} 字符")
        
        await browser.close()
        print("✅ 测试完成!")

if __name__ == "__main__":
    asyncio.run(test_playwright())
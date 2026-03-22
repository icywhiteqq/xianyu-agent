#!/usr/bin/env python3
"""扫码登录闲鱼"""
import asyncio
from playwright.async_api import async_playwright

USER_DATA = '/root/.openclaw/workspace/xianyu-agent/browser-data'

async def login_with_qr():
    pw = await async_playwright().start()
    
    browser = await pw.chromium.launch_persistent_context(
        user_data_dir=USER_DATA,
        headless=False,  # 必须显示浏览器才能扫码
        args=['--no-sandbox'],
        viewport={'width': 1920, 'height': 1080},
    )
    
    page = await browser.new_page()
    
    print("📱 正在打开闲鱼登录页...")
    print("请用闲鱼 APP 扫码登录")
    print("登录成功后，浏览器会自动关闭\n")
    
    await page.goto('https://2.taobao.com/', wait_until='domcontentloaded')
    
    # 等待扫码
    try:
        # 等待登录成功（出现用户名或头像）
        await page.wait_for_function("""
            () => {
                const text = document.body.innerText;
                return text.includes('登录') === false || text.includes('消息') || text.includes('我的');
            }
        """, timeout=60000)
        
        print("\n✅ 登录成功！")
        print("Cookie 已保存，下次启动自动生效")
        
    except Exception as e:
        print(f"登录超时: {e}")
    
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(login_with_qr())
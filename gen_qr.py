"""
生成闲鱼登录二维码并发送到飞书
"""
import asyncio
import os
from playwright.async_api import async_playwright

USER_DATA_DIR = "/root/.openclaw/workspace/xianyu-agent/browser-data"
QR_CODE_PATH = "/root/.openclaw/workspace/xianyu-agent/xianyu_login_qr.png"

async def generate_qr():
    """生成登录二维码"""
    pw = await async_playwright().start()
    context = await pw.chromium.launch_persistent_context(
        user_data_dir=USER_DATA_DIR,
        headless=True,
        args=['--disable-blink-features=AutomationControlled', '--no-sandbox']
    )
    page = await context.new_page()
    
    # 访问淘宝登录页面
    print("📍 访问登录页面...")
    await page.goto("https://login.taobao.com")
    await page.wait_for_load_state("networkidle")
    
    # 等待二维码出现
    print("⏳ 等待二维码...")
    await page.wait_for_timeout(2000)
    
    # 截图
    await page.screenshot(path=QR_CODE_PATH, full_page=False)
    print(f"📸 二维码已保存: {QR_CODE_PATH}")
    
    # 检查是否已有登录
    title = await page.title()
    print(f"页面标题: {title}")
    
    await context.close()
    await pw.stop()
    
    return QR_CODE_PATH

if __name__ == "__main__":
    path = asyncio.run(generate_qr())
    print(f"二维码路径: {path}")
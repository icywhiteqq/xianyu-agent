"""
闲鱼自动化运营脚本 v3 - 强化反检测版
"""
import asyncio
from playwright.async_api import async_playwright
from playwright_stealth import Stealth

# 配置
USER_DATA_DIR = "/root/.openclaw/workspace/xianyu-agent/browser-data"

class XianyuBot:
    def __init__(self):
        self.pw = None
        self.ctx = None
        self.page = None
        
    async def start(self):
        print("🚀 启动浏览器...")
        self.pw = await async_playwright().start()
        self.ctx = await self.pw.chromium.launch_persistent_context(
            headless=True,
            user_data_dir=USER_DATA_DIR,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox", 
                "--disable-dev-shm-usage",
                "--window-size=1920,1080",
            ],
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            locale="zh-CN",
            timezone_id="Asia/Shanghai",
        )
        self.page = await self.ctx.new_page()
        
        # 应用 stealth 反检测
        stealth = Stealth()
        await stealth.apply_stealth_async(self.page)
        
        print("✅ 浏览器已启动（反检测模式）")
        return self
        
    async def goto(self, url: str):
        print(f"📍 访问: {url}")
        await self.page.goto(url, wait_until="networkidle", timeout=60000)
        await self.page.wait_for_timeout(3000)
        
    async def screenshot(self, name: str):
        path = f"/root/.openclaw/workspace/xianyu-agent/{name}.png"
        await self.page.screenshot(path=path, full_page=True)
        print(f"📸 截图: {path}")
        
    async def stop(self):
        if self.ctx: await self.ctx.close()
        if self.pw: await self.pw.stop()
        print("🔒 已关闭")

async def main():
    bot = await XianyuBot().start()
    
    await bot.goto("https://www.goofish.com/")
    await bot.screenshot("xianyu_test")
    
    content = await bot.page.content()
    title = await bot.page.title()
    print(f"标题: {title}")
    
    if "非法访问" in content or "正常浏览器" in content:
        print("⚠️ 被检测到了")
    else:
        print("✅ 正常")
    
    await bot.stop()

if __name__ == "__main__":
    asyncio.run(main())
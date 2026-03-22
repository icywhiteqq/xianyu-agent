"""
闲鱼自动化运营脚本 v2
使用 Playwright 直接控制浏览器
"""
import asyncio
import json
import os
from datetime import datetime
from playwright.async_api import async_playwright

# 配置
USER_DATA_DIR = "/root/.openclaw/workspace/xianyu-agent/browser-data"

class XianyuBot:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        
    async def start(self):
        """初始化浏览器"""
        print("🚀 启动浏览器...")
        self.playwright = await async_playwright().start()
        self.context = await self.playwright.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=True,
            args=['--disable-blink-features=AutomationControlled', '--no-sandbox']
        )
        self.page = await self.context.new_page()
        print("✅ 浏览器已启动")
        return self
        
    async def navigate(self, url: str):
        """导航到URL"""
        print(f"📍 访问: {url}")
        await self.page.goto(url, wait_until="networkidle", timeout=30000)
        
    async def snapshot(self, name: str = "snapshot"):
        """截图"""
        path = f"/root/.openclaw/workspace/xianyu-agent/{name}.png"
        await self.page.screenshot(path=path, full_page=True)
        print(f"📸 截图已保存: {path}")
        return path
    
    async def get_html(self):
        """获取页面HTML"""
        return await self.page.content()
    
    async def click(self, selector: str):
        """点击元素"""
        await self.page.click(selector)
        
    async def type_text(self, selector: str, text: str):
        """输入文本"""
        await self.page.fill(selector, text)
        
    async def wait_for_selector(self, selector: str, timeout: int = 30000):
        """等待元素出现"""
        await self.page.wait_for_selector(selector, timeout=timeout)
        
    async def stop(self):
        """关闭浏览器"""
        if self.context:
            await self.context.close()
        if self.playwright:
            await self.playwright.stop()
        print("🔒 浏览器已关闭")

# === 任务执行函数 ===

async def test_browser():
    """测试浏览器"""
    bot = XianyuBot()
    await bot.start()
    
    await bot.navigate("https://www.baidu.com")
    await bot.snapshot("baidu_test")
    print(f"标题: {await bot.page.title()}")
    
    await bot.stop()

async def check_xianyu():
    """检查闲鱼消息和商品"""
    bot = XianyuBot()
    await bot.start()
    
    try:
        # 访问闲鱼
        await bot.navigate("https://2.taobao.com")
        await bot.snapshot("xianyu_home")
        print(f"标题: {await bot.page.title()}")
        
        # 获取页面HTML分析结构
        html = await bot.get_html()
        print(f"📄 页面长度: {len(html)} 字符")
        
        # 尝试登录
        # 检查是否需要登录
        login_hint = await bot.page.query_selector('text=登录')
        if login_hint:
            print("⚠️ 需要登录，请手动扫码登录后重试")
            await bot.snapshot("need_login")
        
    except Exception as e:
        print(f"❌ 错误: {e}")
        
    await bot.stop()
    return {"status": "ok", "time": datetime.now().isoformat()}

# === 主入口 ===
if __name__ == "__main__":
    import sys
    task = sys.argv[1] if len(sys.argv) > 1 else "test"
    
    if task == "test":
        asyncio.run(test_browser())
    elif task == "check":
        asyncio.run(check_xianyu())
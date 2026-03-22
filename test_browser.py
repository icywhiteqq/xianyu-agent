"""测试 browser-use 是否正常工作 - 使用本地浏览器"""
import asyncio
import os
from browser_use import Agent, Browser, BrowserConfig
from browser_use.controller import ChatOpenAI

# 使用现有的浏览器配置
BROWSER_DATA_DIR = "/root/openclaw-browser/browser/openclaw/user-data"

# 使用 sjtu 的 minimax 模型
API_KEY = "sk-QYzK5ftS5P5GktkgfY98Zg"
API_BASE = "https://models.sjtu.edu.cn/api/v1"

async def test_browser():
    print("🚀 启动浏览器测试...")
    
    # 创建浏览器配置 - 复用现有用户数据
    browser = Browser(
        config=BrowserConfig(
            headless=False,
            user_data_dir=BROWSER_DATA_DIR,
            disable_security=False,
        )
    )
    
    # 使用 sjtu 的 minimax 模型
    llm = ChatOpenAI(
        model="minimax-m2.5",
        base_url=API_BASE,
        api_key=API_KEY
    )
    
    # 创建 agent
    agent = Agent(
        task="打开 https://www.baidu.com，截图保存为 /root/.openclaw/workspace/xianyu-agent/test.png，然后告诉我页面标题",
        llm=llm,
        browser=browser,
    )
    
    # 运行
    result = await agent.run()
    print(f"✅ 测试完成! 结果: {result}")
    
    # 关闭浏览器
    await browser.close()

if __name__ == "__main__":
    asyncio.run(test_browser())
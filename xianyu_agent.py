"""闲鱼自动化 Agent - 使用 browser-use + sjtu minimax 模型"""
import asyncio
import os
from browser_use.agent.service import Agent
from browser_use.browser.profile import BrowserProfile
from browser_use.llm import ChatOpenAI

# 配置
USER_DATA_DIR = "/root/.openclaw/workspace/xianyu-agent/browser-data"
API_KEY = "sk-QYzK5ftS5P5GktkgfY98Zg"
API_BASE = "https://models.sjtu.edu.cn/api/v1"

def create_browser_profile():
    """创建浏览器配置"""
    return BrowserProfile(
        headless=True,
        user_data_dir=USER_DATA_DIR,
        disable_security=True,
    )

def create_llm():
    """创建 LLM 实例 - 使用 sjtu minimax"""
    return ChatOpenAI(
        model="minimax-m2.5",
        base_url=API_BASE,
        api_key=API_KEY
    )

async def open_xianyu():
    """打开闲鱼并截图"""
    browser_profile = create_browser_profile()
    llm = create_llm()
    
    agent = Agent(
        task="打开 https://2.taobao.com（淘宝二手交易平台），等待页面加载完成，然后截图保存为 /root/.openclaw/workspace/xianyu-agent/xianyu_home.png。告诉我页面标题。",
        llm=llm,
        browser_profile=browser_profile,
    )
    
    result = await agent.run()
    print(f"结果: {result}")
    
    return result

async def search_product(keyword):
    """搜索商品"""
    browser_profile = create_browser_profile()
    llm = create_llm()
    
    agent = Agent(
        task=f"打开 https://2.taobao.com 在搜索框输入「{keyword}」并搜索，等待结果加载后截图保存为 /root/.openclaw/workspace/xianyu-agent/search_{keyword}.png",
        llm=llm,
        browser_profile=browser_profile,
    )
    
    result = await agent.run()
    print(f"搜索 {keyword} 结果: {result}")
    
    return result

async def custom_task(task_description):
    """执行自定义任务"""
    browser_profile = create_browser_profile()
    llm = create_llm()
    
    agent = Agent(
        task=task_description,
        llm=llm,
        browser_profile=browser_profile,
    )
    
    result = await agent.run()
    return result

if __name__ == "__main__":
    # 测试打开闲鱼
    asyncio.run(open_xianyu())
#!/usr/bin/env python3
"""闲鱼 Agent - 查看商品和消息"""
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
        Object.defineProperty(navigator, 'plugins', { get: () => [1,2,3,4,5] });
        Object.defineProperty(navigator, 'languages', { get: () => ['zh-CN','zh','en'] });
    """)
    
    page = await ctx.new_page()
    return pw, browser, ctx, page

async def check_my_stuff():
    """查看我的商品和消息"""
    pw, browser, ctx, page = await create_stealth_browser()
    
    try:
        print("📍 访问闲鱼首页...")
        await page.goto('https://2.taobao.com', wait_until='domcontentloaded')
        await human_delay(3, 5)
        
        print("📍 登录账号...")
        # 点击登录按钮
        try:
            await page.click('text=登录', timeout=5000)
            await human_delay(2, 3)
        except:
            pass
        
        # 尝试进入个人中心
        print("📍 进入个人中心...")
        await page.goto('https://2.taobao.com/user/privately/home.htm', wait_until='domcontentloaded')
        await human_delay(3, 5)
        
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/my_profile.png', full_page=True)
        
        # 获取页面内容
        text = await page.evaluate('document.body.innerText')
        
        print("\n" + "="*50)
        print("📦 我的商品列表:")
        print("="*50)
        
        # 查找商品元素
        items = await page.query_selector_all('.goods-item, .item, .product-item, [class*="item"]')
        
        if items:
            for i, item in enumerate(items[:10]):
                title = await item.inner_text()
                if title.strip():
                    print(f"  {i+1}. {title.strip()[:60]}")
        else:
            print("  (未找到商品元素，请查看截图)")
        
        print("\n" + "="*50)
        print("💬 我的消息:")
        print("="*50)
        
        # 尝试进入消息中心
        try:
            msg_link = await page.query_selector('a[href*="message"], a[href*="im"], text=消息, text=私信')
            if msg_link:
                await msg_link.click()
                await human_delay(2, 4)
                await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/my_messages.png', full_page=True)
                msg_text = await page.evaluate('document.body.innerText')
                print(msg_text[:2000])
            else:
                print("  未找到消息入口")
        except Exception as e:
            print(f"  查看消息失败: {e}")
        
        print("\n✅ 检查完成")
        
    except Exception as e:
        print(f"错误: {e}")
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/error.png')
    
    await ctx.close()
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(check_my_stuff())
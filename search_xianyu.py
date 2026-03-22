#!/usr/bin/env python3
"""闲鱼搜索"""
import asyncio
from playwright.async_api import async_playwright

async def search_xianyu(keyword):
    pw = await async_playwright().start()
    
    browser = await pw.chromium.launch(
        headless=True,
        args=['--no-sandbox', '--disable-setuid-sandbox', '--disable-blink-features=AutomationControlled']
    )
    
    ctx = await browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
        locale='zh-CN',
    )
    
    await ctx.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
    """)
    
    page = await ctx.new_page()
    
    try:
        print(f"🔍 搜索: {keyword}")
        await page.goto(f'https://s.goofish.com/search?q={keyword}', wait_until='domcontentloaded')
        await asyncio.sleep(4)
        
        await page.screenshot(path='/root/.openclaw/workspace/xianyu-agent/search_result.png', full_page=True)
        
        # 获取商品列表
        items = await page.query_selector_all('.goods-item, .item, [class*="item"]')
        
        print(f"\n找到 {len(items)} 个商品\n")
        print("="*60)
        
        for i, item in enumerate(items[:15]):
            try:
                # 尝试获取标题
                title_el = await item.query_selector('.title, .goods-title, [class*="title"]')
                title = await title_el.inner_text() if title_el else ""
                
                # 尝试获取价格
                price_el = await item.query_selector('.price, .goods-price, [class*="price"]')
                price = await price_el.inner_text() if price_el else ""
                
                # 尝试获取描述
                desc_el = await item.query_selector('.desc, .goods-desc, [class*="desc"]')
                desc = await desc_el.inner_text() if desc_el else ""
                
                if title or price:
                    print(f"\n📦 {i+1}. {price} {title}")
                    if desc:
                        print(f"   {desc[:100]}")
            except:
                pass
        
        # 备用：直接获取页面文本
        if len(items) < 3:
            print("\n备用方案 - 获取页面文本:")
            text = await page.evaluate('document.body.innerText')
            lines = [l for l in text.split('\n') if keyword.replace(' ', '') in l.replace(' ', '') or '纪' in l]
            for l in lines[:20]:
                print(l)
        
    except Exception as e:
        print(f"错误: {e}")
    
    await browser.close()
    await pw.stop()

if __name__ == "__main__":
    asyncio.run(search_xianyu("会议纪要整理"))
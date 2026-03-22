"""
Cookie 导入/导出工具
用于将浏览器登录状态导入到自动化脚本
"""
import asyncio
import json
import os
from pathlib import Path
from playwright.async_api import async_playwright

USER_DATA_DIR = "/root/.openclaw/workspace/xianyu-agent/browser-data"

async def export_cookies(path: str = "cookies.json"):
    """从当前浏览器导出 Cookie"""
    pw = await async_playwright().start()
    # 使用临时上下文获取 cookie
    context = await pw.chromium.launch_persistent_context(
        user_data_dir=USER_DATA_DIR,
        headless=True,
    )
    cookies = await context.cookies()
    
    with open(path, 'w') as f:
        json.dump(cookies, f, indent=2)
    
    print(f"✅ 已导出 {len(cookies)} 个 Cookie 到 {path}")
    await context.close()
    await pw.stop()

async def import_cookies(path: str = "cookies.json"):
    """导入 Cookie 到浏览器"""
    if not os.path.exists(path):
        print(f"❌ 文件不存在: {path}")
        return
    
    with open(path) as f:
        cookies = json.load(f)
    
    pw = await async_playwright().start()
    context = await pw.chromium.launch_persistent_context(
        user_data_dir=USER_DATA_DIR,
        headless=True,
        args=['--disable-blink-features=AutomationControlled', '--no-sandbox']
    )
    
    # 删除旧 cookie
    await context.clear_cookies()
    # 导入新 cookie
    await context.add_cookies(cookies)
    
    print(f"✅ 已导入 {len(cookies)} 个 Cookie")
    await context.close()
    await pw.stop()

# 简化版：复制整个用户数据目录
async def import_user_data(source_dir: str):
    """直接复制整个用户数据目录（包含登录状态）"""
    import shutil
    
    target_dir = USER_DATA_DIR
    
    if not os.path.exists(source_dir):
        print(f"❌ 源目录不存在: {source_dir}")
        return
    
    # 复制
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)
    shutil.copytree(source_dir, target_dir)
    
    print(f"✅ 已复制用户数据: {source_dir} -> {target_dir}")

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    
    if cmd == "export":
        asyncio.run(export_cookies())
    elif cmd == "import" and len(sys.argv) > 2:
        asyncio.run(import_cookies(sys.argv[2]))
    elif cmd == "import-dir" and len(sys.argv) > 2:
        asyncio.run(import_user_data(sys.argv[2]))
    else:
        print("用法:")
        print("  python cookie_tool.py export              # 导出当前 Cookie")
        print("  python cookie_tool.py import cookies.json # 导入 Cookie")
        print("  python cookie_tool.py import-dir /path/to/user-data # 导入整个用户目录")
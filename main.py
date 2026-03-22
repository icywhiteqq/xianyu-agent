#!/usr/bin/env python3
"""闲鱼 Agent - 一键启动（无扩展版）"""
import asyncio
import os

async def main():
    print("🦐 闲鱼 Agent 启动")
    print("=" * 50)
    
    from stealth_bot import test_login
    
    await test_login()
    
    # 检查截图
    if os.path.exists('/root/.openclaw/workspace/xianyu-agent/stealth_test.png'):
        print("✅ 截图已保存")
    else:
        print("❌ 截图失败")

if __name__ == "__main__":
    asyncio.run(main())
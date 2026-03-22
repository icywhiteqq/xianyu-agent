#!/usr/bin/env python3
"""配置文件"""

# ============ 搜索设置 ============
SEARCH_KEYWORD = "会议纪要整理"

# ============ 商品设置 ============
DEFAULT_PRICE = 59  # 默认价格
DEFAULT_TITLE = "会议纪要代整理服务"  # 默认标题
DEFAULT_DESC = """📝 会议纪要代整理服务

✅ 服务内容：
- 录音转文字 + AI 智能整理
- 提炼核心议题、讨论结果、行动事项
- 区分不同发言人
- 逻辑清晰，重点突出

💰 价格：
- 短会议（1小时内）：59元
- 长会议/多议题：129元

📎 交付格式：Word/PDF/飞书文档

有意请私信，秒回！"""  # 默认描述

# ============ 自动回复 ============
AUTO_REPLY = "好的，正在整理，稍后发您～"
AUTO_REPLY_DELAY = 3  # 自动回复延迟（秒）

# ============ 浏览器设置 ============
HEADLESS = True  # 无头模式（True=不显示浏览器，False=显示）
VIEWPORT = {"width": 1920, "height": 1080}
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"

# ============ 反检测设置 ============
STEALTH_MODE = True  # 开启反检测
# 闲鱼自动化助手

## 触发
- 运营闲鱼、闲鱼运营、自动卖货、二手交易

## 描述
使用 Playwright 自动化操作闲鱼，支持：商品发布、消息查询、自动回复

## 工具
- 浏览器自动化脚本：`/root/.openclaw/workspace/xianyu-agent/xianyu_bot.py`

## 示例
- "帮我发个商品"
- "检查最新消息"
- "看看有没有新订单"

## 原理
- 使用 playwright 控制浏览器操作闲鱼
- 配合 cron 定时任务定期检查消息
- 使用 data/replied.json 记录已处理的消息ID防止重复
# 🦐 闲鱼自动发货 Agent

一个帮你自动操作闲鱼的 Python 工具。

## ⚡ 快速开始

### 1. 安装依赖

```bash
cd xianyu-agent
pip install -r requirements.txt
playwright install chromium
```

### 2. 登录闲鱼（二选一）

**方式A：扫码登录（推荐）**
```bash
python login_qr.py
```
用闲鱼 APP 扫码登录，首次登录后会保存cookie，下次启动自动生效。

**方式B：手动导入Cookie**
- 用浏览器登录闲鱼
- 导出 Cookie
- 保存到 `browser-data/cookies.json`

### 3. 一键启动

```bash
python main.py
```

## 📖 常用命令

| 命令 | 说明 |
|------|------|
| `python main.py` | 打开闲鱼首页 |
| `python check_my_stuff.py` | 查看我上架的商品 |
| `python check_messages.py` | 查看收到的消息 |
| `python search_xianyu.py` | 搜索商品（需修改关键词） |

## 🔧 配置

在 `config.py` 中修改：

```python
# 搜索关键词
SEARCH_KEYWORD = "会议纪要整理"

# 商品价格
DEFAULT_PRICE = 59

# 自动回复内容
AUTO_REPLY = "好的，正在整理，稍后发您"
```

## ❓ 常见问题

**Q: 提示"非法访问"怎么办？**
A: 运行 `python login_qr.py` 重新扫码登录

**Q: 怎么修改商品文案？**
A: 编辑 `templates/` 目录下的模板文件

**Q: 能自动发货吗？**
A: 可以，配置好自动回复后运行 `python auto_reply.py`

## 📁 目录结构

```
xianyu-agent/
├── main.py              # 主程序
├── login_qr.py          # 扫码登录
├── check_my_stuff.py    # 查看商品
├── check_messages.py    # 查看消息
├── config.py            # 配置文件
├── browser-data/        # 登录缓存（不要删除）
└── templates/           # 商品文案模板
```

## 🏀 黑曼巴精神

> 要么第一，要么最好。

有问题提 Issue，祝你赚钱！
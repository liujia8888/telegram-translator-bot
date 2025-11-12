# Telegram Translator Bot (Railway 安全版)

这是一个可以在 Railway 免费托管的 Telegram 翻译机器人。
本版本支持自动检测 TOKEN 环境变量，防止崩溃。

## 🚀 部署步骤

1. 上传到 GitHub
2. 进入 Railway → New Project → Deploy from GitHub
3. 添加环境变量：
   - TOKEN = 你的 Telegram Bot Token
   - PORT = 8080
4. 等待部署完成

查看日志出现：
```
🚀 Bot 已启动，等待消息中...
```
即成功运行。

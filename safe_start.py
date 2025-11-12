import os
import sys
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from googletrans import Translator

# ========== 检查 TOKEN ==========
TOKEN = os.getenv("TOKEN")

if not TOKEN:
    print("❌ 错误：未检测到环境变量 TOKEN。")
    print("请按以下步骤配置：")
    print("--------------------------------------------------")
    print("1️⃣ Railway 控制台 → Variables → Add New Variable")
    print("2️⃣ Key 填写：TOKEN")
    print("3️⃣ Value 填写：你的 Telegram Bot Token，例如：123456789:ABCdefGHIjkLMNopQRstuVWxyz")
    print("4️⃣ 重新 Deploy")
    print("--------------------------------------------------")
    sys.exit(1)

# ========== 翻译逻辑 ==========
translator = Translator()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 你好！我是你的翻译机器人，发送任意文本我来帮你翻译～")

async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    try:
        result = translator.translate(text, dest="en")
        await update.message.reply_text(f"🌐 翻译结果：{result.text}")
    except Exception as e:
        await update.message.reply_text(f"❌ 翻译出错：{str(e)}")

# ========== 启动机器人 ==========
def main():
    print("✅ 检测到 TOKEN，正在启动 Telegram Bot ...")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate))
    print("🚀 Bot 已启动，等待消息中...")
    app.run_polling()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 已手动停止机器人。")
    except Exception as e:
        print(f"❌ 启动失败：{e}")
        time.sleep(3)

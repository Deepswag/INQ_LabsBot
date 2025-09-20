pip install python-telegram-bot
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello World! 🤖")

app = ApplicationBuilder().token("8235508235:AAFXZ9Av9EUvtfCx-jsIxN7hLOAzKxkIkO0").build()
app.add_handler(CommandHandler("start", start))
app.run_polling()

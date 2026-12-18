import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot is running!"
    )

if __name__ == '__main__':
    TOKEN = "9055308567:AAEi5W2tiVcFDhS9icNYqkuUZdp9k39dX2Y"
    application = (
        ApplicationBuilder().token(TOKEN).build()
    )
    start_handler = CommandHandler("start", start)
    application.add_handler(start_handler)
    application.run_polling()

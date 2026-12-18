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
# আপনার এপিআই কি এখানে বসান
API_KEY = "2tl8O4TxVllC6wcOT7tOImNIXwRMOougyl1NzYPnjb0"

def get_game_data(player_uid):
    headers = {"x-api-key": API_KEY}
    url = f"https://ff-info/get/?uid={player_uid}"—

import os
import logging
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["9055308567:AAEi5W2tiVcFDhS9icNYqkuUZdp9k39dX2Y"]
API_KEY = os.environ["2tl8O4TxVllC6wcOT7tOImNIXwRMOougyl1NzYPnjb0"]
API_URL = os.environ["https://api.gameskinbo.com"]


class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, *args):
        pass


def run_server():
    port = int(os.environ.get("PORT", 8080))
    HTTPServer(("0.0.0.0", port), HealthCheckHandler).serve_forever()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is running!")


async def get_game_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("ব্যবহার: /info <UID>")
        return

    uid = context.args[0]
    try:
        response = requests.get(
            API_URL,
            params={"uid": uid},
            headers={"X-Key": API_KEY},
            timeout=15,
        )
        logger.info("Status: %s | Body: %s", response.status_code, response.text[:200])

        if response.status_code == 200:
            await update.message.reply_text(str(response.json())[:4000])
        else:
            await update.message.reply_text(f"Data fetch failed ({response.status_code}).")
    except Exception as e:
        logger.exception("Request failed")
        await update.message.reply_text(f"Error: {e}")


if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("info", get_game_data))
    app.run_polling()

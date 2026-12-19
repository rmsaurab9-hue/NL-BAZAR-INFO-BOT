import os
import asyncio
import logging
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]
API_KEY = os.environ["API_KEY"]
API_URL = os.environ["API_URL"]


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
    await update.message.reply_text(
        "Bot is running!\n\n"
        "ব্যবহার:\n"
        "/info <UID> [REGION]\n"
        "উদাহরণ: /info 123456789 BD\n"
        "/usage - API কোটা দেখুন"
    )


async def get_game_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "ব্যবহার: /info <UID> [REGION]\nউদাহরণ: /info 123456789 BD"
        )
        return

    uid = context.args[0].strip()
    if not uid.isdigit():
        await update.message.reply_text("UID শুধু সংখ্যা হতে হবে।")
        return

    params = {"uid": uid}
    if len(context.args) > 1:
        params["region"] = context.args[1].upper()

    try:
        response = requests.get(
            API_URL,
            params=params,
            headers={"x-api-key": API_KEY},
            timeout=30,
        )
        logger.info(
            "URL: %s | Status: %s | Body: %s",
            response.url, response.status_code, response.text[:300],
        )

        try:
            data = response.json()
        except ValueError:
            await update.message.reply_text(
                f"API error ({response.status_code}):\n{response.text[:500]}"
            )
            return

        if response.status_code != 200:
            err = data.get("error", data) if isinstance(data, dict) else data
            await update.message.reply_text(f"API error ({response.status_code}): {err}")
            return

        acc = data.get("AccountInfo", {})
        prof = data.get("AccountProfileInfo", {})
        guild = data.get("GuildInfo", {})
        social = data.get("SocialInfo", {})

        msg = (
            f"👤 নাম: {acc.get('AccountName')}\n"
            f"🆔 UID: {social.get('accountId', uid)}\n"
            f"🌍 রিজিয়ন: {acc.get('AccountRegion')}\n"
            f"⭐ লেভেল: {acc.get('AccountLevel')}\n"
            f"❤️ লাইক: {acc.get('AccountLikes')}\n"
            f"🏆 BR র‍্যাংক পয়েন্ট: {prof.get('BrRankPoint')}\n"
            f"⚔️ CS র‍্যাংক পয়েন্ট: {prof.get('CsRankPoint')}\n"
            f"🛡 গিল্ড: {guild.get('GuildName', 'নেই')} (Lv {guild.get('GuildLevel', '-')})"
        )
        await update.message.reply_text(msg)

    except Exception as e:
        logger.exception("Request failed")
        await update.message.reply_text(f"Error: {e}")


async def usage(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        base = API_URL.split("/ff-info")[0]
        r = requests.get(
            f"{base}/api/usage",
            headers={"x-api-key": API_KEY},
            timeout=15,
        )
        await update.message.reply_text(f"Status {r.status_code}:\n{r.text[:500]}")
    except Exception as e:
        logger.exception("Usage check failed")
        await update.message.reply_text(f"Error: {e}")


if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()

    asyncio.set_event_loop(asyncio.new_event_loop())

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("info", get_game_data))
    app.add_handler(CommandHandler("usage", usage))
    app.run_polling()

import requests
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    server.serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Bot is running!')

async def get_game_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.split()
    if len(text) > 1:
        player_id = text[1]
        url = f'https://fff-info/get/?uid={player_id}'
        headers = {'X-Key': '2tl8O4TxVllC6wcOT7tOImNIXwRMOougyl1NzYPnjb0'}
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                await update.message.reply_text(str(data))
            else:
                await update.message.reply_text('Data fetch failed.')
        except Exception as e:
            await update.message.reply_text('Error occurred.')

if __name__ == '__main__':
    threading.Thread(target=run_server, daemon=True).start()
    
    application = ApplicationBuilder().token('9055308567:AAEi5W2tiVcFDhS9icNYqkuUZdp9k39dX2Y').build()
    
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('info', get_game_data))
    
    application.run_polling()

এখানে পুরো কোডটি দেওয়া হলো। এটি কপি করে আপনার `main.py` ফাইলে বসিয়ে দিন:

import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text('Bot is running!')

async def get_game_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
text = update.message.text.split()
if len(text) > 1:

```
    player_id = text[1]
    url = f'https://ff-info/get/?uid={player_id}'
    headers = {'x-api-key': '2tl8O4TxVllC6wcOT7tOImNIXwRMOougyl1NzYPnjb0'}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            await update.message.reply_text(str(data))
        else:
            await update.message.reply_text('Data fetch failed.')
    except Exception as e:
        await update.message.reply_text('Error occurred.')

```

if **name** == '**main**':
application = ApplicationBuilder().token('9055308567:AAEi5W2tiVcFDhS9icNYqkuUZdp9k39dX2Y').build()
application.add_handler(CommandHandler('start', start))
application.add_handler(CommandHandler('info', get_game_data))
application.run_polling()

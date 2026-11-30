import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN")

app_web = Flask(__name__)

@app_web.route('/')
def home():
    return "ECLIPSE encendido"

def run_web():
    app_web.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))

threading.Thread(target=run_web, daemon=True).start()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔮 Bienvenido a ECLIPSE - Almas de Eclipses 🔮\n\nYa estoy encendido. Pronto habrá mushasho encuerado aquí.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
print("ECLIPSE encendido en Telegram")
app.run_polling()

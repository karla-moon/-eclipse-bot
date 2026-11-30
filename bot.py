import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv "TOKEN"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌑✨ Bienvenido a ECLIPSE - Almas de Eclipses ✨🌑\n\n Ya estoy encendido. Pronto habrá lotería aquí.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
print("ECLIPSE encendido en Telegram")
app.run_polling()
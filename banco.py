from telegram import Update
from telegram.ext import ContextTypes

async def banco(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (
        "🏦 *BANCO LUNAR* 🏦\n\n"
        "💎 Tus fragmentos guardados: 0\n"
        "🌙 Tu energía: 100\n\n"
        "Guarda aquí tus fragmentos para que no se pierdan en el Eclipse ✨"
    )
    await update.message.reply_text(texto, parse_mode="Markdown")
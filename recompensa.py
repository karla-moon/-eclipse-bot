from telegram import Update
from telegram.ext import ContextTypes

async def recompensa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (
        "🎁 *RECOMPENSA DIARIA* 🎁\n\n"
        "La Luna te vio volver...\n"
        "Y te regala ✨ 200 fragmentos ✨ por entrar hoy\n\n"
        "Vuelve mañana por otro regalo 🌙"
    )
    await update.message.reply_text(texto, parse_mode="Markdown")
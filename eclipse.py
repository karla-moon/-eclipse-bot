from telegram import Update
from telegram.ext import ContextTypes

async def eclipse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    nombre = update.effective_user.first_name
    texto = (
        "🌙 *TU ECLIPSE* 🌙\n\n"
        f"👤 Nombre: {nombre}\n"
        "🌑 Fase: Luna Nueva\n"
        "💎 Fragmentos: 0\n"
        "⚡ Energía: 100\n"
        "✨ Rango: Alma Viajera\n\n"
        "Sigue recolectando con /fragmentos para subir de fase ✨"
    )
    await update.message.reply_text(texto, parse_mode="Markdown")
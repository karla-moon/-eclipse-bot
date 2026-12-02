from telegram import Update
from telegram.ext import ContextTypes

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (
        "🌑 *MAPA ESTELAR DE ECLIPSE* 🌑\n\n"
        "✨ /inicio - Despertar en el Eclipse\n"
        "🌙 /mi_eclipse - Tu perfil y tu fase lunar\n"
        "💎 /fragmentos - Recolecta fragmentos de luna\n"
        "🎁 /recompensa - Tus 200 fragmentos diarios\n"
        "🏦 /banco - Tu Banco Lunar\n"
        "🛍️ /tienda - Tienda Lunar\n"
    )
    await update.message.reply_text(texto, parse_mode="Markdown")
# ===== recompensa.py - RECOMPENSA CADA 16 HORAS - SOLO MONEDAS =====
import time  # Para contar las 16 horas
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from usuarios import datos_usuario, guardar, agregar_historial

async def recompensa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Funciona si le pican al botón o si escriben el comando
    if update.callback_query:
        query = update.callback_query
        await query.answer()
        user = query.from_user
    else:
        query = None
        user = update.effective_user

    datos = datos_usuario(user.id)
    ahora = int(time.time())
    ultima = int(datos.get('ultima_recompensa', 0))
    espera = 16 * 60 * 60  # 16 horas = 57600 segundos

    # ===== SI TODAVÍA NO PASAN 16 HORAS, NO LE DA NADA =====
    if ahora - ultima < espera:
        falta = espera - (ahora - ultima)
        horas = falta // 3600
        minutos = (falta % 3600) // 60
        texto_falta = (
            f"😪 *Todavía no, therian* 😪\n\n"
            f"La Luna ya te dio tu regalo hoy yya vete shu shu 🌙\n"
            f"Vuelve en *{horas}h {minutos}m* ✨\n\n"
            f"🪙 Monedas: *{datos['monedas']:,}*"
        )
        if query:
            await query.edit_message_text(texto_falta, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")]]), parse_mode="Markdown")
        else:
            await update.message.reply_text(texto_falta, parse_mode="Markdown")
        return

    # ===== SI YA PASARON 16 HORAS, SÍ LE DA 200 MONEDAS =====
    datos['monedas'] += 200
    datos['ultima_recompensa'] = ahora  # Guarda la hora de ahorita
    guardar()
    agregar_historial(user.id, "🎁 Recompensa +200 monedas")
    datos = datos_usuario(user.id)

    texto = (
        "🎁 *RECOMPENSA* 🎁\n\n"
        "La Luna te vio volver...\n"
        "Y te regala ✨ 200 monedas ✨ por entrar hoy\n\n"
        f"🪙 Ahora tienes: *{datos['monedas']:,}* monedas\n\n"
        "Vuelve en 16 horas por otro regalo en lo mientras ve a ver si la marrana ya puso huevos 🌙"
    )
    if query:
        await query.edit_message_text(texto, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")]]), parse_mode="Markdown")
    else:
        await update.message.reply_text(texto, parse_mode="Markdown")
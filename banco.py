# ===== banco.py - REGISTRO ECLIPSE - MATEMÁTICA ARREGLADA + FOTO =====
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto
from telegram.ext import ContextTypes
from usuarios import datos_usuario, guardar, agregar_historial

IMAGENES_BANCO = {
    "banco": "imagenes/bancos.jpg",
    "guardar": "imagenes/guardar.jpg",
    "retirar": "imagenes/retirar.jpg",
    "cambiar": "imagenes/cambiar.jpg",
    "regalo": "imagenes/no tiene dinero.jpg",
    "historial": "imagenes/historial.jpg",
    "recompensa": "imagenes/moneda.jpg",
}

async def editar_banco(query, clave_foto, texto, teclado):
    ruta = IMAGENES_BANCO.get(clave_foto, "imagenes/bancos.jpg")
    if not ruta or not os.path.exists(ruta):
        ruta = "imagenes/bancos.jpg"
    if not os.path.exists(ruta):
        try:
            await query.edit_message_text(texto, reply_markup=teclado, parse_mode="HTML")
        except:
            pass
        return
    try:
        with open(ruta, "rb") as f:
            await query.edit_message_media(
                media=InputMediaPhoto(media=f, caption=texto, parse_mode="HTML"),
                reply_markup=teclado
            )
    except:
        try:
            await query.message.delete()
        except:
            pass
        with open(ruta, "rb") as f:
            await query.message.reply_photo(photo=f, caption=texto, reply_markup=teclado, parse_mode="HTML")

async def mostrar_banco(update, context, cantidad=100):
    query = update.callback_query
    user = update.effective_user
    datos = datos_usuario(user.id)
    en_mano = datos['monedas']
    en_banco = datos.get('banco', 0)
    total = en_mano + en_banco
    hist = datos.get('historial', [])

    # ===== MATEMÁTICA ARREGLADA =====
    if en_mano <= 0:
        cantidad = 0
    else:
        cantidad = max(0, min(cantidad, en_mano))

    # Barra: 0 a 10 cuadritos según qué % de tu dinero es la cantidad
    if en_mano > 0:
        progreso = int(cantidad / en_mano * 10)
    else:
        progreso = 0
    barra = "■" * progreso + "□" * (10 - progreso)

    texto = (
        f"✦ ─────────────── ✦\n"
        f"   🏛️  𝐑𝐄𝐆𝐈𝐒𝐓𝐑𝐎 𝐄𝐂𝐋𝐈𝐏𝐒𝐄  🏛️\n"
        f"✦ ─────────────── ✦\n\n"
        f"👤 <b>Portadora:</b> {user.first_name}\n"
        f"🪪 <b>Tu ID:</b> <code>{user.id}</code>\n"
        f"🏛️ <b>Capacidad:</b> {en_banco} / 20000\n\n"
        f"┌ ────────────── ┐\n"
        f"│  🪙 <b>En Mano:</b> {en_mano:,}\n"
        f"│  🏦 <b>En Banco:</b> {en_banco:,}\n"
        f"│  💰 <b>Total:</b> {total:,}  ← nunca cambia, solo se mueve\n"
        f"│  ⭐ <b>Fragmentos:</b> {datos['fragmentos']}\n"
        f"└ ────────────── ┘\n\n"
        f"📜 <b>Movimientos:</b> {len(hist)}\n\n"
        f"<b>¿Cuánto quieres guardar?</b>\n"
        f"[ - ]  {cantidad}  [ + ]\n"
        f"{barra} {cantidad} / {en_mano}"
    )

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("➖", callback_data=f"reg_menos_{cantidad}"),
         InlineKeyboardButton(f"{cantidad}", callback_data="reg_nada"),
         InlineKeyboardButton("➕", callback_data=f"reg_mas_{cantidad}")],
        [InlineKeyboardButton("10", callback_data="reg_set_10"),
         InlineKeyboardButton("50", callback_data="reg_set_50"),
         InlineKeyboardButton("100", callback_data="reg_set_100"),
         InlineKeyboardButton("500", callback_data="reg_set_500"),
         InlineKeyboardButton("Todo", callback_data="reg_todo")],
        [InlineKeyboardButton("⬇️ Retirar", callback_data=f"reg_retirar_{cantidad}"),
         InlineKeyboardButton("⬆️ Guardar", callback_data=f"reg_guardar_{cantidad}")],
        [InlineKeyboardButton("🎁 Enviar Regalo", callback_data="banco_regalo"),
         InlineKeyboardButton("🔄 Intercambiar fragmentos", callback_data="banco_cambiar")],
        [InlineKeyboardButton("📜 Historial", callback_data="banco_historial"),
         InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
        [InlineKeyboardButton("❌ Cerrar", callback_data="cerrar_banco")],
    ])

    if query:
        # Si ya hay foto, la edita. Si no, borra y manda foto nueva
        try:
            await editar_banco(query, "banco", texto, teclado)
        except:
            try:
                await query.message.delete()
            except:
                pass
            await query.message.reply_text(texto, reply_markup=teclado, parse_mode="HTML")
    else:
        await update.message.reply_text(texto, reply_markup=teclado, parse_mode="HTML")

async def banco(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await mostrar_banco(update, context, 100)

async def banco_callbacks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    user = update.effective_user
    try:
        await query.answer()
    except:
        pass

    if data == "reg_nada":
        return
    if data == "cerrar_banco":
        try:
            await query.message.delete()
        except:
            pass
        return
    if data.startswith("reg_mas_"):
        actual = int(data.split("_")[-1])
        en_mano = datos_usuario(user.id)['monedas']
        await mostrar_banco(update, context, min(actual + 10, en_mano))
        return
    if data.startswith("reg_menos_"):
        actual = int(data.split("_")[-1])
        await mostrar_banco(update, context, max(0, actual - 10))
        return
    if data.startswith("reg_set_"):
        await mostrar_banco(update, context, int(data.split("_")[-1]))
        return
    if data == "reg_todo":
        await mostrar_banco(update, context, datos_usuario(user.id)['monedas'])
        return
    if data.startswith("reg_guardar_"):
        cantidad = int(data.split("_")[-1])
        datos = datos_usuario(user.id)
        if cantidad > 0 and datos['monedas'] >= cantidad:
            datos['monedas'] -= cantidad
            datos['banco'] = datos.get('banco', 0) + cantidad
            guardar()
            agregar_historial(user.id, f"💰 Guardaste {cantidad} monedas en el banco")
            await query.answer(f"Guardaste {cantidad} ✅", show_alert=True)
        else:
            await query.answer("No tienes tanto 😭", show_alert=True)
        await mostrar_banco(update, context, 100)
        return
    if data.startswith("reg_retirar_"):
        cantidad = int(data.split("_")[-1])
        datos = datos_usuario(user.id)
        if cantidad > 0 and datos.get('banco', 0) >= cantidad:
            datos['banco'] -= cantidad
            datos['monedas'] += cantidad
            guardar()
            agregar_historial(user.id, f"🏛️ Retiraste {cantidad} monedas del banco")
            await query.answer(f"Retiraste {cantidad} ✅", show_alert=True)
        else:
            await query.answer("No tienes tanto en el banco 😭", show_alert=True)
        await mostrar_banco(update, context, 100)
        return
# ===== recibo.py - APARTADO DE RECIBOS / TICKETS =====
# Este archivo SOLO hace los recibos de compra
# Lo usan la tienda y el usuario para que no se haga bola

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from usuarios import datos_usuario  # Para leer tus monedas actualizadas

# ===== CREAR EL TEXTO DEL RECIBO =====
# Esta arma el ticket bonito con Antes / Pagaste / Ahora
def crear_texto_recibo(nombre, msg_extra, monedas_antes, precio, datos_actual):
    # nombre = lo que compraste, ej. "⭐ Fragmento"
    # msg_extra = lo que ganaste, ej. "⭐ Ganaste 1 fragmentos"
    # monedas_antes = cuánto tenías antes de comprar
    # precio = cuánto pagaste
    # datos_actual = tus datos ya actualizados
    texto = (
        f"🧾 <b>RECIBO DE DOÑA LUPE</b> 🧾\n"  # Título del recibo
        f"━━━━━━━━━━━━━━━\n\n"
        f"{nombre}\n"  # Lo que compraste
        f"{msg_extra}\n\n"  # Lo que ganaste
        f"🪙 Antes tenías: <b>{monedas_antes:,}</b>\n"  # Cuánto tenías antes
        f"💸 Pagaste: <b>{precio:,}</b>\n"  # Cuánto pagaste
        f"🪙 Ahora tienes: <b>{datos_actual['monedas']:,}</b>\n"  # Cuánto te quedó
        f"⭐ Fragmentos: <b>{datos_actual['fragmentos']}</b>\n"  # Tus fragmentos
        f"🏛️ En banco: <b>{datos_actual.get('banco', 0):,}</b>\n\n"  # Lo que tienes en el banco
        f"━━━━━━━━━━━━━━━\n"
        f"<i>¡Gracias por comprar en el Changarro! ✨</i>\n"
        f"<i>Ya está en tu inventario 🎒</i>"
    )
    return texto

# ===== TECLADO DEL RECIBO =====
# Estos son los botones que salen abajo del recibo
def teclado_recibo():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🧾 VER MIS RECIBOS", callback_data="mis_recibos")],  # Ver tu historial de compras
        [InlineKeyboardButton("🎒 VER MI INVENTARIO", callback_data="mi_inventario")],  # Ver lo que compraste
        [InlineKeyboardButton("🛍️ SEGUIR COMPRANDO", callback_data="tienda")],  # Volver a la tienda
        [InlineKeyboardButton("⬅️ VOLVER AL INICIO", callback_data="volver")],  # Volver al inicio
    ])

# ===== MOSTRAR EL RECIBO =====
# Esta borra la foto de la tienda y te manda el recibo como mensaje nuevo
# Así SÍ lo ves ahí mismo, sin tener que salirte
async def mostrar_recibo(query, nombre, msg_extra, monedas_antes, precio, user_id):
    datos_actual = datos_usuario(user_id)  # Vuelve a leer tus datos ya actualizados
    texto = crear_texto_recibo(nombre, msg_extra, monedas_antes, precio, datos_actual)  # Arma el ticket
    try:
        await query.message.delete()  # Borra la foto de la tienda para que no estorbe
    except:
        pass
    # Te manda el recibo como mensaje nuevo
    await query.message.reply_text(texto, reply_markup=teclado_recibo(), parse_mode="HTML")

# ===== VER MIS RECIBOS / HISTORIAL =====
# Esta te muestra tus últimos recibos, o sea tu historial
async def mostrar_mis_recibos(query, user_id):
    datos = datos_usuario(user_id)  # Lee tus datos
    hist = datos.get('historial', [])  # Saca tu historial
    if hist:
        # Si sí tienes compras, te las pone en lista
        lista = "\n".join([f"✦ {h}" for h in hist[:10]])  # Solo las últimas 10
    else:
        lista = "Aún no tienes recibos... ¡Ve al Changarro! 🛍️"
    texto = (
        f"🧾 <b>MIS RECIBOS</b> 🧾\n"  # Título
        f"<i>Tus últimas compras ✨</i>\n\n"
        f"━━━━━━━━━━━━━━━\n"
        f"{lista}\n"  # Tu lista de compras
        f"━━━━━━━━━━━━━━━\n\n"
        f"🪙 Ahora tienes: <b>{datos['monedas']:,}</b>\n"  # Cuánto tienes ahora
        f"⭐ Fragmentos: <b>{datos['fragmentos']}</b>"
    )
    # Te muestra los recibos
    try:
        await query.message.delete()
    except:
        pass
    await query.message.reply_text(texto, reply_markup=InlineKeyboardMarkup([
        [InlineKeyboardButton("🛍️ IR AL CHANGARRO", callback_data="tienda")],
        [InlineKeyboardButton("⬅️ VOLVER AL INICIO", callback_data="volver")],
    ]), parse_mode="HTML")
        
    # ===== VER ÚLTIMO RECIBO =====
# Solo cuando tú picas "VER RECIBO", te muestra el ticket completo
async def mostrar_ultimo_recibo(query, user_id):
    datos = datos_usuario(user_id)  # Lee tus datos
    ultimo = datos.get('ultimo_recibo')  # Saca tu última compra guardada
    if not ultimo:  # Si no has comprado nada todavía...
        await query.message.reply_text("Aún no tienes recibos... ¡Ve al Changarro! 🛍️")
        return
    # Si sí tienes, te arma el ticket con lo que guardamos
    texto = crear_texto_recibo(ultimo['nombre'], ultimo['msg_extra'], ultimo['antes'], ultimo['precio'], datos)
    try:
        await query.message.delete()
    except:
        pass
    await query.message.reply_text(texto, reply_markup=teclado_recibo(), parse_mode="HTML")
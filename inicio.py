# ===== inicio.py - INICIO, PERFIL, BANCO Y BOTONES =====
# Este archivo es el menú principal, tu perfil y tu banco

import os  # Para revisar si existen las fotos
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto  # Botones y fotos de Telegram
from telegram.ext import ContextTypes  # Para que el bot entienda los mensajes
from usuarios import datos_usuario, sumar_monedas, guardar, agregar_historial, USUARIOS  # Para leer tus monedas, guardar y ver usuarios
from fragmentos import mostrar_fragmentos  # Para mostrar el Museo
from museo import PROLOGO, SALAS, menu_museo, teclado_prologo, teclado_sala  # 🌌 MUSEO - Prólogo

# ===== FOTOS =====
# Aquí están las rutas de todas las fotos del bot
IMAGENES = {
    "inicio": "imagenes/fondo.jpg",
    "banco": "imagenes/bancos.jpg",
    "perfil": "imagenes/perfil.jpg",
    "tienda": "imagenes/tienda.jpg",
    "museo": "imagenes/museo.jpg",
    "recompensa": "imagenes/moneda.jpg",
    "guardar": "imagenes/guardar.jpg",
    "cambiar": "imagenes/cambiar.jpg",
    "historial": "imagenes/historial.jpg",
    "regalo": "imagenes/no tiene dinero.jpg",
    "retirar": "imagenes/retirar.jpg",
}

# ===== TECLADO DEL MENÚ PRINCIPAL =====
# Estos son los botones que salen en INICIO
def teclado_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🌙 Mi Eclipse", callback_data="mi_eclipse")],
        [InlineKeyboardButton("🎒 Mi Inventario", callback_data="mi_inventario")],
        [InlineKeyboardButton("🛍️ Changarro de Doña Lupe", callback_data="tienda")],
        [InlineKeyboardButton("🧾 Mis Recibos", callback_data="mis_recibos")],
        [InlineKeyboardButton("🌌 Museo del Universo", callback_data="museo")],
        [InlineKeyboardButton("🏛️ Banco Celestial", callback_data="banco")],
        [InlineKeyboardButton("🎁 Recompensa Diaria", callback_data="recompensa")],
    ])

# ===== FUNCIÓN PARA EDITAR TEXTO =====
async def editar(query, texto, teclado):
    try:
        await query.edit_message_text(texto, reply_markup=teclado, parse_mode="HTML")
    except:
        try:
            await query.edit_message_caption(caption=texto, reply_markup=teclado, parse_mode="HTML")
        except:
            pass

# ===== FUNCIÓN PARA EDITAR CON FOTO =====
async def editar_con_foto(query, nombre_foto, texto, teclado):
    ruta = IMAGENES.get(nombre_foto)
    if not ruta or not os.path.exists(ruta):
        await editar(query, texto, teclado)
        return
    try:
        with open(ruta, "rb") as foto:
            await query.edit_message_media(
                media=InputMediaPhoto(media=foto, caption=texto, parse_mode="HTML"),
                reply_markup=teclado
            )
    except:
        try:
            await query.message.delete()
        except:
            pass
        with open(ruta, "rb") as foto:
            await query.message.reply_photo(photo=foto, caption=texto, reply_markup=teclado, parse_mode="HTML")

# ===== COMANDO /start =====
async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    datos = datos_usuario(user.id)
    texto = (
        f"✨ HAS DESPERTADO EN EL ECLIPSE ✨\n\n"
        f"🌑 Bienvenida, {user.first_name} 🌑\n\n"
        f"🪙 Monedas: {datos['monedas']:,}\n"
        f"⭐ Fragmentos: {datos['fragmentos']}\n"
        f"🏛️ En banco: {datos.get('banco', 0):,}\n\n"
        "¿A dónde viajamos hoy, alma viajera? ✨"
    )
    if update.message:
        ruta = IMAGENES.get("inicio")
        if ruta and os.path.exists(ruta):
            with open(ruta, "rb") as foto:
                await update.message.reply_photo(photo=foto, caption=texto, reply_markup=teclado_menu(), parse_mode="HTML")
            return
        await update.message.reply_text(texto, reply_markup=teclado_menu(), parse_mode="HTML")
    else:
        await editar_con_foto(update.callback_query, "inicio", texto, teclado_menu())

# ===== COMANDO /miid =====
async def miid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🌑 Tu ID es:\n\n`{update.effective_user.id}`\n\nPásaselo a quien te quiera regalar 🎁")

# ===== TODOS LOS BOTONES =====
async def botones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user = query.from_user
    datos = datos_usuario(user.id)

    # ===== VOLVER / INICIO =====
    if query.data == "volver":
        datos = datos_usuario(user.id)
        texto = (
            f"✨ HAS DESPERTADO EN EL ECLIPSE ✨\n\n"
            f"🌑 Bienvenida, {user.first_name} 🌑\n\n"
            f"🪙 Monedas: {datos['monedas']:,}\n"
            f"⭐ Fragmentos: {datos['fragmentos']}\n"
            f"🏛️ En banco: {datos.get('banco', 0):,}\n\n"
            "¿A dónde viajamos hoy? ✨"
        )
        await editar_con_foto(query, "inicio", texto, teclado_menu())
        return

    # ===== MI ECLIPSE / PERFIL =====
    if query.data == "mi_eclipse":
        datos = datos_usuario(user.id)
        signo = datos.get('signo', 'Sin elegir ✨')
        num_estrellas = min(5, max(1, datos['fragmentos'] // 5 + 1))
        estrellas = "⭐" * num_estrellas + "✦" * (5 - num_estrellas)
        mascota = datos.get('mascota', 'Sin mascota 🥺')
        eclipse_actual = datos.get('eclipse', 'Eclipse Rosa 🌸')
        coleccion = datos.get('coleccion', [])
        texto = (
            "🌙 <b>TU ECLIPSE</b> 🌙\n"
            "<i>Perfil de viajera ✨</i>\n\n"
            "━━━━━━━━━━━━━━━\n"
            f"👑 Nivel: <b>{datos['nivel']}</b> ✨\n"
            f"👤 ID: <code>{user.id}</code> 📋\n"
            f"♐ Signo: <b>{signo}</b>\n"
            f"🌟 Estrella Estelar: {estrellas}\n"
            f"🐾 Mascota: <b>{mascota}</b>\n"
            f"🌑 Eclipse: <b>{eclipse_actual}</b>\n"
            f"🎒 Colección: <b>{len(coleccion)} cosas</b>\n"
            "━━━━━━━━━━━━━━━\n\n"
            f"🪙 <b>Monedas</b>\n"
            f"<b>{datos['monedas']:,}</b>\n"
            f"✨ Saldo disponible\n\n"
            f"💜✨ <b>Tus Fragmentos</b>\n"
            f"<b>{datos['fragmentos']}</b>\n"
            f"🏛️ En banco: <b>{datos.get('banco', 0):,}</b>\n\n"
            "━━━━━━━━━━━━━━━\n"
            "<i>Bienvenida de nuevo, alma viajera...</i>\n"
            "<i>Que tu camino en el Eclipse sea brillante ✨</i>"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("♐ Elegir mi Signo", callback_data="elegir_signo")],
            [InlineKeyboardButton("🎒 Mi Inventario", callback_data="mi_inventario")],
            [InlineKeyboardButton("📋 Copiar mi ID", callback_data="copiar_id")],
            [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
        ])
        await editar_con_foto(query, "perfil", texto, teclado)
        return

    # ===== MI INVENTARIO =====
    if query.data == "mi_inventario" or query.data == "mi_coleccion":
        datos = datos_usuario(user.id)
        mascota = datos.get('mascota', 'Sin mascota 🥺')
        eclipse_actual = datos.get('eclipse', 'Eclipse Rosa 🌸')
        coleccion = datos.get('coleccion', [])
        if coleccion:
            lista_coleccion = "\n".join([f"✦ {c}" for c in coleccion])
        else:
            lista_coleccion = "Aún no tienes nada... ¡Ve al Changarro! 🛍️"
        texto = (
            "🎒 <b>MI INVENTARIO</b> 🎒\n"
            "<i>Todo lo que compraste en el Changarro ✨</i>\n\n"
            "━━━━━━━━━━━━━━━\n"
            f"🐾 <b>Mascota:</b> {mascota}\n"
            f"🌑 <b>Eclipse:</b> {eclipse_actual}\n"
            f"👑 <b>Nivel:</b> {datos['nivel']}\n\n"
            f"🎒 <b>Tus cosas ({len(coleccion)}):</b>\n"
            f"{lista_coleccion}\n"
            "━━━━━━━━━━━━━━━\n\n"
            f"🪙 Monedas: <b>{datos['monedas']:,}</b>\n"
            f"⭐ Fragmentos: <b>{datos['fragmentos']}</b>\n"
            f"🏛️ En banco: <b>{datos.get('banco', 0):,}</b>"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🛍️ IR AL CHANGARRO", callback_data="tienda")],
            [InlineKeyboardButton("🌙 VER MI ECLIPSE", callback_data="mi_eclipse")],
            [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
        ])
        await editar_con_foto(query, "perfil", texto, teclado)
        return

    # ===== COPIAR ID =====
    if query.data == "copiar_id":
        texto = (
            f"📋 <b>TU ID</b> 📋\n\n"
            f"<code>{user.id}</code>\n\n"
            "¡Cópialo! Mantén presionado el número para copiarlo.\n"
            "Pásaselo a quien te quiera mandar un regalo 🎁"
        )
        await editar(query, texto, InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ VOLVER A MI ECLIPSE", callback_data="mi_eclipse")]
        ]))
        return

    # ===== ELEGIR SIGNO =====
    if query.data == "elegir_signo":
        texto = "♐ <b>ELIGE TU SIGNO</b> ♐\n\n¿Cuál es tu signo, alma viajera? ✨\nTe va a salir en tu perfil como en tu foto."
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("♈ Aries", callback_data="signo_Aries ♈"), InlineKeyboardButton("♉ Tauro", callback_data="signo_Tauro ♉")],
            [InlineKeyboardButton("♊ Géminis", callback_data="signo_Géminis ♊"), InlineKeyboardButton("♋ Cáncer", callback_data="signo_Cáncer ♋")],
            [InlineKeyboardButton("♌ Leo", callback_data="signo_Leo ♌"), InlineKeyboardButton("♍ Virgo", callback_data="signo_Virgo ♍")],
            [InlineKeyboardButton("♎ Libra", callback_data="signo_Libra ♎"), InlineKeyboardButton("♏ Escorpio", callback_data="signo_Escorpio ♏")],
            [InlineKeyboardButton("♐ Sagitario", callback_data="signo_Sagitario ♐"), InlineKeyboardButton("♑ Capricornio", callback_data="signo_Capricornio ♑")],
            [InlineKeyboardButton("♒ Acuario", callback_data="signo_Acuario ♒"), InlineKeyboardButton("♓ Piscis", callback_data="signo_Piscis ♓")],
            [InlineKeyboardButton("⬅️ VOLVER", callback_data="mi_eclipse")],
        ])
        await editar(query, texto, teclado)
        return

    # ===== GUARDAR TU SIGNO =====
    if query.data.startswith("signo_"):
        nuevo_signo = query.data.replace("signo_", "")
        datos = datos_usuario(user.id)
        datos['signo'] = nuevo_signo
        guardar()
        agregar_historial(user.id, f"♐ Elegiste tu signo: {nuevo_signo}")
        texto = f"✅ <b>¡LISTO!</b> ✅\n\n♐ Tu signo ahora es: <b>{nuevo_signo}</b>\n\n¡Ya sale en tu perfil, como en tu foto! ✨"
        await editar(query, texto, InlineKeyboardMarkup([[InlineKeyboardButton("🌙 VER MI PERFIL", callback_data="mi_eclipse")]]))
        return

    # ===== RECIBOS - YA ARREGLADO, AHORA SÍ FUERA DEL SIGNO =====
    if query.data == "mis_recibos":
        from recibo import mostrar_mis_recibos
        await mostrar_mis_recibos(query, user.id)
        return

    if query.data == "ver_ultimo_recibo":
        from recibo import mostrar_ultimo_recibo
        await mostrar_ultimo_recibo(query, user.id)
        return

    # ===== TIENDA =====
    if query.data == "tienda" or query.data.startswith("tienda_") or query.data.startswith("comprar_"):
        from tienda import manejar_tienda
        if await manejar_tienda(query, datos, user):
            return

    # ===== BANCO =====
    if query.data == "banco":
        datos = datos_usuario(user.id)
        texto = (
            "✨ HAS DESPERTADO EN EL ECLIPSE ✨\n\n"
            "🏛️ <b>BANCO CELESTIAL</b> 🏛️\n"
            "<i>Tu pequeño tesoro bajo las estrellas</i>\n\n"
            "━━━━━━━━━━━━━━━\n"
            f"🪙 <b>MONEDAS:</b> {datos['monedas']:,}\n"
            f"   Saldo disponible\n\n"
            f"💜 <b>FRAGMENTOS:</b> {datos['fragmentos']}\n"
            f"   Fragmentos guardados\n\n"
            f"🏛️ <b>EN EL BANCO:</b> {datos.get('banco', 0):,} monedas\n"
            "━━━━━━━━━━━━━━━\n\n"
            "<i>«Todo tesoro guarda una historia\n"
            "bajo la luz del Eclipse» ✨</i>"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("💰 Guardar monedas", callback_data="banco_guardar")],
            [InlineKeyboardButton("🔄 Intercambiar fragmentos", callback_data="banco_cambiar")],
            [InlineKeyboardButton("📜 Historial de movimientos", callback_data="banco_historial")],
            [InlineKeyboardButton("🎁 Enviar un regalo", callback_data="banco_regalo")],
            [InlineKeyboardButton("🏛️ Mis transacciones / Retirar", callback_data="banco_retirar")],
            [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
        ])
        await editar_con_foto(query, "banco", texto, teclado)
        return

    # ===== BANCO: GUARDAR =====
    if query.data == "banco_guardar":
        datos = datos_usuario(user.id)
        texto = (
            "💰 <b>GUARDAR MONEDAS</b> 💰\n\n"
            f"🪙 En mano: <b>{datos['monedas']:,}</b>\n"
            f"🏛️ En banco: <b>{datos.get('banco', 0):,}</b>\n\n"
            "¿Cuánto quieres guardar, alma viajera? ✨"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("Guardar 10 🪙", callback_data="guardar_10")],
            [InlineKeyboardButton("Guardar 50 🪙", callback_data="guardar_50")],
            [InlineKeyboardButton("Guardar 100 🪙", callback_data="guardar_100")],
            [InlineKeyboardButton("Guardar 500 🪙", callback_data="guardar_500")],
            [InlineKeyboardButton("Guardar 1000 🪙", callback_data="guardar_1000")],
            [InlineKeyboardButton("Guardar 5000 🪙", callback_data="guardar_5000")],
            [InlineKeyboardButton("Guardar 10000 🪙", callback_data="guardar_10000")],
            [InlineKeyboardButton("Guardar TODO 🪙", callback_data="guardar_todo")],
            [InlineKeyboardButton("✏️ OTRA CANTIDAD...", callback_data="guardar_otra")],
            [InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")],
        ])
        await editar_con_foto(query, "guardar", texto, teclado)
        return

    if query.data == "guardar_otra":
        datos = datos_usuario(user.id)
        context.user_data['esperando'] = 'guardar'
        texto = f"✏️ <b>OTRA CANTIDAD</b> ✏️\n\n🪙 Tienes: <b>{datos['monedas']}</b> monedas\n\nEscríbeme solo el número que quieres guardar.\nEjemplo: <code>250</code>"
        await editar_con_foto(query, "guardar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco_guardar")]]))
        return

    if query.data.startswith("guardar_"):
        datos = datos_usuario(user.id)
        cantidad = datos['monedas'] if query.data == "guardar_todo" else int(query.data.replace("guardar_", ""))
        if cantidad <= 0:
            await editar_con_foto(query, "guardar", "😭 ¡No tienes nada que guardar!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_guardar")]]))
            return
        if datos['monedas'] >= cantidad:
            datos['monedas'] -= cantidad
            datos['banco'] = datos.get('banco', 0) + cantidad
            guardar()
            agregar_historial(user.id, f"💰 Guardaste {cantidad} monedas en el banco")
            datos = datos_usuario(user.id)
            texto = f"✅ <b>¡GUARDADO!</b> ✅\n\n💰 Guardaste <b>{cantidad}</b> monedas\n🏛️ En banco: <b>{datos['banco']:,}</b>\n🪙 Te quedan: <b>{datos['monedas']:,}</b>"
            await editar_con_foto(query, "guardar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        else:
            await editar_con_foto(query, "guardar", f"😭 ¡No tienes {cantidad} monedas!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_guardar")]]))
        return

    # ===== BANCO: RETIRAR =====
    if query.data == "banco_retirar":
        datos = datos_usuario(user.id)
        texto = (
            "🏛️ <b>MIS TRANSACCIONES / RETIRAR</b> 🏛️\n\n"
            f"🏛️ En banco: <b>{datos.get('banco', 0):,}</b>\n"
            f"🪙 En mano: <b>{datos['monedas']:,}</b>\n\n"
            "¿Cuánto quieres retirar? ✨"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("Retirar 10 🪙", callback_data="retirar_10")],
            [InlineKeyboardButton("Retirar 50 🪙", callback_data="retirar_50")],
            [InlineKeyboardButton("Retirar 100 🪙", callback_data="retirar_100")],
            [InlineKeyboardButton("Retirar 500 🪙", callback_data="retirar_500")],
            [InlineKeyboardButton("Retirar 1000 🪙", callback_data="retirar_1000")],
            [InlineKeyboardButton("Retirar 5000 🪙", callback_data="retirar_5000")],
            [InlineKeyboardButton("Retirar 10000 🪙", callback_data="retirar_10000")],
            [InlineKeyboardButton("Retirar TODO 🪙", callback_data="retirar_todo")],
            [InlineKeyboardButton("✏️ OTRA CANTIDAD...", callback_data="retirar_otra")],
            [InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")],
        ])
        await editar_con_foto(query, "retirar", texto, teclado)
        return

    if query.data == "retirar_otra":
        datos = datos_usuario(user.id)
        context.user_data['esperando'] = 'retirar'
        texto = f"✏️ <b>OTRA CANTIDAD</b> ✏️\n\n🏛️ En banco: <b>{datos.get('banco', 0)}</b>\n\nEscríbeme solo el número que quieres retirar.\nEjemplo: <code>250</code>"
        await editar_con_foto(query, "retirar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco_retirar")]]))
        return

    if query.data.startswith("retirar_"):
        datos = datos_usuario(user.id)
        banco_actual = datos.get('banco', 0)
        cantidad = banco_actual if query.data == "retirar_todo" else int(query.data.replace("retirar_", ""))
        if banco_actual >= cantidad and cantidad > 0:
            datos['banco'] -= cantidad
            datos['monedas'] += cantidad
            guardar()
            agregar_historial(user.id, f"🏛️ Retiraste {cantidad} monedas del banco")
            texto = f"✅ <b>¡RETIRADO!</b> ✅\n\n🏛️ Retiraste <b>{cantidad}</b>\n🪙 Ahora tienes: <b>{datos['monedas']:,}</b>"
            await editar_con_foto(query, "retirar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        else:
            await editar_con_foto(query, "retirar", "😭 ¡No tienes tanto en el banco!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_retirar")]]))
        return

    # ===== BANCO: CAMBIAR FRAGMENTOS =====
    if query.data == "banco_cambiar":
        datos = datos_usuario(user.id)
        texto = (
            "🔄 <b>INTERCAMBIAR FRAGMENTOS</b> 🔄\n\n"
            f"⭐ Tienes: <b>{datos['fragmentos']}</b> fragmentos\n"
            f"🪙 Tienes: <b>{datos['monedas']:,}</b> monedas\n\n"
            "1 fragmento = 100 monedas\n"
            "Elige cuántos quieres cambiar ✨"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("Cambiar 1 ⭐ = 100 🪙", callback_data="cambiar_1")],
            [InlineKeyboardButton("Cambiar 2 ⭐ = 200 🪙", callback_data="cambiar_2")],
            [InlineKeyboardButton("Cambiar 5 ⭐ = 500 🪙", callback_data="cambiar_5")],
            [InlineKeyboardButton("Cambiar 10 ⭐ = 1000 🪙", callback_data="cambiar_10")],
            [InlineKeyboardButton("Cambiar 20 ⭐ = 2000 🪙", callback_data="cambiar_20")],
            [InlineKeyboardButton("Cambiar TODOS ⭐", callback_data="cambiar_todo")],
            [InlineKeyboardButton("✏️ OTRA CANTIDAD...", callback_data="cambiar_otra")],
            [InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")],
        ])
        await editar_con_foto(query, "cambiar", texto, teclado)
        return

    if query.data == "cambiar_otra":
        datos = datos_usuario(user.id)
        context.user_data['esperando'] = 'cambiar'
        texto = f"✏️ <b>OTRA CANTIDAD</b> ✏️\n\n⭐ Tienes: <b>{datos['fragmentos']}</b> fragmentos\n\nEscríbeme cuántos fragmentos quieres cambiar.\nEjemplo: <code>3</code>"
        await editar_con_foto(query, "cambiar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco_cambiar")]]))
        return

    if query.data.startswith("cambiar_"):
        datos = datos_usuario(user.id)
        cant = datos['fragmentos'] if query.data == "cambiar_todo" else int(query.data.replace("cambiar_", ""))
        if cant > 0 and datos['fragmentos'] >= cant:
            datos['fragmentos'] -= cant
            datos['monedas'] += cant * 100
            guardar()
            agregar_historial(user.id, f"🔄 Cambiaste {cant} fragmentos por {cant*100} monedas")
            texto = f"✅ <b>¡CAMBIADO!</b> ✅\n\n⭐ Cambiaste <b>{cant}</b> fragmentos\n🪙 Ganaste <b>{cant*100}</b> monedas\n🪙 Ahora tienes: <b>{datos['monedas']:,}</b> monedas"
            await editar_con_foto(query, "cambiar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        else:
            await editar_con_foto(query, "cambiar", f"😭 ¡Te faltan fragmentos! Tienes {datos['fragmentos']}", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_cambiar")]]))
        return

    # ===== BANCO: REGALO =====
    if query.data == "banco_regalo":
        context.user_data['esperando'] = 'regalo_id'
        texto = (
            "🎁 <b>ENVIAR UN REGALO</b> 🎁\n\n"
            "¡Vas a regalarle a otra alma viajera!\n\n"
            "<b>PASO 1 de 2:</b>\n"
            "Escríbeme el ID de la persona.\n"
            "¿Cómo lo consigue? Que te mande su ID, o que le pique a /start y te lo pase.\n\n"
            "Ejemplo: <code>123456789</code>\n\n"
            "Si no sabes tu ID, escribe /miid"
        )
        await editar_con_foto(query, "regalo", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco")]]))
        return

    # ===== BANCO: HISTORIAL =====
    if query.data == "banco_historial":
        datos = datos_usuario(user.id)
        hist = datos.get('historial', [])
        lista = "\n".join([f"✦ {h}" for h in hist]) if hist else "Aun no tienes movimientos... ve a guardar algo ✨"
        texto = f"📜 <b>HISTORIAL DE MOVIMIENTOS</b> 📜\n\n{lista}"
        await editar_con_foto(query, "historial", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        return

    # ===== RECOMPENSA DIARIA =====
    if query.data == "recompensa":
        datos = datos_usuario(user.id)
        datos['monedas'] += 50
        guardar()
        agregar_historial(user.id, "🎁 Recompensa diaria +50 monedas")
        datos = datos_usuario(user.id)
        texto = f"🎁 <b>RECOMPENSA DIARIA</b> 🎁\n\n¡Ganaste 50 monedas!\n🪙 Ahora tienes: <b>{datos['monedas']:,}</b> monedas"
        teclado = InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")]])
        await editar_con_foto(query, "recompensa", texto, teclado)
        return

    # ===== 🌌 MUSEO DEL UNIVERSO - PRÓLOGO =====
    if query.data == "museo" or query.data == "museo_menu":
        texto = (
            "🏛️ <b>MUSEO DEL UNIVERSO</b> 🏛️\n\n"
            "<i>Aquí ninguna historia se pierde.</i>\n\n"
            "Bienvenido, viajero...\n"
            "Antes de continuar, quiero contarte una historia.\n\n"
            "Elige qué quieres descubrir:"
        )
        await editar_con_foto(query, "museo", texto, menu_museo())
        return

    if query.data.startswith("museo_prologo_"):
        i = int(query.data.split("_")[-1])
        texto_p, foto = PROLOGO[i]
        try:
            await query.message.delete()
        except:
            pass
        if foto:
            await query.message.reply_photo(photo=foto, caption=texto_p, reply_markup=teclado_prologo(i), parse_mode="HTML")
        else:
            await query.message.reply_text(texto_p, reply_markup=teclado_prologo(i), parse_mode="HTML")
        return

    if query.data.startswith("museo_sala_"):
        sala = query.data.replace("museo_sala_", "")
        titulo, texto_sala = SALAS[sala]
        texto = f"<b>{titulo}</b>\n\n{texto_sala}"
        await editar_con_foto(query, "museo", texto, teclado_sala())
        return

    # ===== SI NO ERA NINGÚN BOTÓN, VA A FRAGMENTOS =====
    try:
        await mostrar_fragmentos(query, datos)
    except:
        pass

# ===== RECIBE LO QUE ESCRIBES =====
async def recibir_cantidad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    esperando = context.user_data.get('esperando')
    if not esperando:
        return
    user = update.effective_user
    texto_user = update.message.text.strip()
    datos = datos_usuario(user.id)

    if esperando == 'guardar':
        try:
            cantidad = int(texto_user)
        except:
            await update.message.reply_text("😭 Escribe solo un número, ejemplo: 250")
            return
        context.user_data['esperando'] = None
        datos = datos_usuario(user.id)
        if cantidad <= 0 or datos['monedas'] < cantidad:
            await update.message.reply_text(f"😭 ¡No tienes {cantidad} monedas! Tienes {datos['monedas']}")
            return
        datos['monedas'] -= cantidad
        datos['banco'] = datos.get('banco', 0) + cantidad
        guardar()
        agregar_historial(user.id, f"💰 Guardaste {cantidad} monedas en el banco")
        await update.message.reply_text(f"✅ ¡GUARDADO! ✅\n\n💰 Guardaste {cantidad}\n🏛️ En banco: {datos['banco']:,}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        return

    if esperando == 'retirar':
        try:
            cantidad = int(texto_user)
        except:
            await update.message.reply_text("😭 Escribe solo un número, ejemplo: 250")
            return
        context.user_data['esperando'] = None
        datos = datos_usuario(user.id)
        if cantidad <= 0 or datos.get('banco', 0) < cantidad:
            await update.message.reply_text(f"😭 ¡No tienes tanto en el banco! Tienes {datos.get('banco', 0)}")
            return
        datos['banco'] -= cantidad
        datos['monedas'] += cantidad
        guardar()
        agregar_historial(user.id, f"🏛️ Retiraste {cantidad} monedas")
        await update.message.reply_text(f"✅ ¡RETIRADO! ✅\n\n🏛️ Retiraste {cantidad}\n🪙 Ahora tienes: {datos['monedas']:,}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        return

    if esperando == 'cambiar':
        try:
            cant = int(texto_user)
        except:
            await update.message.reply_text("😭 Escribe solo un número, ejemplo: 3")
            return
        context.user_data['esperando'] = None
        datos = datos_usuario(user.id)
        if cant <= 0 or datos['fragmentos'] < cant:
            await update.message.reply_text(f"😭 ¡Te faltan fragmentos! Tienes {datos['fragmentos']}")
            return
        datos['fragmentos'] -= cant
        datos['monedas'] += cant * 100
        guardar()
        agregar_historial(user.id, f"🔄 Cambiaste {cant} fragmentos por {cant*100} monedas")
        await update.message.reply_text(f"✅ ¡CAMBIADO! ✅\n\n⭐ Cambiaste {cant} fragmentos\n🪙 Ganaste {cant*100} monedas", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        return

    if esperando == 'regalo_id':
        try:
            id_destino = int(texto_user)
        except:
            await update.message.reply_text("😭 El ID son solo números. Ejemplo: 123456789")
            return
        if str(id_destino) not in USUARIOS:
            await update.message.reply_text("😭 Esa persona aún no ha usado el bot. Dile que le pique a /start primero y luego me pasas su ID.")
            return
        context.user_data['regalo_para'] = id_destino
        context.user_data['esperando'] = 'regalo_cantidad'
        await update.message.reply_text(
            f"✅ ¡Encontrada! 🎁\n\nPASO 2 de 2:\n¿Cuántas monedas le quieres regalar a {id_destino}?\n\n🪙 Tú tienes: {datos['monedas']} monedas\n\nEscríbeme solo el número. Ejemplo: `50`"
        )
        return

    if esperando == 'regalo_cantidad':
        try:
            cantidad = int(texto_user)
        except:
            await update.message.reply_text("😭 Escribe solo un número. Ejemplo: 50")
            return
        id_destino = context.user_data.get('regalo_para')
        context.user_data['esperando'] = None
        datos = datos_usuario(user.id)
        if cantidad <= 0 or datos['monedas'] < cantidad:
            await update.message.reply_text(f"😭 ¡No tienes {cantidad} monedas! Tienes {datos['monedas']}")
            return
        datos['monedas'] -= cantidad
        guardar()
        datos_destino = datos_usuario(id_destino)
        datos_destino['monedas'] += cantidad
        guardar()
        agregar_historial(user.id, f"🎁 Regalaste {cantidad} monedas a {id_destino}")
        agregar_historial(id_destino, f"🎁 Recibiste {cantidad} monedas de {user.first_name} ({user.id})")
        await update.message.reply_text(f"🎁 ¡REGALO ENVIADO! 🎁\n\n💌 Le mandaste {cantidad} monedas a {id_destino}\n🪙 Te quedan: {datos_usuario(user.id)['monedas']} monedas", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        try:
            await context.bot.send_message(chat_id=id_destino, text=f"🎁 ¡TE LLEGÓ UN REGALO! 🎁\n\n💌 {user.first_name} te regaló {cantidad} monedas en el Banco Celestial ✨\n\n🪙 Ahora tienes: {datos_usuario(id_destino)['monedas']} monedas")
        except:
            pass
        return
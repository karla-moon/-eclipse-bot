# ===== inicio.py - INICIO, PERFIL, BANCO Y BOTONES - DISEÑO NUEVO + FOTOS BANCO + MUSEO MISTERIOSO + FIX QUERY TOO OLD =====
import os
import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto
from telegram.ext import ContextTypes
from usuarios import datos_usuario, sumar_monedas, guardar, agregar_historial, USUARIOS
from fragmentos import mostrar_fragmentos
from museo import PROLOGO, SALAS, menu_museo, teclado_prologo, teclado_sala
from banco import editar_banco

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

def teclado_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🌙  Mi Eclipse", callback_data="mi_eclipse"),
         InlineKeyboardButton("🎒  Inventario", callback_data="mi_inventario")],
        [InlineKeyboardButton("🛍️  Changarro", callback_data="tienda"),
         InlineKeyboardButton("🧾  Recibos", callback_data="mis_recibos")],
        [InlineKeyboardButton("🌌  Museo", callback_data="museo"),
         InlineKeyboardButton("🏛️  Banco", callback_data="banco")],
        [InlineKeyboardButton("🎁  Recompensa", callback_data="recompensa"),
         InlineKeyboardButton("🗺️  Expediciones", callback_data="expediciones")],
    ])

def teclado_numerico(tipo):
    prefijo = "tecla_id_" if tipo == "regalo_id" else "tecla_monto_"
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("1", callback_data=f"{prefijo}1"),
         InlineKeyboardButton("2", callback_data=f"{prefijo}2"),
         InlineKeyboardButton("3", callback_data=f"{prefijo}3")],
        [InlineKeyboardButton("4", callback_data=f"{prefijo}4"),
         InlineKeyboardButton("5", callback_data=f"{prefijo}5"),
         InlineKeyboardButton("6", callback_data=f"{prefijo}6")],
        [InlineKeyboardButton("7", callback_data=f"{prefijo}7"),
         InlineKeyboardButton("8", callback_data=f"{prefijo}8"),
         InlineKeyboardButton("9", callback_data=f"{prefijo}9")],
        [InlineKeyboardButton("❌", callback_data=f"{prefijo}borrar"),
         InlineKeyboardButton("0", callback_data=f"{prefijo}0"),
         InlineKeyboardButton("✔️", callback_data=f"{prefijo}ok")],
        [InlineKeyboardButton("❌ Cancelar", callback_data=f"{prefijo}cancelar")],
    ])

async def editar(query, texto, teclado):
    try:
        await query.edit_message_text(texto, reply_markup=teclado, parse_mode="HTML")
    except:
        try:
            await query.edit_message_caption(caption=texto, reply_markup=teclado, parse_mode="HTML")
        except:
            pass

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

def texto_inicio(user, datos, arq):
    return (
        f"✦ ─────────────── ✦\n"
        f"      🌑  𝐄𝐂𝐋𝐈𝐏𝐒𝐄  🌑\n"
        f"✦ ─────────────── ✦\n\n"
        f"  ✧  𝓗𝓪𝓼 𝓭𝓮𝓼𝓹𝓮𝓻𝓽𝓪𝓭𝓸, {user.first_name}  ✧\n\n"
        f"┌ ────────────── ┐\n"
        f"│  🪙  <b>{datos['monedas']:,}</b>  monedas\n"
        f"│  ⭐  <b>{datos['fragmentos']}</b>  fragmentos\n"
        f"│  🏛️  <b>{datos.get('banco', 0):,}</b>  en banco\n"
        f"│  ❤️  <b>{datos.get('energia', 100)}/100</b>  energía\n"
        f"└ ────────────── ┘\n\n"
        f"  ✨  𝐗𝐏  <b>{datos.get('experiencia', 0)}/100</b>  ·  👑  𝐍𝐯 {datos.get('nivel', 1)}\n"
        f"  🏛️  𝐀𝐫𝐪𝐮𝐞ó𝐥𝐨𝐠𝐚  𝐍𝐯 {arq.get('nivel_arq', 1)}  ·  ⛏️  {arq.get('excavaciones_hechas', 0)} excavaciones\n\n"
        f"  ───  ･  ｡  ✦  ｡  ･  ───\n"
        f"  <i>¿A dónde viajamos hoy?</i>  🌙"
    )

async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    datos = datos_usuario(user.id)
    try:
        from rpg_datos import datos_rpg
        datos = datos_rpg(user.id)
    except: pass
    arq = datos.get('arqueologia', {})
    texto = texto_inicio(user, datos, arq)
    if update.message:
        ruta = IMAGENES.get("inicio")
        if ruta and os.path.exists(ruta):
            with open(ruta, "rb") as foto:
                await update.message.reply_photo(photo=foto, caption=texto, reply_markup=teclado_menu(), parse_mode="HTML")
            return
        await update.message.reply_text(texto, reply_markup=teclado_menu(), parse_mode="HTML")
    else:
        await editar_con_foto(update.callback_query, "inicio", texto, teclado_menu())

async def miid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"🌑 Tu ID es:\n\n`{update.effective_user.id}`\n\nPásaselo a quien te quiera regalar 🎁")

async def botones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    # ===== FIX: Si el botón es viejo, no se rompe, solo lo ignora =====
    try:
        await query.answer()
    except:
        pass
    user = query.from_user
    datos = datos_usuario(user.id)

    if query.data == "expediciones" or query.data == "excavaciones" or query.data.startswith("excv_"):
        from excavaciones import manejar_excavaciones
        await manejar_excavaciones(query, user.id)
        return
    if query.data.startswith("usar_"):
        from rpg_objetos import usar_objeto
        await usar_objeto(query, user.id)
        return

    if query.data == "volver":
        datos = datos_usuario(user.id)
        try:
            from rpg_datos import datos_rpg
            datos = datos_rpg(user.id)
        except: pass
        arq = datos.get('arqueologia', {})
        texto = texto_inicio(user, datos, arq)
        await editar_con_foto(query, "inicio", texto, teclado_menu())
        return

    if query.data == "banco":
        from banco import mostrar_banco
        await mostrar_banco(update, context, 100)
        return

    if query.data == "mi_eclipse":
        datos = datos_usuario(user.id)
        try:
            from rpg_datos import datos_rpg
            datos = datos_rpg(user.id)
        except: pass
        signo = datos.get('signo', 'Sin elegir ✨')
        num_estrellas = min(5, max(1, datos['fragmentos'] // 5 + 1))
        estrellas = "⭐" * num_estrellas + "✦" * (5 - num_estrellas)
        mascota = datos.get('mascota', 'Sin mascota 🥺')
        eclipse_actual = datos.get('eclipse', 'Eclipse Rosa 🌸')
        coleccion = datos.get('coleccion', [])
        arq = datos.get('arqueologia', {})
        texto = (
            f"✦ ─────────────── ✦\n"
            f"   🌙  𝐓𝐔  𝐄𝐂𝐋𝐈𝐏𝐒𝐄  🌙\n"
            f"✦ ─────────────── ✦\n\n"
            f"  ✧  𝓟𝓮𝓻𝓯𝓲𝓵 𝓭𝓮 𝓿𝓲𝓪𝓳𝓮𝓻𝓪  ✧\n\n"
            f"┌ ────────────── ┐\n"
            f"│  👑  𝐍𝐢𝐯𝐞𝐥 <b>{datos.get('nivel', 1)}</b> · {datos.get('rango', '')}\n"
            f"│  ❤️  <b>{datos.get('energia', 100)}/100</b> energía\n"
            f"│  ✨  𝐗𝐏 <b>{datos.get('experiencia', 0)}/100</b>\n"
            f"│  🏛️  𝐀𝐫𝐪𝐮𝐞ó𝐥𝐨𝐠𝐚 𝐍𝐯 <b>{arq.get('nivel_arq', 1)}</b> · XP {arq.get('exp_arq', 0)}/100\n"
            f"│  ⛏️  <b>{arq.get('excavaciones_hechas', 0)}</b> excavaciones · 🗺️ {len(arq.get('zonas_descubiertas', []))}/5 zonas\n"
            f"└ ────────────── ┘\n\n"
            f"  👤  𝐈𝐃  <code>{user.id}</code>\n"
            f"  ♐  𝐒𝐢𝐠𝐧𝐨  <b>{signo}</b>\n"
            f"  🌟  {estrellas}\n"
            f"  🐾  <b>{mascota}</b>\n"
            f"  🌑  <b>{eclipse_actual}</b>\n"
            f"  🎒  <b>{len(coleccion)} cosas</b> en colección\n\n"
            f"┌ ────────────── ┐\n"
            f"│  🪙  <b>{datos['monedas']:,}</b> monedas\n"
            f"│  ⭐  <b>{datos['fragmentos']}</b> fragmentos\n"
            f"│  🏛️  <b>{datos.get('banco', 0):,}</b> en banco\n"
            f"└ ────────────── ┘\n\n"
            f"  <i>Bienvenida de nuevo, alma viajera...</i> ✨"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("♐  Elegir mi Signo", callback_data="elegir_signo")],
            [InlineKeyboardButton("🎒  Mi Inventario", callback_data="mi_inventario"),
             InlineKeyboardButton("🗺️  Expediciones", callback_data="expediciones")],
            [InlineKeyboardButton("📋  Copiar mi ID", callback_data="copiar_id")],
            [InlineKeyboardButton("⬅️  VOLVER", callback_data="volver")],
        ])
        await editar_con_foto(query, "perfil", texto, teclado)
        return

    if query.data == "mi_inventario" or query.data == "mi_coleccion":
        datos = datos_usuario(user.id)
        try:
            from rpg_datos import datos_rpg
            datos = datos_rpg(user.id)
        except: pass
        mascota = datos.get('mascota', 'Sin mascota 🥺')
        eclipse_actual = datos.get('eclipse', 'Eclipse Rosa 🌸')
        coleccion = datos.get('coleccion', [])
        if coleccion:
            lista_coleccion = "\n".join([f"  ✦  {c}" for c in coleccion])
        else:
            lista_coleccion = "  Aún no tienes nada... ¡Ve al Changarro! 🛍️"
        texto = (
            f"✦ ─────────────── ✦\n"
            f"  🎒  𝐌𝐈  𝐈𝐍𝐕𝐄𝐍𝐓𝐀𝐑𝐈𝐎  🎒\n"
            f"✦ ─────────────── ✦\n\n"
            f"  🐾  <b>{mascota}</b>\n"
            f"  🌑  <b>{eclipse_actual}</b>\n"
            f"  👑  𝐍𝐯 {datos.get('nivel', 1)}  ·  ❤️  {datos.get('energia', 100)}/100\n\n"
            f"  ───  𝓣𝓾𝓼 𝓬𝓸𝓼𝓪𝓼 ({len(coleccion)})  ───\n"
            f"{lista_coleccion}\n\n"
            f"┌ ────────────── ┐\n"
            f"│  🪙  <b>{datos['monedas']:,}</b>\n"
            f"│  ⭐  <b>{datos['fragmentos']}</b>\n"
            f"│  🏛️  <b>{datos.get('banco', 0):,}</b>\n"
            f"└ ────────────── ┘\n\n"
            f"  <i>Pica un botón para usar tu comida / poción 👇</i>"
        )
        botones_usar = []
        for item in coleccion:
            if item in ["Café de Olla", "Tamal", "Poción de Luna", "Amuleto"]:
                emoji = {"Café de Olla": "☕", "Tamal": "🫔", "Poción de Luna": "🧪", "Amuleto": "🧿"}.get(item, "✨")
                botones_usar.append([InlineKeyboardButton(f"{emoji} Usar {item}", callback_data=f"usar_{item}")])
        teclado = InlineKeyboardMarkup(
            botones_usar + [
                [InlineKeyboardButton("🛍️  IR AL CHANGARRO", callback_data="tienda")],
                [InlineKeyboardButton("🌙  VER MI ECLIPSE", callback_data="mi_eclipse")],
                [InlineKeyboardButton("⬅️  VOLVER", callback_data="volver")],
            ]
        )
        await editar_con_foto(query, "perfil", texto, teclado)
        return

    if query.data == "copiar_id":
        texto = (
            f"📋  <b>𝐓𝐔 𝐈𝐃</b>  📋\n\n"
            f"<code>{user.id}</code>\n\n"
            f"¡Cópialo! Mantén presionado el número para copiarlo.\n"
            f"Pásaselo a quien te quiera mandar un regalo 🎁"
        )
        await editar(query, texto, InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ VOLVER A MI ECLIPSE", callback_data="mi_eclipse")]
        ]))
        return

    if query.data == "elegir_signo":
        texto = "♐  <b>𝐄𝐋𝐈𝐆𝐄 𝐓𝐔 𝐒𝐈𝐆𝐍𝐎</b>  ♐\n\n¿Cuál es tu signo, alma viajera? ✨\nTe va a salir en tu perfil como en tu foto."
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

    if query.data.startswith("signo_"):
        nuevo_signo = query.data.replace("signo_", "")
        datos = datos_usuario(user.id)
        datos['signo'] = nuevo_signo
        guardar()
        agregar_historial(user.id, f"♐ Elegiste tu signo: {nuevo_signo}")
        texto = f"✅  <b>¡LISTO!</b>  ✅\n\n♐ Tu signo ahora es: <b>{nuevo_signo}</b>\n\n¡Ya sale en tu perfil, como en tu foto! ✨"
        await editar(query, texto, InlineKeyboardMarkup([[InlineKeyboardButton("🌙 VER MI PERFIL", callback_data="mi_eclipse")]]))
        return

    if query.data == "mis_recibos":
        from recibo import mostrar_mis_recibos
        await mostrar_mis_recibos(query, user.id)
        return

    if query.data == "ver_ultimo_recibo":
        from recibo import mostrar_ultimo_recibo
        await mostrar_ultimo_recibo(query, user.id)
        return

    if query.data == "tienda" or query.data.startswith("tienda_") or query.data.startswith("comprar_"):
        from tienda import manejar_tienda
        if await manejar_tienda(query, datos, user):
            return
        return

    # ===== BANCO: GUARDAR =====
    if query.data == "banco_guardar":
        datos = datos_usuario(user.id)
        texto = (
            "💰  <b>𝐆𝐔𝐀𝐑𝐃𝐀𝐑 𝐌𝐎𝐍𝐄𝐃𝐀𝐒</b>  💰\n\n"
            f"┌ ────────────── ┐\n"
            f"│  🪙 En mano: <b>{datos['monedas']:,}</b>\n"
            f"│  🏛️ En banco: <b>{datos.get('banco', 0):,}</b>\n"
            f"└ ────────────── ┘\n\n"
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
        await editar_banco(query, "guardar", texto, teclado)
        return

    if query.data == "guardar_otra":
        datos = datos_usuario(user.id)
        context.user_data['esperando'] = 'guardar'
        texto = f"✏️  <b>OTRA CANTIDAD</b>  ✏️\n\n🪙 Tienes: <b>{datos['monedas']}</b> monedas\n\nEscríbeme solo el número que quieres guardar.\nEjemplo: <code>250</code>"
        await editar_banco(query, "guardar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco_guardar")]]))
        return

    if query.data.startswith("guardar_"):
        datos = datos_usuario(user.id)
        cantidad = datos['monedas'] if query.data == "guardar_todo" else int(query.data.replace("guardar_", ""))
        if cantidad <= 0:
            await editar_banco(query, "guardar", "😭 ¡No tienes nada que guardar!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_guardar")]]))
            return
        if datos['monedas'] >= cantidad:
            datos['monedas'] -= cantidad
            datos['banco'] = datos.get('banco', 0) + cantidad
            guardar()
            agregar_historial(user.id, f"💰 Guardaste {cantidad} monedas en el banco")
            datos = datos_usuario(user.id)
            texto = f"✅  <b>¡GUARDADO!</b>  ✅\n\n💰 Guardaste <b>{cantidad}</b> monedas\n🏛️ En banco: <b>{datos['banco']:,}</b>\n🪙 Te quedan: <b>{datos['monedas']:,}</b>"
            await editar_banco(query, "guardar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        else:
            await editar_banco(query, "guardar", f"😭 ¡No tienes {cantidad} monedas!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_guardar")]]))
        return

    # ===== BANCO: RETIRAR =====
    if query.data == "banco_retirar":
        datos = datos_usuario(user.id)
        texto = (
            "🏛️  <b>𝐌𝐈𝐒 𝐓𝐑𝐀𝐍𝐒𝐀𝐂𝐂𝐈𝐎𝐍𝐄𝐒 / 𝐑𝐄𝐓𝐈𝐑𝐀𝐑</b>  🏛️\n\n"
            f"┌ ────────────── ┐\n"
            f"│  🏛️ En banco: <b>{datos.get('banco', 0):,}</b>\n"
            f"│  🪙 En mano: <b>{datos['monedas']:,}</b>\n"
            f"└ ────────────── ┘\n\n"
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
        await editar_banco(query, "retirar", texto, teclado)
        return

    if query.data == "retirar_otra":
        datos = datos_usuario(user.id)
        context.user_data['esperando'] = 'retirar'
        texto = f"✏️  <b>OTRA CANTIDAD</b>  ✏️\n\n🏛️ En banco: <b>{datos.get('banco', 0)}</b>\n\nEscríbeme solo el número que quieres retirar.\nEjemplo: <code>250</code>"
        await editar_banco(query, "retirar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco_retirar")]]))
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
            texto = f"✅  <b>¡RETIRADO!</b>  ✅\n\n🏛️ Retiraste <b>{cantidad}</b>\n🪙 Ahora tienes: <b>{datos['monedas']:,}</b>"
            await editar_banco(query, "retirar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        else:
            await editar_banco(query, "retirar", "😭 ¡No tienes tanto en el banco!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_retirar")]]))
        return

    # ===== BANCO: CAMBIAR =====
    if query.data == "banco_cambiar":
        datos = datos_usuario(user.id)
        texto = (
            "🔄  <b>𝐈𝐍𝐓𝐄𝐑𝐂𝐀𝐌𝐁𝐈𝐀𝐑 𝐅𝐑𝐀𝐆𝐌𝐄𝐍𝐓𝐎𝐒</b>  🔄\n\n"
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
        await editar_banco(query, "cambiar", texto, teclado)
        return

    if query.data == "cambiar_otra":
        datos = datos_usuario(user.id)
        context.user_data['esperando'] = 'cambiar'
        texto = f"✏️  <b>OTRA CANTIDAD</b>  ✏️\n\n⭐ Tienes: <b>{datos['fragmentos']}</b> fragmentos\n\nEscríbeme cuántos fragmentos quieres cambiar.\nEjemplo: <code>3</code>"
        await editar_banco(query, "cambiar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancelar", callback_data="banco_cambiar")]]))
        return

    if query.data.startswith("cambiar_"):
        datos = datos_usuario(user.id)
        cant = datos['fragmentos'] if query.data == "cambiar_todo" else int(query.data.replace("cambiar_", ""))
        if cant > 0 and datos['fragmentos'] >= cant:
            datos['fragmentos'] -= cant
            datos['monedas'] += cant * 100
            guardar()
            agregar_historial(user.id, f"🔄 Cambiaste {cant} fragmentos por {cant*100} monedas")
            texto = f"✅  <b>¡CAMBIADO!</b>  ✅\n\n⭐ Cambiaste <b>{cant}</b> fragmentos\n🪙 Ganaste <b>{cant*100}</b> monedas\n🪙 Ahora tienes: <b>{datos['monedas']:,}</b> monedas"
            await editar_banco(query, "cambiar", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        else:
            await editar_banco(query, "cambiar", f"😭 ¡Te faltan fragmentos! Tienes {datos['fragmentos']}", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="banco_cambiar")]]))
        return

    # ===== BANCO: REGALO =====
    if query.data == "banco_regalo":
        context.user_data['esperando'] = 'regalo_tecla'
        context.user_data['regalo_tecla'] = ""
        context.user_data['regalo_para'] = None
        texto = (
            "🎁  <b>𝐄𝐍𝐕𝐈𝐀𝐑 𝐔𝐍 𝐑𝐄𝐆𝐀𝐋𝐎</b>  🎁\n\n"
            "¡Vas a regalarle a otra alma viajera!\n\n"
            "<b>PASO 1 de 2: ID</b>\n"
            "Pica los números con el tecladito de abajo 👇\n"
            "No tienes que escribir nada en el chat.\n\n"
            f"ID: <b>0</b>"
        )
        await editar_banco(query, "regalo", texto, teclado_numerico("regalo_id"))
        return

    if query.data.startswith("tecla_id_"):
        tecla = query.data.replace("tecla_id_", "")
        if tecla == "cancelar":
            context.user_data['esperando'] = None
            await editar_banco(query, "regalo", "❌ Regalo cancelado", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
            return
        if tecla == "borrar":
            context.user_data['regalo_tecla'] = context.user_data.get('regalo_tecla', "")[:-1]
        elif tecla == "ok":
            try:
                id_destino = int(context.user_data.get('regalo_tecla', "") or "0")
            except:
                id_destino = 0
            if id_destino <= 0:
                try: await query.answer("Pica un ID primero", show_alert=True)
                except: pass
                return
            if str(id_destino) == str(user.id):
                try: await query.answer("😪 ¡o te puedes regalar a ti mismo !", show_alert=True)
                except: pass
                return
            if str(id_destino) not in USUARIOS:
                try: await query.answer("₍⁽⁰⁻⁰⁾₎ Ese therian aún no ha usado el bot", show_alert=True)
                except: pass
                return
            context.user_data['regalo_para'] = id_destino
            context.user_data['regalo_tecla'] = ""
            context.user_data['esperando'] = 'regalo_tecla'
            datos2 = datos_usuario(user.id)
            texto2 = (
                f"🎁  <b>Regalar Mephos a</b> <code>{id_destino}</code>\n\n"
                f"Mephos en Mano | {datos2['monedas']:,}\n"
                f"Puedes enviar hasta | {datos2['monedas']:,}\n"
                f"Impuesto | 10% (lo pagas tú)\n\n"
                f"Monto: <b>0</b>\n"
                f"<i>Usa el teclado para ingresar el monto</i>"
            )
            await editar_banco(query, "regalo", texto2, teclado_numerico("regalo_monto"))
            return
        else:
            if len(context.user_data.get('regalo_tecla', "")) < 15:
                context.user_data['regalo_tecla'] = context.user_data.get('regalo_tecla', "") + tecla
        texto_id = (
            "🎁  <b>𝐄𝐍𝐕𝐈𝐀𝐑 𝐔𝐍 𝐑𝐄𝐆𝐀𝐋𝐎</b>  🎁\n\n"
            "<b>PASO 1 de 2: ID</b>\n"
            "Pica los números con el tecladito de abajo 👇\n\n"
            f"ID: <b>{context.user_data.get('regalo_tecla', '') or '0'}</b>"
        )
        await editar_banco(query, "regalo", texto_id, teclado_numerico("regalo_id"))
        return

    if query.data.startswith("tecla_monto_"):
        tecla = query.data.replace("tecla_monto_", "")
        datos2 = datos_usuario(user.id)
        id_destino = context.user_data.get('regalo_para')
        if tecla == "cancelar":
            context.user_data['esperando'] = None
            await editar_banco(query, "regalo", "❌ Regalo cancelado", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
            return
        if tecla == "borrar":
            context.user_data['regalo_tecla'] = context.user_data.get('regalo_tecla', "")[:-1]
        elif tecla == "ok":
            try:
                monto = int(context.user_data.get('regalo_tecla', "") or "0")
            except:
                monto = 0
            if monto <= 0:
                try: await query.answer("Pica un monto primero", show_alert=True)
                except: pass
                return
            impuesto = monto * 10 // 100
            total_a_pagar = monto + impuesto
            if datos2['monedas'] < total_a_pagar:
                try: await query.answer(f"😭 ¡No tienes {total_a_pagar}! Tienes {datos2['monedas']}", show_alert=True)
                except: pass
                return
            datos2['monedas'] -= total_a_pagar
            guardar()
            datos_dest = datos_usuario(id_destino)
            datos_dest['monedas'] += monto
            guardar()
            agregar_historial(user.id, f"🎁 Regalaste {monto} monedas a {id_destino} (+{impuesto} impuesto)")
            agregar_historial(id_destino, f"🎁 Recibiste {monto} monedas de {user.first_name} ({user.id})")
            context.user_data['esperando'] = None
            texto_ok = (
                f"🎁  <b>¡REGALO ENVIADO!</b>  🎁\n\n"
                f"💌 Le mandaste <b>{monto:,}</b> monedas a <code>{id_destino}</code>\n"
                f"Impuesto: <b>{impuesto:,}</b>\n"
                f"Te cobraron en total: <b>{total_a_pagar:,}</b>\n"
                f"🪙 Te quedan: <b>{datos2['monedas']:,}</b> monedas"
            )
            await editar_banco(query, "regalo", texto_ok, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
            try:
                await context.bot.send_message(chat_id=id_destino, text=f"🎁 ¡TE LLEGÓ UN REGALO! 🎁\n\n💌 {user.first_name} te regaló {monto:,} monedas en el Banco Celestial ✨\n\n🪙 Ahora tienes: {datos_usuario(id_destino)['monedas']:,} monedas")
            except:
                pass
            return
        else:
            if len(context.user_data.get('regalo_tecla', "")) < 10:
                context.user_data['regalo_tecla'] = context.user_data.get('regalo_tecla', "") + tecla
        monto_actual = int(context.user_data.get('regalo_tecla', "") or "0")
        impuesto_actual = monto_actual * 10 // 100
        texto_monto = (
            f"🎁  <b>Regalar Mephos a</b> <code>{id_destino}</code>\n\n"
            f"Mephos en Mano | {datos2['monedas']:,}\n"
            f"Puedes enviar hasta | {datos2['monedas']:,}\n"
            f"Impuesto | 10% (lo pagas tú) = {impuesto_actual:,}\n\n"
            f"Monto: <b>{monto_actual:,}</b>\n"
            f"<i>Usa el teclado para ingresar el monto</i>"
        )
        await editar_banco(query, "regalo", texto_monto, teclado_numerico("regalo_monto"))
        return

    # ===== BANCO: HISTORIAL =====
    if query.data == "banco_historial":
        datos = datos_usuario(user.id)
        hist = datos.get('historial', [])
        lista = "\n".join([f"✦ {h}" for h in hist]) if hist else "Aun no tienes movimientos... ve a guardar algo ✨"
        texto = f"📜  <b>𝐇𝐈𝐒𝐓𝐎𝐑𝐈𝐀𝐋</b>  📜\n\n{lista}"
        await editar_banco(query, "historial", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL BANCO", callback_data="banco")]]))
        return

    # ===== RECOMPENSA =====
    if query.data == "recompensa":
        datos = datos_usuario(user.id)
        ahora = int(time.time())
        ultima = int(datos.get('ultima_recompensa', 0))
        espera = 16 * 60 * 60
        if ahora - ultima < espera:
            falta = espera - (ahora - ultima)
            horas = falta // 3600
            minutos = (falta % 3600) // 60
            texto_falta = (
                f"😪  <b>Todavía no therian, ¿ya revisaste otra vez que la marrana no puso huevos? </b>  😪\n\n"
                f"La Luna ya te dio tu regalo hoy 🌙\n"
                f"Vuelve en <b>{horas}h {minutos}m</b> ✨\n\n"
                f"🪙 Tienes: <b>{datos['monedas']:,}</b> monedas"
            )
            await editar_banco(query, "recompensa", texto_falta, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")]]))
            return
        datos['monedas'] += 200
        datos['ultima_recompensa'] = ahora
        guardar()
        agregar_historial(user.id, "🎁 Recompensa +200 monedas")
        datos = datos_usuario(user.id)
        texto = (
            f"🎁  <b>𝐑𝐄𝐂𝐎𝐌𝐏𝐄𝐍𝐒𝐀</b>  🎁\n\n"
            f"La Luna te vio volver...\n"
            f"Y te regala ✨ 200 monedas ✨ por entrar hoy\n\n"
            f"🪙 Ahora tienes: <b>{datos['monedas']:,}</b> monedas\n\n"
            f"Vuelve en 16 horas por otro regalo 🌙"
        )
        await editar_banco(query, "recompensa", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")]]))
        return

    # ============================================================
    # ===== 🌌 MUSEO + ARCHIVO PERDIDO - TODO JUNTO AQUÍ =====
    # ============================================================
    if query.data == "museo" or query.data == "museo_menu":
        texto = (
            "✦ ─────────────── ✦\n"
            "   🌌  𝐌𝐔𝐒𝐄𝐎  𝐃𝐄𝐋  𝐔𝐍𝐈𝐕𝐄𝐑𝐒𝐎  🌌\n"
            "✦ ─────────────── ✦\n\n"
            "  ✧  𝓐𝓺𝓾í 𝓷𝓲𝓷𝓰𝓾𝓷𝓪 𝓱𝓲𝓼𝓽𝓸𝓻𝓲𝓪 𝓼𝓮 𝓹𝓲𝓮𝓻𝓭𝓮  ✧\n\n"
            "𝓑𝓲𝓮𝓷𝓿𝓮𝓷𝓲𝓭𝓸, 𝓿𝓲𝓪𝓳𝓮𝓻𝓸...\n"
            "𝓐𝓷𝓽𝓮𝓼 𝓭𝓮 𝓬𝓸𝓷𝓽𝓲𝓷𝓾𝓪𝓻, 𝓺𝓾𝓲𝓮𝓻𝓸 𝓬𝓸𝓷𝓽𝓪𝓻𝓽𝓮 𝓾𝓷𝓪 𝓱𝓲𝓼𝓽𝓸𝓻𝓲𝓪.\n\n"
            "  ───  ･  ｡  ✦  ｡  ･  ───\n"
            "  <i>Elige qué quieres descubrir...</i>  🌙"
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

    # ===== 🌑 MUSEO SALA - AQUÍ ESTÁ =====
    if query.data.startswith("museo_sala_"):
        sala = query.data.replace("museo_sala_", "")
        titulo, texto_sala = SALAS[sala]
        texto = (
            f"✦ ─────────────── ✦\n"
            f"  {titulo}\n"
            f"✦ ─────────────── ✦\n\n"
            f"  ✧  𝓤𝓷 𝓻𝓮𝓬𝓾𝓮𝓻𝓭𝓸 𝓺𝓾𝓮 𝓷𝓸 𝓭𝓮𝓫𝓮 𝓸𝓵𝓿𝓲𝓭𝓪𝓻𝓼𝓮  ✧\n\n"
            f"{texto_sala}\n\n"
            f"  ───  ･  ｡  ✦  ｡  ･  ───\n"
            f"  <i>...y hay más escondido en el Archivo Perdido. 🌙</i>"
        )
        await editar_con_foto(query, "museo", texto, teclado_sala())
        return

    # ===== 📂 ARCHIVO PERDIDO - NUEVO =====
    if query.data == "museo_archivo":
        from museo import menu_archivo
        texto = (
            "✦ ─────────────── ✦\n"
            "  📂  𝐀𝐑𝐂𝐇𝐈𝐕𝐎  𝐏𝐄𝐑𝐃𝐈𝐃𝐎  📂\n"
            "✦ ─────────────── ✦\n\n"
            "  ✧  𝓛𝓪𝓼 𝓔𝔁𝓹𝓮𝓭𝓲𝓬𝓲𝓸𝓷𝓮𝓼 𝓭𝓮𝓵 𝓐𝓻𝓬𝓱𝓲𝓿𝓸 𝓟𝓮𝓻𝓭𝓲𝓭𝓸  ✧\n\n"
            "𝓜𝓲𝓮𝓷𝓽𝓻𝓪𝓼 𝓸𝓻𝓰𝓪𝓷𝓲𝔃𝓪𝓫𝓪 𝓵𝓸𝓼 𝓻𝓮𝓰𝓲𝓼𝓽𝓻𝓸𝓼, 𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮 𝓮𝓷𝓬𝓸𝓷𝓽𝓻ó\n"
            "𝓻𝓮𝓯𝓮𝓻𝓮𝓷𝓬𝓲𝓪𝓼 𝓪 𝓵𝓾𝓰𝓪𝓻𝓮𝓼 𝓺𝓾𝓮 𝓭𝓮𝓼𝓪𝓹𝓪𝓻𝓮𝓬𝓲𝓮𝓻𝓸𝓷 𝓮𝓷 𝓵𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪.\n\n"
            "𝓝𝓸 𝓼𝓸𝓷 𝓻𝓾𝓲𝓷𝓪𝓼. 𝓢𝓸𝓷 <b>𝓭𝓲𝓶𝓮𝓷𝓼𝓲𝓸𝓷𝓮𝓼 𝓪𝓲𝓼𝓵𝓪𝓭𝓪𝓼</b> 𝓬𝓾𝓪𝓷𝓭𝓸\n"
            "𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓹𝓮𝓻𝓭𝓲ó 𝓼𝓾 𝓮𝓼𝓮𝓷𝓬𝓲𝓪.\n\n"
            "<i>𝓒𝓪𝓭𝓪 𝓵𝓾𝓰𝓪𝓻 𝓽𝓮 𝓭𝓪𝓻á 𝓾𝓷 𝓹𝓮𝓭𝓪𝓬𝓲𝓽𝓸 𝓭𝓮 𝓵𝓪 𝓿𝓮𝓻𝓭𝓪𝓭.\n"
            "𝓝𝓸 𝓽𝓸𝓭𝓪. 𝓢𝓸𝓵𝓸 𝓾𝓷 𝓹𝓮𝓭𝓪𝓬𝓲𝓽𝓸. 𝓛𝓸 𝓭𝓮𝓶á𝓼... 𝓽𝓸𝓭𝓪𝓿í𝓪 𝓷𝓸. 🌙</i>"
        )
        await editar_con_foto(query, "museo", texto, menu_archivo())
        return

    if query.data.startswith("archivo_") and query.data != "archivo_objetos":
        clave = query.data.replace("archivo_", "")
        from museo import ARCHIVO_PERDIDO, teclado_archivo_lugar
        titulo, historia, info = ARCHIVO_PERDIDO[clave]
        texto = (
            f"✦ ─────────────── ✦\n"
            f"  {titulo}\n"
            f"✦ ─────────────── ✦\n\n"
            f"  ✧  𝓤𝓷 𝓼𝓮𝓬𝓻𝓮𝓽𝓸 𝓭𝓮𝓵 𝓐𝓻𝓬𝓱𝓲𝓿𝓸 𝓟𝓮𝓻𝓭𝓲𝓭𝓸  ✧\n\n"
            f"{historia}\n\n"
            f"┌ ────────────── ┐\n"
            f"│  {info}\n"
            f"└ ────────────── ┘\n\n"
            f"<i>𝓗𝓪𝓼 𝓭𝓮𝓼𝓬𝓾𝓫𝓲𝓮𝓻𝓽𝓸 𝓾𝓷 𝓯𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸 𝓭𝓮 𝓵𝓪 𝓿𝓮𝓻𝓭𝓪𝓭... 🌙</i>"
        )
        await editar_con_foto(query, "museo", texto, teclado_archivo_lugar(clave))
        return

    if query.data == "archivo_objetos":
        from museo import OBJETOS_ARCHIVO, menu_archivo
        lista = "\n".join([f"{k} — {v}" for k, v in OBJETOS_ARCHIVO.items()])
        texto = (
            f"✦ ─────────────── ✦\n"
            f"  🔮  𝐎𝐁𝐉𝐄𝐓𝐎𝐒  𝐃𝐄𝐋  𝐀𝐑𝐂𝐇𝐈𝐕𝐎  🔮\n"
            f"✦ ─────────────── ✦\n\n"
            f"{lista}\n\n"
            f"<i>𝓒𝓪𝓭𝓪 𝓸𝓫𝓳𝓮𝓽𝓸 𝓽𝓮 𝓪𝓬𝓮𝓻𝓬𝓪 𝓾𝓷 𝓹𝓸𝓺𝓾𝓲𝓽𝓸 𝓶á𝓼 𝓪 𝓵𝓪 𝓿𝓮𝓻𝓭𝓪𝓭 𝓭𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮...</i>"
        )
        await editar_con_foto(query, "museo", texto, menu_archivo())
        return

    try:
        await mostrar_fragmentos(query, datos)
    except:
        pass

async def recibir_cantidad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    esperando = context.user_data.get('esperando')
    if not esperando or esperando == 'regalo_tecla':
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
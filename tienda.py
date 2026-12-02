# ===== tienda.py - CHANGARRO DE DOÑA LUPE =====
# Este archivo SOLO vende, ya no hace el ticket
# El ticket lo hace recibo.py para no hacer bola

import os  # Para revisar si existe la foto de la tienda
import random  # Para que el huevito te de un premio al azar
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto  # Botones y fotos de Telegram
from usuarios import datos_usuario, guardar, agregar_historial  # Para leer tus monedas, guardar y anotar en tu historial
from recibo import mostrar_recibo  # ¡AQUÍ CONECTAMOS EL RECIBO! El ticket ya no se hace aquí, lo hace recibo.py

# ===== FOTOS =====
# Aquí guardamos la ruta de la foto que sale en la tienda
IMAGENES = {
    "tienda": "imagenes/tienda.jpg",
}

# ===== FUNCIÓN PARA EDITAR TEXTO =====
# Esta edita un mensaje que ya existe, sin borrarlo
async def editar(query, texto, teclado):
    try:
        await query.edit_message_text(texto, reply_markup=teclado, parse_mode="HTML")  # Intenta editar texto
    except:
        try:
            await query.edit_message_caption(caption=texto, reply_markup=teclado, parse_mode="HTML")  # Si era foto, edita el pie
        except:
            pass  # Si no se puede, no hace nada

# ===== FUNCIÓN PARA EDITAR CON FOTO =====
# Esta edita la tienda y le pone la foto de los gatitos
async def editar_con_foto(query, nombre_foto, texto, teclado):
    ruta = IMAGENES.get(nombre_foto)  # Busca la ruta de la foto
    if not ruta or not os.path.exists(ruta):  # Si no existe la foto...
        await editar(query, texto, teclado)  # ...solo edita el texto
        return
    try:
        with open(ruta, "rb") as foto:  # Intenta cambiar la foto y el texto
            await query.edit_message_media(
                media=InputMediaPhoto(media=foto, caption=texto, parse_mode="HTML"),
                reply_markup=teclado
            )
    except:
        try:
            await query.message.delete()  # Si no se puede, borra el mensaje viejo
        except:
            pass
        with open(ruta, "rb") as foto:  # Y manda uno nuevo con foto
            await query.message.reply_photo(photo=foto, caption=texto, reply_markup=teclado, parse_mode="HTML")

# ===== FUNCIÓN PRINCIPAL DE LA TIENDA =====
# Aquí llega cada que picas un botón de la tienda
async def manejar_tienda(query, datos, user):
    datos = datos_usuario(user.id)  # ¡Vuelve a leer tus monedas FRESCAS! No las viejitas

    # ===== 1. MENÚ PRINCIPAL DEL CHANGARRO =====
    if query.data == "tienda":
        texto = (
            "🛍️ <b>CHANGARRO DE DOÑA LUPE</b> 🛍️\n\n"
            f"🪙 Tienes: <b>{datos['monedas']:,}</b> monedas\n"  # Tus monedas actuales
            f"⭐ Fragmentos: <b>{datos['fragmentos']}</b>\n\n"  # Tus fragmentos actuales
            "<i>¿Qué se te antoja hoy, mija? 🩸</i>\n"
            "<i>Elige una cajita para ver qué hay...</i>"
        )
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🐉 BESTIARIO", callback_data="tienda_bestiario"), InlineKeyboardButton("🧪 RELIQUIAS", callback_data="tienda_reliquias")],
            [InlineKeyboardButton("🪞 ALTER EGOS", callback_data="tienda_alter"), InlineKeyboardButton("🏰 DIMENSIONES", callback_data="tienda_dimensiones")],
            [InlineKeyboardButton("🧬 MUTACIONES", callback_data="tienda_mutaciones"), InlineKeyboardButton("📜 ARCHIVOS", callback_data="tienda_archivos")],
            [InlineKeyboardButton("💎 TESOROS", callback_data="tienda_tesoros"), InlineKeyboardButton("🥚 HUEVITOS", callback_data="tienda_huevitos")],
            [InlineKeyboardButton("🧾 MIS RECIBOS", callback_data="mis_recibos")],  # Botón nuevo para ver tus recibos
            [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)  # Muestra el menú con foto
        return True

    # ===== 2. SECCIÓN BESTIARIO =====
    if query.data == "tienda_bestiario":
        texto = f"🐉 <b>BESTIARIO</b> 🐉\n<i>Criaturas y seres fantásticos</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🐱 Gatito Negro - 3,000 🪙", callback_data="comprar_gatito")],
            [InlineKeyboardButton("🦉 Búho Lunar - 4,000 🪙", callback_data="comprar_buho")],
            [InlineKeyboardButton("🐉 Dragoncito - 5,000 🪙", callback_data="comprar_dragon")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 3. SECCIÓN RELIQUIAS =====
    if query.data == "tienda_reliquias":
        texto = f"🧪 <b>RELIQUIAS</b> 🧪\n<i>Objetos y artefactos antiguos</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🧪 Poción de Luna - 800 🪙", callback_data="comprar_pocion")],
            [InlineKeyboardButton("🔮 Amuleto - 1,500 🪙", callback_data="comprar_amuleto")],
            [InlineKeyboardButton("🪞 Espejo Mágico - 2,000 🪙", callback_data="comprar_espejo")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 4. SECCIÓN ALTER EGOS =====
    if query.data == "tienda_alter":
        texto = f"🪞 <b>ALTER EGOS</b> 🪞\n<i>Identidades y personalidades</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🌸 Eclipse Rosa - 500 🪙", callback_data="comprar_eclipse")],
            [InlineKeyboardButton("🌑 Eclipse Negro - 2,000 🪙", callback_data="comprar_eclipse_negro")],
            [InlineKeyboardButton("💎 Eclipse Diamante - 5,000 🪙", callback_data="comprar_eclipse_diamante")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 5. SECCIÓN DIMENSIONES =====
    if query.data == "tienda_dimensiones":
        texto = f"🏰 <b>DIMENSIONES</b> 🏰\n<i>Mundos y lugares secretos</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🌌 Fondo Galaxia - 1,200 🪙", callback_data="comprar_galaxia")],
            [InlineKeyboardButton("🏰 Castillo - 2,500 🪙", callback_data="comprar_castillo")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 6. SECCIÓN MUTACIONES =====
    if query.data == "tienda_mutaciones":
        texto = f"🧬 <b>MUTACIONES</b> 🧬\n<i>Comidita de Doña Lupe que te da poderes</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("☕ Café de Olla - 150 🪙", callback_data="comprar_cafe")],
            [InlineKeyboardButton("🫔 Tamal - 200 🪙", callback_data="comprar_tamal")],
            [InlineKeyboardButton("⭐ Fragmento - 100 🪙", callback_data="comprar_fragmento")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 7. SECCIÓN ARCHIVOS =====
    if query.data == "tienda_archivos":
        texto = f"📜 <b>ARCHIVOS</b> 📜\n<i>Historias, leyendas y misterios</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("📜 Historia Secreta - 300 🪙", callback_data="comprar_historia")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 8. SECCIÓN TESOROS =====
    if query.data == "tienda_tesoros":
        texto = f"💎 <b>TESOROS</b> 💎\n<i>Colecciones especiales</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("💎 Cofre Chiquito - 1,000 🪙", callback_data="comprar_cofre_chico")],
            [InlineKeyboardButton("👑 Cofre Grande - 3,000 🪙", callback_data="comprar_cofre_grande")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 9. SECCIÓN HUEVITOS =====
    if query.data == "tienda_huevitos":
        texto = f"🥚 <b>HUEVITOS ASTRALES</b> 🥚\n<i>Criaturas misteriosas por descubrir</i>\n\n🪙 Tienes: <b>{datos['monedas']:,}</b>"
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🥚 Huevito Astral - 1,500 🪙", callback_data="comprar_huevito")],
            [InlineKeyboardButton("⬅️ VOLVER AL CHANGARRO", callback_data="tienda")],
        ])
        await editar_con_foto(query, "tienda", texto, teclado)
        return True

    # ===== 10. AQUÍ ES DONDE SE COMPRA =====
    # Si el botón empieza con "comprar_", entra aquí
    if query.data.startswith("comprar_"):
        # Lista de todos los productos: (nombre que se ve, precio, tipo de premio, premio que te da)
        productos = {
            "comprar_fragmento": ("⭐ Fragmento", 100, "fragmento", 1),
            "comprar_cafe": ("☕ Café de Olla", 150, "fragmento", 2),
            "comprar_tamal": ("🫔 Tamal", 200, "monedas", 300),
            "comprar_historia": ("📜 Historia Secreta", 300, "fragmento", 1),
            "comprar_eclipse": ("🌸 Eclipse Rosa", 500, "eclipse", "Eclipse Rosa 🌸"),
            "comprar_pocion": ("🧪 Poción de Luna", 800, "fragmento", 5),
            "comprar_cofre_chico": ("💎 Cofre Chiquito", 1000, "monedas", 1500),
            "comprar_galaxia": ("🌌 Fondo Galaxia", 1200, "coleccion", "Fondo Galaxia 🌌"),
            "comprar_amuleto": ("🔮 Amuleto", 1500, "nivel", 1),
            "comprar_huevito": ("🥚 Huevito Astral", 1500, "huevito", 1),
            "comprar_eclipse_negro": ("🌑 Eclipse Negro", 2000, "eclipse", "Eclipse Negro 🌑"),
            "comprar_espejo": ("🪞 Espejo Mágico", 2000, "coleccion", "Espejo Mágico 🪞"),
            "comprar_castillo": ("🏰 Castillo", 2500, "coleccion", "Castillo 🏰"),
            "comprar_gatito": ("🐱 Gatito Negro", 3000, "mascota", "Gatito Negro 🐱"),
            "comprar_cofre_grande": ("👑 Cofre Grande", 3000, "monedas", 5000),
            "comprar_buho": ("🦉 Búho Lunar", 4000, "mascota", "Búho Lunar 🦉"),
            "comprar_dragon": ("🐉 Dragoncito", 5000, "mascota", "Dragoncito 🐉"),
            "comprar_eclipse_diamante": ("💎 Eclipse Diamante", 5000, "eclipse", "Eclipse Diamante 💎"),
        }
        # Si el producto que picaste sí existe en la lista...
        if query.data in productos:
            nombre, precio, tipo, premio = productos[query.data]  # Saca los datos de ese producto
            datos = datos_usuario(user.id)  # Vuelve a leer tus datos frescos
            monedas_antes = datos['monedas']  # Guarda cuántas tenías ANTES de comprar

            # ¿Tienes suficientes monedas para comprar?
            if datos['monedas'] >= precio:
                datos['monedas'] -= precio  # ¡AQUÍ ES DONDE SÍ TE RESTA! Le quita el precio a tus monedas
                if 'coleccion' not in datos:  # Si no tienes inventario...
                    datos['coleccion'] = []  # ...te crea uno vacío
                datos['coleccion'].append(nombre)  # Mete lo que compraste a tu inventario

                # ===== AQUÍ TE DA TU PREMIO SEGÚN EL TIPO =====
                if tipo == "fragmento":  # Si el premio son fragmentos...
                    datos['fragmentos'] += premio  # ...te suma los fragmentos
                    msg_extra = f"⭐ Ganaste {premio} fragmentos"
                elif tipo == "monedas":  # Si el premio son monedas (ej. Cofres, Tamal)...
                    datos['monedas'] += premio  # ...te suma esas monedas
                    msg_extra = f"🪙 Ganaste {premio} monedas"
                elif tipo == "nivel":  # Si el premio es subir de nivel...
                    datos['nivel'] = datos.get('nivel', 1) + premio  # ...te sube de nivel
                    msg_extra = f"👑 Subiste a Nivel {datos['nivel']}"
                elif tipo == "eclipse":  # Si el premio es un Eclipse...
                    datos['eclipse'] = premio  # ...te cambia tu Eclipse
                    msg_extra = f"Tu nuevo Eclipse: {premio}"
                elif tipo == "mascota":  # Si el premio es una mascota...
                    datos['mascota'] = premio  # ...te cambia tu mascota
                    msg_extra = f"Tu nueva mascota: {premio} ¡Te va a acompañar! 🐾"
                elif tipo == "coleccion":  # Si el premio es solo de colección...
                    msg_extra = f"¡Lo agregaste a tu inventario! {premio}"
                elif tipo == "huevito":  # Si compraste un huevito...
                    premio_aleatorio = random.choice(["🐱 Gatito", "🦉 Búho", "⭐ 10 fragmentos", "🪙 2000 monedas"])  # ...te toca un premio al azar
                    if "fragmentos" in premio_aleatorio:
                        datos['fragmentos'] += 10  # Si te tocó fragmentos, te los suma
                    elif "monedas" in premio_aleatorio:
                        datos['monedas'] += 2000  # Si te tocó monedas, te las suma
                    else:
                        datos['mascota'] = premio_aleatorio  # Si te tocó mascota, te la pone
                    msg_extra = f"¡Tu huevito eclosionó! Te salió: {premio_aleatorio} ✨"
                else:
                    msg_extra = ""  # Si no es ninguno, no te da mensaje extra

                guardar()  # ¡IMPORTANTE! Guarda todo en tu archivo para que no se pierda
                agregar_historial(user.id, f"🛍️ Compraste {nombre} en el Changarro")  # Anota la compra en tu historial

                # ===== ¡AQUÍ YA NO MOSTRAMOS EL RECIBO LUEGO LUEGO! =====
                # Solo guardamos el recibo para que lo veas cuando quieras
                datos['ultimo_recibo'] = {  # Guardamos tu última compra
                    "nombre": nombre,  # Lo que compraste
                    "msg_extra": msg_extra,  # Lo que ganaste
                    "antes": monedas_antes,  # Cuánto tenías antes
                    "precio": precio,  # Cuánto pagaste
                }
                guardar()  # Guardamos tu último recibo

                # Solo te mostramos un mensajito chiquito, sin sacarte de la tienda
                try:
                    await query.message.delete()  # Borra la foto de la tienda
                except:
                    pass
                await query.message.reply_text(
                    f"✅ <b>¡COMPRADO!</b> ✅\n\n"
                    f"{nombre}\n"
                    f"{msg_extra}\n\n"
                    f"🪙 Antes: <b>{monedas_antes:,}</b> → Ahora: <b>{datos['monedas']:,}</b>\n"
                    f"<i>Ya está en tu inventario 🎒</i>",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🧾 VER RECIBO", callback_data="ver_ultimo_recibo")],  # Si lo quieres ver, lo picas
                        [InlineKeyboardButton("🛍️ SEGUIR COMPRANDO", callback_data="tienda")],
                        [InlineKeyboardButton("⬅️ VOLVER AL INICIO", callback_data="volver")],
                    ]),
                    parse_mode="HTML"
                )
            else:
                # ===== SI NO TE ALCANZA =====
                try:
                    await query.message.delete()
                except:
                    pass
                await query.message.reply_text(f"😭 ¡Te faltan monedas! Necesitas {precio} 🪙", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="tienda")]]))
            return True  # Le dice al bot que ya terminó la compra
    return False  # Si no era ningún botón de la tienda, le dice que no hizo nada
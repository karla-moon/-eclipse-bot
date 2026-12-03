# ===== rpg_objetos.py =====
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from usuarios import datos_usuario, guardar, agregar_historial
from rpg_datos import recuperar_energia

OBJETOS_USABLES = {
    "Café de Olla": {"energia": 10, "texto": "☕ Te tomaste un Café de Olla... ¡Doña Lupe le echó pilón! +10 ❤️"},
    "Tamal": {"energia": 20, "texto": "🫔 Te comiste un Tamal... ¡con todo y salsa! +20 ❤️"},
    "Poción de Luna": {"energia": 30, "texto": "🧪 Te tomaste la Poción de Luna... brillaste 3 segundos. +30 ❤️"},
    "Amuleto": {"proteccion": True, "texto": "🧿 Te pusiste el Amuleto, te protege de 1 evento malo."},
}

async def usar_objeto(query, user_id):
    from inicio import editar_con_foto
    nombre = query.data.replace("usar_", "")
    datos = datos_usuario(user_id)
    coleccion = datos.get('coleccion', [])

    if nombre not in coleccion:
        await query.answer("No tienes eso, therian 😪", show_alert=True)
        return

    info = OBJETOS_USABLES.get(nombre)
    if not info:
        await query.answer("Eso no se usa, solo se colecciona ✨", show_alert=True)
        return

    coleccion.remove(nombre)
    datos['coleccion'] = coleccion

    if "energia" in info:
        nueva = recuperar_energia(user_id, info["energia"])
        texto = f"{info['texto']}\n\n❤️ Energía ahora: <b>{nueva}/100</b>"
    else:
        datos['protegido'] = True
        texto = info["texto"]

    guardar()
    agregar_historial(user_id, f"Usó {nombre}")
    await editar_con_foto(query, "perfil", texto, InlineKeyboardMarkup([
        [InlineKeyboardButton("🎒 Inventario", callback_data="mi_inventario")],
        [InlineKeyboardButton("🗺️ Expediciones", callback_data="expediciones")],
        [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")]
    ]))
# ===== excavaciones.py - V3 CON IMÁGENES POR CADA OPCIÓN =====
import os
import random
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto
from usuarios import guardar, agregar_historial
from rpg_datos import datos_rpg, dar_xp

# ===== FOTOS POR OPCIÓN =====
FOTOS = {
    "menu": "imagenes/excavacion_menu.jpg",
    "verdalia": "imagenes/excavacion_verdalia.jpg",
    "sumergida": "imagenes/excavacion_sumergida.jpg",
    "biblioteca": "imagenes/excavacion_biblioteca.jpg",
    "sombras": "imagenes/excavacion_sombras.jpg",
    "palacio": "imagenes/excavacion_palacio.jpg",
    "conocimiento": "imagenes/excavacion_sello_conocimiento.jpg",
    "memoria": "imagenes/excavacion_sello_memoria.jpg",
    "paciencia": "imagenes/excavacion_sello_paciencia.jpg",
    "camara": "imagenes/excavacion_camara.jpg",
    "gato": "imagenes/excavacion_gato.jpg",
    "guardian": "imagenes/excavacion_guardian.jpg",
    "niebla": "imagenes/excavacion_sombras.jpg",
    "cuidadoso": "imagenes/excavacion_camara.jpg",
    "rapido": "imagenes/excavacion_palacio.jpg",
    "final": "imagenes/excavacion_final.jpg",
    "taller": "imagenes/tienda.jpg",
    "diario": "imagenes/museo.jpg",
    "herramientas": "imagenes/tienda.jpg",
}

def foto_existe(ruta):
    return ruta and os.path.exists(ruta)

async def editar_con_foto_excavacion(query, clave_foto, texto, teclado):
    ruta = FOTOS.get(clave_foto, "imagenes/museo.jpg")
    if not foto_existe(ruta):
        ruta = "imagenes/museo.jpg"
    if not foto_existe(ruta):
        from inicio import editar
        await editar(query, texto, teclado)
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

ZONAS = {
    "verdalia": {"nombre": "🌿 Ruinas de Verdalia", "dificultad": "Fácil", "nivel_min": 1, "nivel_arq_min": 1, "energia": 20, "xp": 60, "desc": "Templos cubiertos de vegetación. Ideal para empezar.", "hallazgos": ["🪙 Moneda Antigua", "🏺 Pieza de Cerámica", "🗺️ Mapa Incompleto", "💎 Mineral Verde", "📜 Tablilla de Inscripciones"]},
    "sumergida": {"nombre": "🌊 Ciudad Sumergida", "dificultad": "Media", "nivel_min": 5, "nivel_arq_min": 2, "energia": 30, "xp": 90, "desc": "Una ciudad bajo el agua. Necesitas ser Arqueóloga Nv 2.", "hallazgos": ["🦪 Perla Astral", "📦 Cofre Sellado", "💍 Joyería Antigua", "📜 Tablilla de Inscripciones", "⭐ Fragmento Astral"]},
    "biblioteca": {"nombre": "📚 Biblioteca Sepultada", "dificultad": "Media", "nivel_min": 5, "nivel_arq_min": 3, "energia": 30, "xp": 90, "desc": "Conocimiento antiguo. Necesitas ser Arqueóloga Nv 3.", "hallazgos": ["📖 Libro Antiguo", "🗺️ Mapa Incompleto", "📜 Receta Olvidada", "📓 Diario Perdido", "📐 Plano Antiguo"]},
    "sombras": {"nombre": "🌑 Santuario de las Sombras", "dificultad": "Difícil", "nivel_min": 10, "nivel_arq_min": 5, "energia": 40, "xp": 130, "desc": "Civilización olvidada. Necesitas ser Arqueóloga Nv 5.", "hallazgos": ["🎭 Máscara Ceremonial", "📦 Caja Sin Nombre", "⌚ Reloj Detenido", "⭐ Fragmento Astral", "💜 Cristal Resonante"]},
    "palacio": {"nombre": "💎 Palacio Primordial", "dificultad": "Legendaria", "nivel_min": 20, "nivel_arq_min": 8, "energia": 50, "xp": 180, "desc": "Primeros habitantes del firmamento. Necesitas ser Arqueóloga Nv 8.", "hallazgos": ["🐈 Estatuilla Felina", "🥚 Huevo Petrificado", "🌙 Lágrima Lunar", "🔥 Núcleo Ígneo", "🌌 Polvo de Constelación"]},
}

HERRAMIENTAS = {
    "Paleta de Explorador": {"precio": 200, "emoji": "⛏️", "tipo": "principal"},
    "Pico de Cristal": {"precio": 500, "emoji": "🔨", "tipo": "principal"},
    "Linterna Astral": {"precio": 400, "emoji": "🏮", "tipo": "secundaria"},
    "Lupa de Investigador": {"precio": 300, "emoji": "🔍", "tipo": "secundaria"},
    "Detector de Resonancia": {"precio": 800, "emoji": "📡", "tipo": "principal"},
    "Escáner de Reliquias": {"precio": 900, "emoji": "🔮", "tipo": "secundaria"},
    "Guantes de Conservación": {"precio": 350, "emoji": "🧤", "tipo": "accesorio"},
    "Brújula de Profundidad": {"precio": 600, "emoji": "🧭", "tipo": "accesorio"},
}

def datos_arq(user_id):
    datos = datos_rpg(user_id)
    if 'arqueologia' not in datos:
        datos['arqueologia'] = {"nivel_arq": 1, "exp_arq": 0, "herramientas": [], "equipo": {"principal": None, "secundaria": None, "accesorio": None}, "excavaciones_hechas": 0, "zonas_descubiertas": [], "hallazgos": [], "diario": [], "reliquias_restauradas": []}
    guardar()
    return datos

def barra(progreso, total):
    llenos = int((progreso/total)*5)
    return "🟩"*llenos + "⬜"*(5-llenos) + f" {progreso}/{total}"

def elegir_rareza():
    r = random.randint(1,100)
    if r <= 40: return "⚪ Común"
    if r <= 65: return "🟢 Poco común"
    if r <= 83: return "🔵 Rara"
    if r <= 93: return "🟣 Épica"
    if r <= 98: return "🟠 Legendaria"
    return "🌟 Única"

def elegir_conservacion(tiene_guantes=False):
    r = random.randint(1,100)
    if tiene_guantes: r = max(1, r-20)
    if r <= 20: return "✨ Impecable"
    if r <= 60: return "🟢 Conservado"
    if r <= 85: return "🟡 Deteriorado"
    return "🔴 Fragmentado"

def subir_nivel_arq(arq):
    subio = False
    while arq['exp_arq'] >= 100:
        arq['exp_arq'] -= 100
        arq['nivel_arq'] += 1
        subio = True
    return subio

# ===== MENÚ =====
async def mostrar_excavaciones(query, user_id):
    datos = datos_arq(user_id)
    arq = datos['arqueologia']
    equipo = arq['equipo']
    siguiente = None
    for key, z in ZONAS.items():
        if arq['nivel_arq'] < z['nivel_arq_min']:
            siguiente = z
            break
    sig_txt = f"\n🎯 <b>Siguiente:</b> {siguiente['nombre']} - Necesitas Arqueóloga Nv {siguiente['nivel_arq_min']} (vas Nv {arq['nivel_arq']})" if siguiente else "\n👑 <b>¡Ya desbloqueaste TODAS!</b>"
    texto = (
        f"🏛️ <b>DEPARTAMENTO DE EXCAVACIONES</b>\n"
        f"<i>Doña Lupe: \"¿A dónde hoy, mija?\"</i>\n\n"
        f"❤️ Energía: <b>{datos['energia']}/100</b>\n"
        f"👑 Nivel: {datos['nivel']} - {datos['rango']} | ✨ XP: {datos['experiencia']}/100 {barra(datos['experiencia'],100)}\n"
        f"🏛️ <b>Arqueóloga: {arq['nivel_arq']}</b> | XP Arq: {arq['exp_arq']}/100 {barra(arq['exp_arq'],100)}\n"
        f"⛏️ Excavaciones: <b>{arq['excavaciones_hechas']}</b> | Zonas: {len(arq['zonas_descubiertas'])}/5\n"
        f"{sig_txt}\n\n"
        f"🧰 Equipo: {equipo['principal'] or '—'} | {equipo['secundaria'] or '—'} | {equipo['accesorio'] or '—'}"
    )
    botones = []
    for key, z in ZONAS.items():
        bloqueada = arq['nivel_arq'] < z['nivel_arq_min'] or datos['nivel'] < z['nivel_min']
        if bloqueada:
            botones.append([InlineKeyboardButton(f"🔒 {z['nombre']} - Arq Nv {z['nivel_arq_min']}", callback_data=f"excv_bloqueada_{key}")])
        else:
            botones.append([InlineKeyboardButton(f"{z['nombre']} - {z['dificultad']} - {z['energia']}❤️", callback_data=f"excv_zona_{key}")])
    botones += [
        [InlineKeyboardButton("🧰 Herramientas / Equipar", callback_data="excv_herramientas")],
        [InlineKeyboardButton("🛠️ Taller", callback_data="excv_taller")],
        [InlineKeyboardButton("📓 Mi Diario", callback_data="excv_diario")],
        [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
    ]
    await editar_con_foto_excavacion(query, "menu", texto, InlineKeyboardMarkup(botones))

# ===== HERRAMIENTAS - YA ARREGLADO, SIN DUPLICADO =====
async def mostrar_herramientas(query, user_id):
    datos = datos_arq(user_id)
    arq = datos['arqueologia']
    texto = f"🧰 <b>HERRAMIENTAS</b>\n\n🪙 {datos['monedas']:,}\nTienes: {', '.join(arq['herramientas']) or 'Ninguna'}\n\nPica para comprar o equipar."
    botones = []
    for nombre, info in HERRAMIENTAS.items():
        tiene = nombre in arq['herramientas']
        equipada = nombre in arq['equipo'].values()
        if equipada:
            etiqueta = f"{info['emoji']} {nombre} ✅ Equipada"
        elif tiene:
            etiqueta = f"{info['emoji']} {nombre} 🎒 Tienes"
        else:
            etiqueta = f"{info['emoji']} {nombre} - {info['precio']}🪙"
        botones.append([InlineKeyboardButton(etiqueta, callback_data=f"excv_tool_{nombre}")])
    botones.append([InlineKeyboardButton("⬅️ VOLVER", callback_data="excv_menu")])
    await editar_con_foto_excavacion(query, "herramientas", texto, InlineKeyboardMarkup(botones))

async def manejar_herramienta(query, user_id, nombre):
    datos = datos_arq(user_id)
    arq = datos['arqueologia']
    info = HERRAMIENTAS[nombre]
    if nombre not in arq['herramientas']:
        if datos['monedas'] < info['precio']:
            await query.answer(f"😭 Cuesta {info['precio']}🪙", show_alert=True); return
        datos['monedas'] -= info['precio']
        arq['herramientas'].append(nombre)
        guardar()
        await query.answer(f"✅ Compraste {nombre}!", show_alert=True)
    else:
        tipo = info['tipo']
        arq['equipo'][tipo] = None if arq['equipo'][tipo] == nombre else nombre
        guardar()
        await query.answer(f"✅ Equipaste {nombre}!", show_alert=True)
    await mostrar_herramientas(query, user_id)

# ===== ETAPA 1 =====
async def mostrar_zona(query, user_id, zona_key):
    from inicio import editar
    datos = datos_arq(user_id)
    zona = ZONAS[zona_key]
    arq = datos['arqueologia']
    if arq['nivel_arq'] < zona['nivel_arq_min'] or datos['nivel'] < zona['nivel_min']:
        await query.answer(f"🔒 Necesitas Arqueóloga Nv {zona['nivel_arq_min']} y Nivel {zona['nivel_min']}", show_alert=True); return
    if datos['energia'] < zona['energia']:
        await editar(query, f"😪 Sin energía\n❤️ Tienes {datos['energia']}/100, necesitas {zona['energia']}", InlineKeyboardMarkup([[InlineKeyboardButton("🎒 Inventario", callback_data="mi_inventario")],[InlineKeyboardButton("⬅️ VOLVER", callback_data="excv_menu")]]))
        return
    datos['mision_actual'] = {"zona": zona_key, "etapa": 1, "hallazgos": [], "evento": None}
    guardar()
    texto = (
        f"{zona['nombre']}\n<b>Expediente N.º {arq['excavaciones_hechas']+1}</b>\n\n"
        f"📊 <b>ETAPA 1/5</b> {barra(1,5)}\n"
        f"❤️ Costo: {zona['energia']} | 🎯 {zona['xp']} XP Arq\n\n"
        f"{zona['desc']}\n\n<b>ETAPA 1 - LLEGADA</b>\nEncuentras entrada cubierta de símbolos.\n\n¿Qué haces?"
    )
    await editar_con_foto_excavacion(query, zona_key, texto, InlineKeyboardMarkup([
        [InlineKeyboardButton("🔍 Investigar inscripciones", callback_data=f"excv_etapa2_{zona_key}_inscripciones")],
        [InlineKeyboardButton("⛏️ Excavar directo", callback_data=f"excv_etapa2_{zona_key}_excavar")],
        [InlineKeyboardButton("❌ Salir", callback_data="excv_menu")],
    ]))

# ===== ETAPA 2 =====
async def manejar_etapa2(query, user_id, zona_key, accion):
    datos = datos_arq(user_id)
    zona = ZONAS[zona_key]
    equipo = datos['arqueologia']['equipo']
    eventos = ["normal", "normal", "camara", "guardian", "gato", "niebla"]
    if equipo['secundaria'] == "Linterna Astral": eventos += ["camara", "camara"]
    evento = random.choice(eventos)
    hallazgo = random.choice(zona['hallazgos'])
    datos['mision_actual'] = {"zona": zona_key, "etapa": 2, "hallazgos": [hallazgo], "evento": evento, "accion": accion}
    guardar()
    if evento == "camara": ev_txt = "\n\n🌟 <b>¡CÁMARA OCULTA!</b> Hallazgo extra al final!"; foto = "camara"
    elif evento == "guardian": ev_txt = "\n\n👤 <b>GUARDIÁN:</b> \"Demuestra que mereces pasar...\""; foto = "guardian"
    elif evento == "gato": ev_txt = "\n\n🐈 <b>VISITANTE FELINO</b> te sigue... te dará pista."; foto = "gato"
    elif evento == "niebla":
        foto = "niebla"
        if equipo['accesorio'] == "Brújula de Profundidad": ev_txt = "\n\n🌫️ Niebla... pero tu 🧭 Brújula te salvó!"
        else: ev_txt = "\n\n🌫️ <b>NIEBLA ASTRAL!</b> -5❤️ extra."
    else: ev_txt = ""; foto = zona_key
    if evento == "niebla" and equipo['accesorio'] != "Brújula de Profundidad":
        datos['energia'] = max(0, datos['energia']-5); guardar()
    texto = (
        f"{zona['nombre']}\n📊 <b>ETAPA 2/5</b> {barra(2,5)}\n\n"
        f"<b>ETAPA 2 - PRIMER HALLAZGO</b>\nEncontraste: <b>{hallazgo}</b>\n{ev_txt}\n\n"
        f"<b>ETAPA 3 - DECISIÓN</b>\nCámara de los Tres Sellos 🔮\n<i>\"El conocimiento abre el camino, la memoria revela la verdad y la paciencia concede el tesoro\"</i>\n\n¿Qué sello investigas?"
    )
    await editar_con_foto_excavacion(query, foto, texto, InlineKeyboardMarkup([
        [InlineKeyboardButton("📖 Sello del Conocimiento", callback_data=f"excv_etapa3_{zona_key}_conocimiento")],
        [InlineKeyboardButton("🌙 Sello de la Memoria", callback_data=f"excv_etapa3_{zona_key}_memoria")],
        [InlineKeyboardButton("💎 Sello de la Paciencia", callback_data=f"excv_etapa3_{zona_key}_paciencia")],
    ]))

# ===== ETAPA 3 =====
async def manejar_etapa3(query, user_id, zona_key, sello):
    datos = datos_arq(user_id)
    mision = datos.get('mision_actual', {"zona": zona_key, "hallazgos": [], "evento": "normal"})
    mision['sello'] = sello; mision['etapa'] = 3
    datos['mision_actual'] = mision; guardar()
    zona = ZONAS[zona_key]
    if sello == "conocimiento": desc = "📖 Conocimiento: Un mapa te muestra un pasadizo..."
    elif sello == "memoria": desc = "🌙 Memoria: Ves un recuerdo de Eclipse... una sombra felina..."
    else: desc = "💎 Paciencia: Esperas... y el suelo cede, aparece un cofre!"
    texto = (
        f"{zona['nombre']}\n📊 <b>ETAPA 3/5</b> {barra(3,5)}\n\n"
        f"<b>ETAPA 3 - SELLO ELEGIDO</b>\n{desc}\n\n"
        f"<b>ETAPA 4 - CÁMARA SECRETA</b>\nLa puerta se abre... ¿entras con cuidado o rápido?"
    )
    await editar_con_foto_excavacion(query, sello, texto, InlineKeyboardMarkup([
        [InlineKeyboardButton("🐢 Entrar con cuidado", callback_data=f"excv_etapa4_{zona_key}_cuidadoso")],
        [InlineKeyboardButton("🏃 Entrar rápido", callback_data=f"excv_etapa4_{zona_key}_rapido")],
    ]))

# ===== ETAPA 4 =====
async def manejar_etapa4(query, user_id, zona_key, estilo):
    datos = datos_arq(user_id)
    mision = datos.get('mision_actual', {})
    mision['estilo'] = estilo; mision['etapa'] = 4
    datos['mision_actual'] = mision; guardar()
    zona = ZONAS[zona_key]
    if estilo == "cuidadoso": desc = "🐢 Fuiste con cuidado... encontraste un objeto delicado intacto!"
    else: desc = "🏃 Entraste rápido... casi pisas una trampa, pero llegaste primero!"
    texto = (
        f"{zona['nombre']}\n📊 <b>ETAPA 4/5</b> {barra(4,5)}\n\n"
        f"<b>ETAPA 4 - RESULTADO</b>\n{desc}\n\n"
        f"<b>ETAPA 5 - FINAL</b>\nYa tienes todo. ¿Reclamas tu recompensa?"
    )
    await editar_con_foto_excavacion(query, estilo, texto, InlineKeyboardMarkup([
        [InlineKeyboardButton("🎉 ¡RECLAMAR RECOMPENSA!", callback_data=f"excv_final_{zona_key}")],
    ]))

# ===== ETAPA 5 FINAL =====
async def manejar_final(query, user_id, zona_key):
    datos = datos_arq(user_id)
    zona = ZONAS[zona_key]
    mision = datos.get('mision_actual', {"hallazgos": [], "evento": "normal", "sello": "conocimiento", "estilo": "cuidadoso"})
    arq = datos['arqueologia']
    equipo = arq['equipo']
    datos['energia'] = max(0, datos['energia'] - zona['energia'])
    hallazgo1 = mision.get('hallazgos', [random.choice(zona['hallazgos'])])[0] if mision.get('hallazgos') else random.choice(zona['hallazgos'])
    sello = mision.get('sello', 'conocimiento')
    estilo = mision.get('estilo', 'cuidadoso')
    evento = mision.get('evento', 'normal')
    if sello == "conocimiento": monedas = random.randint(200,350); hallazgo_extra = "🗺️ Mapa Incompleto"; bonus = "📖 Conocimiento: + mapa extra"
    elif sello == "memoria": monedas = random.randint(180,300); hallazgo_extra = "📓 Diario Perdido"; bonus = "🌙 Memoria: + recuerdo desbloqueado"
    else: monedas = random.randint(250,400); hallazgo_extra = "💰 Bolsa Olvidada"; bonus = "💎 Paciencia: + más monedas"
    if estilo == "cuidadoso": monedas += 30
    if equipo['principal'] == "Pico de Cristal" and "Mineral" in hallazgo1: monedas += 100; bonus += "\n🔨 Pico: +100🪙"
    if evento == "camara": monedas += 100; hallazgo_extra += " + ⭐ Fragmento Astral"
    rareza = elegir_rareza()
    conserv = elegir_conservacion(equipo['accesorio'] == "Guantes de Conservación")
    lupa_txt = f"\n🔍 Lupa: rareza {rareza}" if equipo['secundaria'] == "Lupa de Investigador" else ""
    xp = zona['xp']
    arq['hallazgos'].append(f"{hallazgo1} - {rareza} - {conserv}")
    arq['hallazgos'].append(f"{hallazgo_extra} - {rareza} - {conserv}")
    if zona_key not in arq['zonas_descubiertas']: arq['zonas_descubiertas'].append(zona_key)
    arq['excavaciones_hechas'] += 1
    arq['exp_arq'] += xp
    arq['diario'].append(f"{zona['nombre']} - Sello {sello} - {hallazgo1} ({rareza})")
    datos['monedas'] = datos.get('monedas', 0) + monedas
    datos['fragmentos'] = datos.get('fragmentos', 0) + 2
    datos['mision_actual'] = None
    nivel_antes = arq['nivel_arq']
    subio_arq = subir_nivel_arq(arq)
    guardar()
    datos2, subio_nivel = dar_xp(user_id, xp)
    guardar()
    desbloqueo = ""
    for key, z in ZONAS.items():
        if z['nivel_arq_min'] == arq['nivel_arq'] and nivel_antes < arq['nivel_arq']:
            desbloqueo = f"\n\n🔓 <b>¡DESBLOQUEASTE {z['nombre']}!</b>"
    texto = (
        f"🎉 <b>¡EXCAVACIÓN COMPLETADA! ETAPA 5/5</b> {barra(5,5)}\n\n"
        f"{zona['nombre']}\n{bonus}{lupa_txt}\n\n"
        f"<b>Hallazgos:</b>\n• {hallazgo1} - {rareza} - {conserv}\n• {hallazgo_extra} - {rareza} - {conserv}\n"
        f"• +{monedas} 🪙\n• +2 ⭐\n• +{xp} ✨ XP\n• -{zona['energia']} ❤️\n\n"
        f"📊 <b>SEGUIMIENTO:</b>\n❤️ Energía: {datos2['energia']}/100\n"
        f"👑 Nivel: {datos2['nivel']} | XP: {datos2['experiencia']}/100 {barra(datos2['experiencia'],100)}\n"
        f"🏛️ Arqueóloga: Nv {arq['nivel_arq']} | XP Arq: {arq['exp_arq']}/100 {barra(arq['exp_arq'],100)}\n"
        f"⛏️ Total: {arq['excavaciones_hechas']}\n"
    )
    if subio_nivel: texto += f"\n🎉 ¡SUBISTE A NIVEL {datos2['nivel']}!"
    if subio_arq: texto += f"\n🏛️ ¡SUBISTE A ARQUEÓLOGA NIVEL {arq['nivel_arq']}!"
    if desbloqueo: texto += desbloqueo
    else:
        for key, z in ZONAS.items():
            if arq['nivel_arq'] < z['nivel_arq_min']:
                texto += f"\n\n🎯 Te faltan {z['nivel_arq_min'] - arq['nivel_arq']} niveles para {z['nombre']}"
                break
    if conserv in ["🟡 Deteriorado", "🔴 Fragmentado"]: texto += f"\n\n🛠️ Tu hallazgo está {conserv}. Ve al Taller!"
    agregar_historial(user_id, f"🏛️ Excavación {zona['nombre']}: +{monedas}🪙")
    await editar_con_foto_excavacion(query, "final", texto, InlineKeyboardMarkup([
        [InlineKeyboardButton("🏛️ Otra excavación", callback_data="excv_menu")],
        [InlineKeyboardButton("📓 Ver mi Diario", callback_data="excv_diario")],
        [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
    ]))

async def mostrar_diario(query, user_id):
    datos = datos_arq(user_id)
    arq = datos['arqueologia']
    zonas_txt = ", ".join([ZONAS[z]['nombre'] for z in arq['zonas_descubiertas']]) or "Ninguna"
    hallazgos_txt = "\n".join([f"✦ {h}" for h in arq['hallazgos'][-10:]]) or "Sin hallazgos"
    diario_txt = "\n".join([f"✦ {d}" for d in arq['diario'][-10:]]) or "Sin expedientes"
    texto = (
        f"📓 <b>MI DIARIO + SEGUIMIENTO</b>\n\n"
        f"🏛️ Arqueóloga Nv {arq['nivel_arq']} | XP {arq['exp_arq']}/100 {barra(arq['exp_arq'],100)}\n"
        f"⛏️ Excavaciones: {arq['excavaciones_hechas']} | Zonas: {len(arq['zonas_descubiertas'])}/5\n"
        f"🗺️ Zonas: {zonas_txt}\n\n<b>Hallazgos:</b>\n{hallazgos_txt}\n\n<b>Expedientes:</b>\n{diario_txt}"
    )
    await editar_con_foto_excavacion(query, "diario", texto, InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="excv_menu")]]))

async def mostrar_taller(query, user_id):
    datos = datos_arq(user_id)
    arq = datos['arqueologia']
    deteriorados = [h for h in arq['hallazgos'] if "Deteriorado" in h or "Fragmentado" in h]
    if not deteriorados:
        await editar_con_foto_excavacion(query, "taller", "🛠️ <b>TALLER</b>\n\n✨ Todo impecable!", InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER", callback_data="excv_menu")]])); return
    texto = f"🛠️ <b>TALLER</b>\n\n🪙 {datos['monedas']:,}\nRestaurar = 100🪙 → ✨ Impecable"
    botones = [[InlineKeyboardButton(f"🛠️ {h[:35]}", callback_data=f"excv_restaurar_{i}")] for i, h in enumerate(deteriorados[:5])]
    botones.append([InlineKeyboardButton("⬅️ VOLVER", callback_data="excv_menu")])
    await editar_con_foto_excavacion(query, "taller", texto, InlineKeyboardMarkup(botones))

async def restaurar(query, user_id, idx):
    datos = datos_arq(user_id)
    arq = datos['arqueologia']
    det = [(i,h) for i,h in enumerate(arq['hallazgos']) if "Deteriorado" in h or "Fragmentado" in h]
    if idx >= len(det): return
    pos, viejo = det[idx]
    if datos['monedas'] < 100:
        await query.answer("😭 Necesitas 100🪙", show_alert=True); return
    datos['monedas'] -= 100
    arq['hallazgos'][pos] = viejo.replace("🟡 Deteriorado","✨ Impecable").replace("🔴 Fragmentado","✨ Impecable")
    guardar()
    await query.answer("✅ Restaurado!", show_alert=True)
    await mostrar_taller(query, user_id)

async def manejar_excavaciones(query, user_id):
    data = query.data
    if data in ["excv_menu", "excavaciones", "expediciones"]: await mostrar_excavaciones(query, user_id); return
    if data == "excv_herramientas": await mostrar_herramientas(query, user_id); return
    if data.startswith("excv_tool_"): await manejar_herramienta(query, user_id, data.replace("excv_tool_", "")); return
    if data.startswith("excv_bloqueada_"):
        key = data.replace("excv_bloqueada_", "")
        z = ZONAS[key]
        await query.answer(f"🔒 Necesitas Arqueóloga Nv {z['nivel_arq_min']} y Nivel {z['nivel_min']}", show_alert=True); return
    if data.startswith("excv_zona_"): await mostrar_zona(query, user_id, data.replace("excv_zona_", "")); return
    if data.startswith("excv_etapa2_"):
        p = data.replace("excv_etapa2_", "").rsplit("_",1); await manejar_etapa2(query, user_id, p[0], p[1]); return
    if data.startswith("excv_etapa3_"):
        p = data.replace("excv_etapa3_", "").rsplit("_",1); await manejar_etapa3(query, user_id, p[0], p[1]); return
    if data.startswith("excv_etapa4_"):
        p = data.replace("excv_etapa4_", "").rsplit("_",1); await manejar_etapa4(query, user_id, p[0], p[1]); return
    if data.startswith("excv_final_"): await manejar_final(query, user_id, data.replace("excv_final_", "")); return
    if data == "excv_diario": await mostrar_diario(query, user_id); return
    if data == "excv_taller": await mostrar_taller(query, user_id); return
    if data.startswith("excv_restaurar_"): await restaurar(query, user_id, int(data.replace("excv_restaurar_", ""))); return
    
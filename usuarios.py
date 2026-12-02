# ===== usuarios.py - DONDE SE GUARDAN TUS MONEDAS =====
# Este archivo es la libretita de Doña Lupe
# Aquí guarda a TODOS los usuarios y sus monedas

import json  # Para guardar los datos en un archivo .json
import os  # Para revisar si el archivo existe

# ===== ARCHIVO DONDE SE GUARDA TODO =====
# Aquí se guardan todos tus datos, aunque apagues el bot
ARCHIVO = "usuarios.json"

# ===== CARGAR USUARIOS AL PRENDER EL BOT =====
# Cuando prendes el bot, lee el archivo para no perder nada
if os.path.exists(ARCHIVO):  # Si el archivo ya existe...
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:  # ...lo abre
            USUARIOS = json.load(f)  # ...y carga a todos los usuarios
    except:
        USUARIOS = {}  # Si está dañado, empieza vacío para que no se caiga
else:
    USUARIOS = {}  # Si no existe, empieza vacío

# ===== GUARDAR =====
# Esta función guarda TODO en el archivo
# Se usa cada que compras, guardas, retiras, etc.
def guardar():
    with open(ARCHIVO, "w", encoding="utf-8") as f:  # Abre el archivo para escribir
        json.dump(USUARIOS, f, ensure_ascii=False, indent=2)  # Guarda todos los usuarios

# ===== DATOS DE UN USUARIO =====
# Esta te da tus datos, y si te falta algo, te lo crea para que no se caiga
# La usan tienda.py, inicio.py y recibo.py
def datos_usuario(user_id):
    key = str(user_id)  # Convierte tu ID a texto, porque en el archivo todo es texto
    if key not in USUARIOS:  # Si eres nueva, nunca habías usado el bot...
        # ...te crea con todo en cero
        USUARIOS[key] = {
            "monedas": 0,  # Tus monedas en mano
            "fragmentos": 0,  # Tus fragmentos
            "banco": 0,  # Lo que tienes guardado en el banco
            "nivel": 1,  # Tu nivel
            "mascota": "Sin mascota 🥺",  # Tu mascota
            "eclipse": "Eclipse Rosa 🌸",  # Tu Eclipse
            "signo": "Sin elegir ✨",  # Tu signo
            "coleccion": [],  # Tu inventario, lista vacía
            "historial": [],  # Tu historial de recibos, lista vacía
        }
        guardar()  # Lo guarda de una vez
    datos = USUARIOS[key]  # Saca tus datos
    # ===== ¡AQUÍ ESTÁ EL ARREGLO DE TU ERROR! =====
    # Si eres usuaria viejita y te falta algo, te lo crea sin borrar lo demás
    # Antes solo lo creaba para usuarias nuevas, por eso a ti te salía KeyError: 'historial'
    if "historial" not in datos:  # Si no tienes historial...
        datos["historial"] = []  # ...te lo crea vacío
    if "coleccion" not in datos:  # Si no tienes colección...
        datos["coleccion"] = []  # ...te la crea vacía
    if "banco" not in datos:  # Si no tienes banco...
        datos["banco"] = 0  # ...te lo crea en 0
    if "nivel" not in datos:  # Si no tienes nivel...
        datos["nivel"] = 1  # ...te lo crea en 1
    if "mascota" not in datos:
        datos["mascota"] = "Sin mascota 🥺"
    if "eclipse" not in datos:
        datos["eclipse"] = "Eclipse Rosa 🌸"
    if "signo" not in datos:
        datos["signo"] = "Sin elegir ✨"
    if "monedas" not in datos:
        datos["monedas"] = 0
    if "fragmentos" not in datos:
        datos["fragmentos"] = 0
    return datos  # Te regresa tus datos ya completos

# ===== SUMAR MONEDAS =====
# Te da monedas, por ejemplo la recompensa diaria o un regalo
def sumar_monedas(user_id, cantidad):
    datos = datos_usuario(user_id)  # Lee tus datos
    datos["monedas"] += cantidad  # Te suma las monedas
    guardar()  # Guarda
    return datos["monedas"]  # Te regresa cuántas tienes ahora

# ===== RESTAR MONEDAS =====
# Te quita monedas, si sí te alcanza te dice True, si no te alcanza te dice False
# La usa el banco para guardar y para regalar
def restar_monedas(user_id, cantidad):
    datos = datos_usuario(user_id)  # Lee tus datos
    if datos["monedas"] >= cantidad:  # Si sí te alcanza...
        datos["monedas"] -= cantidad  # ...te las quita (AQUÍ RESTA)
        guardar()  # Guarda
        return True  # Dice que sí se pudo
    return False  # Si no te alcanza, dice que no se pudo

# ===== AGREGAR AL HISTORIAL / RECIBOS =====
# Anota lo que compraste, guardaste, etc. en tu historial
# Esto es lo que sale en "🧾 MIS RECIBOS"
# Lo usan tienda.py e inicio.py
def agregar_historial(user_id, texto):
    datos = datos_usuario(user_id)  # Lee tus datos (aquí ya te crea el historial si no lo tienes)
    if "historial" not in datos:  # Por si acaso, si no tienes historial...
        datos["historial"] = []  # ...te lo crea
    datos["historial"].insert(0, texto)  # Te pone lo nuevo hasta arriba
    datos["historial"] = datos["historial"][:20]  # Solo guarda los últimos 20 para que no se haga gigante
    guardar()  # Guarda
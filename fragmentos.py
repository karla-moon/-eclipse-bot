from telegram import InlineKeyboardButton, InlineKeyboardMarkup

# 🌑 UNIVERSO ECLIPSE - FRAGMENTOS 🌑
UNIVERSO = {
    "bestiario": {
        "titulo": "BESTIARIO",
        "emoji": "🐉",
        "desc": "Criaturas y seres fantasticos del Eclipse.",
        "items": {
            "sombra": {"nombre": "Sombra Viviente", "rareza": "Comun", "desc": "Ser que nace de la oscuridad. Timida, se esconde.", "precio": 50, "emoji": "👻"},
            "kodama": {"nombre": "Espiritu del Bosque", "rareza": "Raro", "desc": "Pequeno habitante de mundos olvidados.", "precio": 120, "emoji": "🌿"},
            "fenix": {"nombre": "Fenix Legendario", "rareza": "Legendario", "desc": "Renace de sus cenizas. Valiente y majestuoso.", "precio": 300, "emoji": "🔥"},
            "espectro": {"nombre": "Espectro Travieso", "rareza": "Comun", "desc": "Fantasmita con muchas personalidades.", "precio": 70, "emoji": "👻"},
            "dragon": {"nombre": "Dragon Eterno", "rareza": "Legendario", "desc": "Guardian final del universo.", "precio": 500, "emoji": "🐉"},
        }
    },
    "reliquias": {
        "titulo": "RELIQUIAS",
        "emoji": "🔮",
        "desc": "Objetos y artefactos antiguos con poder.",
        "items": {
            "pocion": {"nombre": "Pocion Misteriosa", "rareza": "Comun", "desc": "Elixir, esencia y brebaje de Dona Lupe.", "precio": 60, "emoji": "🧪"},
            "llave": {"nombre": "Llave Perdida", "rareza": "Raro", "desc": "Llave que pertenece a un lugar secreto.", "precio": 140, "emoji": "🗝️"},
            "carta": {"nombre": "Carta del Destino", "rareza": "Epico", "desc": "Carta con simbolos y mensajes ocultos.", "precio": 220, "emoji": "🃏"},
            "cristal": {"nombre": "Cristal Antiguo", "rareza": "Raro", "desc": "Piedra con poder ficticio y rareza unica.", "precio": 180, "emoji": "💎"},
        }
    },
    "alteregos": {
        "titulo": "ALTER EGOS",
        "emoji": "🪞",
        "desc": "Identidades, personajes y personalidades.",
        "items": {
            "espejo": {"nombre": "Espejo del Alma", "rareza": "Epico", "desc": "Te muestra tu otra personalidad.", "precio": 200, "emoji": "🪞"},
            "mascara": {"nombre": "Mascara Oculta", "rareza": "Raro", "desc": "Una identidad nueva, una apariencia nueva.", "precio": 150, "emoji": "🎭"},
            "alma": {"nombre": "Alma Perdida", "rareza": "Comun", "desc": "Personaje misterioso por descubrir.", "precio": 80, "emoji": "🕯️"},
        }
    },
    "dimensiones": {
        "titulo": "DIMENSIONES",
        "emoji": "🏰",
        "desc": "Mundos y lugares secretos del Eclipse.",
        "items": {
            "castillo": {"nombre": "Castillo Olvidado", "rareza": "Epico", "desc": "Un castillo que nadie recuerda.", "precio": 250, "emoji": "🏰"},
            "bosque": {"nombre": "Bosque de los Susurros", "rareza": "Raro", "desc": "Los arboles susurran secretos.", "precio": 160, "emoji": "🌲"},
            "biblioteca": {"nombre": "Biblioteca Prohibida", "rareza": "Legendario", "desc": "Libros que no deberias leer...", "precio": 350, "emoji": "📚"},
            "reino": {"nombre": "Reino Sumergido", "rareza": "Epico", "desc": "Un mundo bajo el mar del Eclipse.", "precio": 280, "emoji": "🌊"},
        }
    },
    "mutaciones": {
        "titulo": "MUTACIONES",
        "emoji": "🧬",
        "desc": "Variantes y transformaciones especiales.",
        "items": {
            "mutante1": {"nombre": "Sombra Mutante", "rareza": "Epico", "desc": "Una sombra con apariencia especial.", "precio": 220, "emoji": "🧬"},
            "mutante2": {"nombre": "Fenix Dorado", "rareza": "Legendario", "desc": "Fenix con mutacion dorada, ultra raro.", "precio": 450, "emoji": "✨"},
            "mutante3": {"nombre": "Gato Cosmico", "rareza": "Raro", "desc": "Gato que mutó bajo un eclipse.", "precio": 170, "emoji": "🐈‍⬛"},
        }
    },
    "archivos": {
        "titulo": "ARCHIVOS",
        "emoji": "📜",
        "desc": "Historias, leyendas y misterios.",
        "items": {
            "pergamino": {"nombre": "Pergamino Secreto", "rareza": "Comun", "desc": "Historia del universo Eclipse.", "precio": 40, "emoji": "📜"},
            "eco": {"nombre": "Eco Perdido", "rareza": "Raro", "desc": "Mensaje y recuerdo de otro tiempo.", "precio": 130, "emoji": "🎐"},
            "fosil": {"nombre": "Fosil Antiguo", "rareza": "Epico", "desc": "Restos de una criatura antigua.", "precio": 210, "emoji": "🦴"},
        }
    },
    "tesoros": {
        "titulo": "TESOROS",
        "emoji": "💎",
        "desc": "Colecciones especiales, piezas ocultas.",
        "items": {
            "amuleto": {"nombre": "Amuleto Eclipse", "rareza": "Epico", "desc": "Accesorio especial de proteccion.", "precio": 240, "emoji": "🧿"},
            "nido": {"nombre": "Nido Secreto", "rareza": "Raro", "desc": "Lugar donde habitan criaturas.", "precio": 150, "emoji": "🪺"},
            "pieza": {"nombre": "Pieza Oculta", "rareza": "Legendario", "desc": "Pieza para completar tu coleccion.", "precio": 400, "emoji": "🧩"},
        }
    },
}

def teclado_fragmentos():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🐉 BESTIARIO", callback_data="frag_bestiario")],
        [InlineKeyboardButton("🔮 RELIQUIAS", callback_data="frag_reliquias")],
        [InlineKeyboardButton("🪞 ALTER EGOS", callback_data="frag_alteregos")],
        [InlineKeyboardButton("🏰 DIMENSIONES", callback_data="frag_dimensiones")],
        [InlineKeyboardButton("🧬 MUTACIONES", callback_data="frag_mutaciones")],
        [InlineKeyboardButton("📜 ARCHIVOS", callback_data="frag_archivos")],
        [InlineKeyboardButton("💎 TESOROS", callback_data="frag_tesoros")],
        [InlineKeyboardButton("⬅️ VOLVER", callback_data="volver")],
    ])

async def mostrar_fragmentos(query, datos):
    texto = (
        "━━━━━━━━━━━━━━━\n"
        "✦  FRAGMENTOS  ✦\n"
        "Archivo de los secretos del Eclipse\n"
        "━━━━━━━━━━━━━━━\n\n"
        "Un museo, un catalogo, un mundo\n"
        "por descubrir...\n\n"
        f"⭐ TUS FRAGMENTOS: {datos['fragmentos']}\n"
        f"🪙 TUS MONEDAS: {datos['monedas']}\n\n"
        "Elige una sala del museo:"
    )
    return texto, teclado_fragmentos()

async def mostrar_categoria(query, cat, datos):
    info = UNIVERSO[cat]
    texto = (
        f"━━━━━━━━━━━━━━━\n"
        f"{info['emoji']}  {info['titulo']}  {info['emoji']}\n"
        f"━━━━━━━━━━━━━━━\n\n"
        f"{info['desc']}\n\n"
        f"🪙 TUS MONEDAS: {datos['monedas']}\n\n"
    )
    botones = []
    for codigo, item in info['items'].items():
        texto += f"{item['emoji']} {item['nombre']}\n"
        texto += f"Rareza: {item['rareza']}\n"
        texto += f"{item['desc']}\n"
        texto += f"💰 {item['precio']} monedas\n\n"
        botones.append([InlineKeyboardButton(f"{item['emoji']} COLECCIONAR {item['nombre'].upper()} - {item['precio']} 🪙", callback_data=f"coleccionar_{cat}_{codigo}")])
    botones.append([InlineKeyboardButton("⬅️ VOLVER A FRAGMENTOS", callback_data="fragmentos")])
    return texto, InlineKeyboardMarkup(botones)
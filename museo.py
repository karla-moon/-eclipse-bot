# ===== museo.py - MUSEO DEL UNIVERSO ECLIPSE =====
# Aquí está el Prólogo + las Salas. No toca monedas ni nada, solo cuenta la historia.

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

# ---------- PRÓLOGO - dividido en partes para que se sienta como cuento ----------

PROLOGO = [
    (
        "🌑 <b>ECLIPSE</b>\n"
        "<i>El origen de un universo olvidado.</i>\n\n"
        "Bienvenido, viajero.\n\n"
        "Antes de continuar, quiero contarte una historia. Una historia que comenzó mucho antes de que existieran los mundos que hoy conoces, antes de que las estrellas iluminaran el cielo y antes de que el tiempo tuviera un nombre.\n\n"
        "Acércate y presta atención, porque lo que estás a punto de conocer no es una simple leyenda. Es el origen de todo lo que hoy forma parte del Universo Eclipse.",
        "https://images.openai.com/static-rsc-4/aq2jP4wjw2wSbN2wTlV-pR0nvA_55k5ogDXAGBatINvWIfTqsgmKyS88geAP2Hz9o7CvxqIHKUKLK5wME_4NkpiJo-4DuZGd6sKVjjx6xPNZbrJH7NBKX0pdoMwgwclzQlVpgstyJJGPs15OHtwJEhT682ACNPh3qlUjHns4uW0ENqrtA7Fq18ni8aFb22Jh?purpose=fullsize"
    ),
    (
        "Todo comenzó en el Vacío.\n\n"
        "Al principio no existía absolutamente nada. No había luz, oscuridad, planetas ni constelaciones. Solo una inmensa extensión de silencio que parecía no tener principio ni final.\n\n"
        "Pero de aquella inmensidad surgió una pequeña energía. No era una estrella ni una criatura, sino la unión de dos fuerzas opuestas: la claridad y la penumbra.\n\n"
        "Ambas comenzaron a girar una alrededor de la otra, hasta que su encuentro dio origen al primer firmamento.\n\n"
        "Y así nacieron las estrellas, las constelaciones y las primeras dimensiones.",
        None
    ),
    (
        "Pero un universo tan inmenso no podía permanecer vacío para siempre.\n\n"
        "De aquella creación surgieron los primeros habitantes: los Astrales.\n\n"
        "Eran criaturas extraordinarias. No pertenecían al mundo humano ni al animal, aunque compartían características de ambos. Cada una poseía una esencia distinta y una conexión especial con algún rincón del firmamento.\n\n"
        "Entre ellos existían felinos capaces de caminar entre las sombras, búhos que podían encontrar caminos ocultos entre las estrellas y dragones encargados de proteger antiguas fuentes de energía.\n\n"
        "Cada especie tenía un propósito.",
        "https://images.openai.com/static-rsc-4/9_IXrrNK55boICYYUEQplwx4KPnyQxpfOGs4Tg-te1r7Zie1kWf8QIX2H7Nnt9IJPR1wGQ8tzLJADn-2WqJ_mlzmY28ZSXD0vnlIwpQYQwoGKLV4c7vPJgjs3w7KePzlsQV9lzSlDyMc6RZ2MiIptT6o8lknW-cx-UxyhArpFdsydhEgqLTWR_p9EJKbvcb8?purpose=fullsize"
    ),
    (
        "Y entre todos aquellos seres existió uno cuya naturaleza era diferente a la de los demás.\n\n"
        "Su nombre era Eclipse.\n\n"
        "Eclipse no era un dios, tampoco un rey. Era un ser nacido de aquellas dos fuerzas que dieron origen al primer firmamento.\n\n"
        "Su apariencia era semejante a la de un humano, pero conservaba los rasgos de su naturaleza felina: orejas, cola y una mirada capaz de distinguir aquello que permanecía oculto entre la luz y la oscuridad.\n\n"
        "Con el paso del tiempo, se convirtió en el guardián de los firmamentos.\n\n"
        "Su deber era mantener conectadas las dimensiones y proteger el equilibrio que permitía a cada mundo existir.\n\n"
        "Durante mucho tiempo, todo permaneció en armonía.\n\n"
        "Hasta que llegó una noche que cambiaría el destino de todos.\n\n"
        "<b>La Gran Ruptura.</b>",
        "https://images.openai.com/static-rsc-4/WOZoFE_Jh_p4PVy_-8RWp8Bj7eK28TcxmvirCIBgCFpUdJWjZb0sG2MbXslHqzXchyllrkGAJeozDHypvWkk5UmuqFxucHS3W0-K2b50kFw2V-AKN6qf54Adz0KrmhviHTM3O4cWqcOHLoUOqEke5N8_k-dO-AjWm-ouXHdcTM_CnBTnG-1MfI0xyOcc4pS4?purpose=fullsize"
    ),
    (
        "Nadie sabe con certeza qué provocó aquel acontecimiento. Los antiguos registros apenas conservan fragmentos de lo sucedido.\n\n"
        "Una fuerza desconocida atravesó los límites del universo y comenzó a alterar el equilibrio original.\n\n"
        "Los firmamentos se separaron, las constelaciones perdieron su lugar y las dimensiones quedaron divididas.\n\n"
        "Eclipse intentó detenerlo. Luchó por mantener unidos aquellos mundos que había protegido durante tanto tiempo, pero ni siquiera él pudo evitar lo inevitable.\n\n"
        "Su esencia terminó fragmentándose.\n\n"
        "Sus recuerdos se dispersaron junto con su energía y los Astrales que sobrevivieron fueron arrastrados hacia distintas dimensiones.\n\n"
        "Desde entonces, aquella noche quedó registrada como el acontecimiento más importante de la historia celestial.\n\n"
        "Y de Eclipse... apenas quedaron algunos recuerdos.",
        "https://images.openai.com/static-rsc-4/jkug4Z04kjRRMv5i9ca1JK-UbL8RxGn6V1QFOXrik4ka0KZ4fmvghWSN0P6ONI1Wx6nOuSFdUhpqAA5zHomRfqzdlX-Xk2qXH9oYyiTJ6dEmySbTDY-PN0vFH4dZr9pNvKtoIIWGdNCYWsa6-rxQW3Ujj-v0qX1ulfZP0NtQjgh5BdfXOajTbU21e1NIuyD2?purpose=fullsize"
    ),
    (
        "Pero esta historia todavía no había terminado.\n\n"
        "Mucho tiempo después, en una dimensión aparentemente ordinaria, existía un pequeño establecimiento atendido por una mujer bastante peculiar.\n\n"
        "Su nombre era Doña Lupe.\n\n"
        "Doña Lupe era una comerciante conocida por recorrer lugares extraños, coleccionar objetos antiguos y negociar con visitantes provenientes de mundos que nadie más conocía.\n\n"
        "Una tarde, mientras organizaba algunas de sus pertenencias, encontró una pequeña criatura felina cerca de su establecimiento.\n\n"
        "Tenía una apariencia extraña, unas orejas particulares y unos ojos que parecían guardar el brillo de miles de estrellas.\n\n"
        "La criatura no recordaba quién era ni de dónde venía.",
        "https://images.openai.com/static-rsc-4/43xk5uK8vTHCIfnAXXhIp0E7iDKujiMYr5G5TCnaBCdlYgIyzXY50FoqhXkcQOfbjSZUncIjKRTHsiDDVpBv_c0p_p-2FGjnfzYo6t9sP3p4ZUvawmCcz_e_Pzr5y3tfapkSXp0OYaGgACaG0u6D_vK63X1MIjN8eW7Vo80dp14eaFc7FCuGMH0x79yyJ8BA?purpose=fullsize"
    ),
    (
        "Doña Lupe, que nunca había sido capaz de ignorar a un animalito necesitado, decidió llevarlo consigo.\n\n"
        "Le dio un lugar donde descansar, algo de comer y un nombre.\n\n"
        "<b>Eclipse.</b>\n\n"
        "Sin saberlo, acababa de encontrar al antiguo guardián de los firmamentos.\n\n"
        "Con el tiempo, aquel pequeño establecimiento comenzó a recibir visitantes de distintas dimensiones. Los objetos que Doña Lupe había reunido resultaron ser mucho más especiales de lo que imaginaba.\n\n"
        "Había fragmentos de energía, reliquias antiguas, monedas de otros mundos y hasta pequeños huevos que contenían criaturas astrales.\n\n"
        "Así, lo que alguna vez fue un simple establecimiento terminó convirtiéndose en un punto de encuentro entre mundos.\n\n"
        "<b>El Changarro de Doña Lupe.</b>",
        "https://images.openai.com/static-rsc-4/ezMbxFmu0l2pCN9eXlj9xQBAHNgnirVcYM-n1C4K1H7WvuUBlRJceKGzappMHYXd2eV4G951gzpGHFFLQ2ke1B8JBIGIHZppaSg-bIj6kVn4J_be_yTFxNm1_5eP-sHWZvGX62wMT5-bP2VqV_MpYGqDtuay3p9UnQCwq7yatjS2Z580STtni_Iak-S4vnNa?purpose=fullsize"
    ),
    (
        "Los viajeros comenzaron a llegar. Algunos buscaban tesoros, otros querían conocer criaturas nuevas y muchos simplemente deseaban explorar aquel extraño universo.\n\n"
        "Para proteger las riquezas de quienes lo visitaban, se habilitó un espacio especial: el Banco Celestial.\n\n"
        "Y para conservar los acontecimientos, los descubrimientos y los antiguos conocimientos, Doña Lupe decidió crear un archivo donde ninguna historia pudiera perderse nuevamente.\n\n"
        "<b>Así nació el Museo del Universo.</b>",
        "https://images.openai.com/static-rsc-4/WvWaaQ1i0sqEYk74qRmMJpJJCl61i4B9MljpQmG3iCevR89IwkAR5MXRDjdzKidVhtxEN72eNSEd6anqDwCAH_SdcgFlNcfjwLllnnYOoTatp12QMwB5q6vV6ItaLd-zjQQMMrmxdR77AlB4AzmN91rPG_LMgO4M4otPMUTfIuRcpGWcXm6zN0Lhf8GjL4m?purpose=fullsize"
    ),
    (
        "Quizá ahora te preguntes qué haces tú en medio de toda esta historia.\n\n"
        "La respuesta es sencilla, viajero.\n\n"
        "Tu llegada también forma parte de este universo.\n\n"
        "Al entrar, recibes una pequeña manifestación de Eclipse y la oportunidad de construir tu propio recorrido. Puedes reunir fragmentos, conocer criaturas astrales, descubrir reliquias y conservar tus hallazgos.\n\n"
        "Pero recuerda algo: aquí no todo se trata de acumular tesoros.\n\n"
        "Hay historias escondidas detrás de cada objeto, secretos esperando ser descubiertos y dimensiones que todavía no han vuelto a abrir sus puertas.\n\n"
        "Porque aunque Eclipse haya perdido sus recuerdos, su historia continúa escribiéndose.\n\n"
        "Y existe una pregunta que ni siquiera los antiguos registros han podido responder:\n\n"
        "<b>¿Qué fue realmente lo que provocó la Gran Ruptura?</b>\n\n"
        "Tal vez algún día lo descubramos.\n\n"
        "Hasta entonces, disfruta tu estancia, conoce a sus habitantes y no olvides visitar a Doña Lupe. Seguramente tendrá algo que ofrecerte... aunque nunca se sabe si será un buen negocio.",
        "https://images.openai.com/static-rsc-4/rjoR3jd70osl0yA842u9N8df3bwh9oQIfskOFddn2KueY07-FXdNZAGC0mjZi7k8DfPxbPaHQ-SDzOFBsD2TGP8JL7XExmBDcwsXf4VV6EqWyablt2K4zMwQBfmT9VL0w29qAuoXbojiieQrGoa1oIVGspkECl05Ts712Cp8lBc8G2h88alYLnL-93NlTlPQ?purpose=fullsize"
    ),
    (
        "<b>FIN DEL PRÓLOGO</b>\n\n"
        "«Algunos universos nacen de una estrella. Otros, de un encuentro. Y hay historias que comienzan cuando alguien decide no olvidar».\n\n"
        "<b>UNIVERSO ECLIPSE</b>\n"
        "ARCHIVUM ASTRALIS · REGISTRO DE ORIGEN\n\n"
        "✨ Ya desbloqueaste el Museo. Ahora puedes explorar las salas.",
        None
    ),
]

# ---------- SALAS ----------

SALAS = {
    "sala1": (
        "🌑 Sala 1 - Los Astrales",
        "Los Astrales son los primeros habitantes. No son humanos ni animales, son los dos.\n\n"
        "🐱 Felinos: caminan entre sombras.\n"
        "🦉 Búhos: encuentran caminos ocultos entre estrellas.\n"
        "🐉 Dragones: protegen las fuentes de energía.\n\n"
        "Cuando compras una mascota en el Changarro, en realidad estás reuniendo a un Astral con Eclipse."
    ),
    "sala2": (
        "💥 Sala 2 - La Gran Ruptura",
        "Nadie sabe qué la provocó.\n\n"
        "Una fuerza desconocida rompió el equilibrio. Los firmamentos se separaron y la esencia de Eclipse se hizo pedacitos.\n\n"
        "Cada Fragmento ⭐ que compras es un pedacito de su memoria. Por eso valen tanto."
    ),
    "sala3": (
        "🩸 Sala 3 - Doña Lupe",
        "Doña Lupe recorría dimensiones coleccionando objetos antiguos.\n\n"
        "Encontró a Eclipse chiquito, sin memoria, y le dio café de olla, tamales y un hogar.\n\n"
        "Por eso su Changarro no es una tienda normal, es el refugio de Eclipse."
    ),
    "sala4": (
        "🏛️ Sala 4 - El Changarro, El Banco y El Museo",
        "🛍️ Changarro: Donde llegan los objetos que Doña Lupe encontró.\n"
        "🏛️ Banco: Para que tus riquezas no se pierdan como se perdió Eclipse.\n"
        "🌌 Museo: Para que ninguna historia se vuelva a perder."
    ),
    "sala5": (
        "❓ Sala 5 - El Misterio Final",
        "¿Qué provocó la Gran Ruptura?\n\n"
        "Ni los registros lo saben.\n\n"
        "Dicen que cuando Eclipse recuerde todo, cuando juntes 100 Fragmentos, él mismo te lo dirá...\n\n"
        "Sigue juntando fragmentos, viajero."
    ),
}

# ---------- TECLADOS DEL MUSEO ----------

def menu_museo():
    kb = [
        [InlineKeyboardButton("📖 LEER PRÓLOGO - El Origen", callback_data="museo_prologo_0")],
        [InlineKeyboardButton("🌑 Sala 1 - Los Astrales", callback_data="museo_sala_sala1")],
        [InlineKeyboardButton("💥 Sala 2 - La Gran Ruptura", callback_data="museo_sala_sala2")],
        [InlineKeyboardButton("🩸 Sala 3 - Doña Lupe", callback_data="museo_sala_sala3")],
        [InlineKeyboardButton("🏛️ Sala 4 - Changarro, Banco y Museo", callback_data="museo_sala_sala4")],
        [InlineKeyboardButton("❓ Sala 5 - El Misterio Final", callback_data="museo_sala_sala5")],
        [InlineKeyboardButton("⬅️ VOLVER AL INICIO", callback_data="volver")],
    ]
    return InlineKeyboardMarkup(kb)

def teclado_prologo(i):
    botones = []
    if i > 0:
        botones.append(InlineKeyboardButton("⬅️ Anterior", callback_data=f"museo_prologo_{i-1}"))
    if i < len(PROLOGO) - 1:
        botones.append(InlineKeyboardButton("➡️ Siguiente", callback_data=f"museo_prologo_{i+1}"))
    else:
        botones.append(InlineKeyboardButton("🏛️ IR AL MUSEO", callback_data="museo_menu"))
    return InlineKeyboardMarkup([botones, [InlineKeyboardButton("⬅️ SALIR DEL CUENTO", callback_data="museo_menu")]])

def teclado_sala():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ VOLVER AL MUSEO", callback_data="museo_menu")]])
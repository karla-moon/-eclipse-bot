# ===== museo.py - MUSEO DEL UNIVERSO ECLIPSE + ARCHIVO PERDIDO - LETRA MISTERIOSA =====
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

# ---------- PRÓLOGO - HISTORIA INTACTA, SOLO TÍTULOS CON LETRA MISTERIOSA ----------

PROLOGO = [
    (
        "🌑 <b>𝓔𝓒𝓛𝓘𝓟𝓢𝓔</b>\n"
        "<i>𝓔𝓵 𝓸𝓻𝓲𝓰𝓮𝓷 𝓭𝓮 𝓾𝓷 𝓾𝓷𝓲𝓿𝓮𝓻𝓼𝓸 𝓸𝓵𝓿𝓲𝓭𝓪𝓭𝓸.</i>\n\n"
        "𝓑𝓲𝓮𝓷𝓿𝓮𝓷𝓲𝓭𝓸, 𝓿𝓲𝓪𝓳𝓮𝓻𝓸.\n\n"
        "Antes de continuar, quiero contarte una historia. Una historia que comenzó mucho antes de que existieran los mundos que hoy conoces, antes de que las estrellas iluminaran el cielo y antes de que el tiempo tuviera un nombre.\n\n"
        "Acércate y presta atención, porque lo que estás a punto de conocer no es una simple leyenda. Es el origen de todo lo que hoy forma parte del Universo Eclipse.",
        "https://images.openai.com/static-rsc-4/aq2jP4wjw2wSbN2wTlV-pR0nvA_55k5ogDXAGBatINvWIfTqsgmKyS88geAP2Hz9o7CvxqIHKUKLK5wME_4NkpiJo-4DuZGd6sKVjjx6xPNZbrJH7NBKX0pdoMwgwclzQlVpgstyJJGPs15OHtwJEhT682ACNPh3qlUjHns4uW0ENqrtA7Fq18ni8aFb22Jh?purpose=fullsize"
    ),
    (
        "𝓣𝓸𝓭𝓸 𝓬𝓸𝓶𝓮𝓷𝔃ó 𝓮𝓷 𝓮𝓵 𝓥𝓪𝓬í𝓸.\n\n"
        "Al principio no existía absolutamente nada. No había luz, oscuridad, planetas ni constelaciones. Solo una inmensa extensión de silencio que parecía no tener principio ni final.\n\n"
        "Pero de aquella inmensidad surgió una pequeña energía. No era una estrella ni una criatura, sino la unión de dos fuerzas opuestas: la claridad y la penumbra.\n\n"
        "Ambas comenzaron a girar una alrededor de la otra, hasta que su encuentro dio origen al primer firmamento.\n\n"
        "Y así nacieron las estrellas, las constelaciones y las primeras dimensiones.",
        None
    ),
    (
        "𝓟𝓮𝓻𝓸 𝓾𝓷 𝓾𝓷𝓲𝓿𝓮𝓻𝓼𝓸 𝓽𝓪𝓷 𝓲𝓷𝓶𝓮𝓷𝓼𝓸 𝓷𝓸 𝓹𝓸𝓭í𝓪 𝓹𝓮𝓻𝓶𝓪𝓷𝓮𝓬𝓮𝓻 𝓿𝓪𝓬í𝓸 𝓹𝓪𝓻𝓪 𝓼𝓲𝓮𝓶𝓹𝓻𝓮.\n\n"
        "De aquella creación surgieron los primeros habitantes: los Astrales.\n\n"
        "Eran criaturas extraordinarias. No pertenecían al mundo humano ni al animal, aunque compartían características de ambos. Cada una poseía una esencia distinta y una conexión especial con algún rincón del firmamento.\n\n"
        "Entre ellos existían felinos capaces de caminar entre las sombras, búhos que podían encontrar caminos ocultos entre las estrellas y dragones encargados de proteger antiguas fuentes de energía.\n\n"
        "Cada especie tenía un propósito.",
        "https://images.openai.com/static-rsc-4/9_IXrrNK55boICYYUEQplwx4KPnyQxpfOGs4Tg-te1r7Zie1kWf8QIX2H7Nnt9IJPR1wGQ8tzLJADn-2WqJ_mlzmY28ZSXD0vnlIwpQYQwoGKLV4c7vPJgjs3w7KePzlsQV9lzSlDyMc6RZ2MiIptT6o8lknW-cx-UxyhArpFdsydhEgqLTWR_p9EJKbvcb8?purpose=fullsize"
    ),
    (
        "𝓨 𝓮𝓷𝓽𝓻𝓮 𝓽𝓸𝓭𝓸𝓼 𝓪𝓺𝓾𝓮𝓵𝓵𝓸𝓼 𝓼𝓮𝓻𝓮𝓼 𝓮𝔁𝓲𝓼𝓽𝓲ó 𝓾𝓷𝓸 𝓬𝓾𝔂𝓪 𝓷𝓪𝓽𝓾𝓻𝓪𝓵𝓮𝔃𝓪 𝓮𝓻𝓪 𝓭𝓲𝓯𝓮𝓻𝓮𝓷𝓽𝓮.\n\n"
        "Su nombre era Eclipse.\n\n"
        "Eclipse no era un dios, tampoco un rey. Era un ser nacido de aquellas dos fuerzas que dieron origen al primer firmamento.\n\n"
        "Su apariencia era semejante a la de un humano, pero conservaba los rasgos de su naturaleza felina: orejas, cola y una mirada capaz de distinguir aquello que permanecía oculto entre la luz y la oscuridad.\n\n"
        "Con el paso del tiempo, se convirtió en el guardián de los firmamentos.\n\n"
        "Su deber era mantener conectadas las dimensiones y proteger el equilibrio que permitía a cada mundo existir.\n\n"
        "Durante mucho tiempo, todo permaneció en armonía.\n\n"
        "Hasta que llegó una noche que cambiaría el destino de todos.\n\n"
        "<b>𝓛𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪.</b>",
        "https://images.openai.com/static-rsc-4/WOZoFE_Jh_p4PVy_-8RWp8Bj7eK28TcxmvirCIBgCFpUdJWjZb0sG2MbXslHqzXchyllrkGAJeozDHypvWkk5UmuqFxucHS3W0-K2b50kFw2V-AKN6qf54Adz0KrmhviHTM3O4cWqcOHLoUOqEke5N8_k-dO-AjWm-ouXHdcTM_CnBTnG-1MfI0xyOcc4pS4?purpose=fullsize"
    ),
    (
        "𝓝𝓪𝓭𝓲𝓮 𝓼𝓪𝓫𝓮 𝓬𝓸𝓷 𝓬𝓮𝓻𝓽𝓮𝔃𝓪 𝓺𝓾é 𝓹𝓻𝓸𝓿𝓸𝓬ó 𝓪𝓺𝓾𝓮𝓵 𝓪𝓬𝓸𝓷𝓽𝓮𝓬𝓲𝓶𝓲𝓮𝓷𝓽𝓸.\n\n"
        "Los antiguos registros apenas conservan fragmentos de lo sucedido.\n\n"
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
        "𝓟𝓮𝓻𝓸 𝓮𝓼𝓽𝓪 𝓱𝓲𝓼𝓽𝓸𝓻𝓲𝓪 𝓽𝓸𝓭𝓪𝓿í𝓪 𝓷𝓸 𝓱𝓪𝓫í𝓪 𝓽𝓮𝓻𝓶𝓲𝓷𝓪𝓭𝓸.\n\n"
        "Mucho tiempo después, en una dimensión aparentemente ordinaria, existía un pequeño establecimiento atendido por una mujer bastante peculiar.\n\n"
        "Su nombre era Doña Lupe.\n\n"
        "Doña Lupe era una comerciante conocida por recorrer lugares extraños, coleccionar objetos antiguos y negociar con visitantes provenientes de mundos que nadie más conocía.\n\n"
        "Una tarde, mientras organizaba algunas de sus pertenencias, encontró una pequeña criatura felina cerca de su establecimiento.\n\n"
        "Tenía una apariencia extraña, unas orejas particulares y unos ojos que parecían guardar el brillo de miles de estrellas.\n\n"
        "La criatura no recordaba quién era ni de dónde venía.",
        "https://images.openai.com/static-rsc-4/43xk5uK8vTHCIfnAXXhIp0E7iDKujiMYr5G5TCnaBCdlYgIyzXY50FoqhXkcQOfbjSZUncIjKRTHsiDDVpBv_c0p_p-2FGjnfzYo6t9sP3p4ZUvawmCcz_e_Pzr5y3tfapkSXp0OYaGgACaG0u6D_vK63X1MIjN8eW7Vo80dp14eaFc7FCuGMH0x79yyJ8BA?purpose=fullsize"
    ),
    (
        "𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮, 𝓺𝓾𝓮 𝓷𝓾𝓷𝓬𝓪 𝓱𝓪𝓫í𝓪 𝓼𝓲𝓭𝓸 𝓬𝓪𝓹𝓪𝔃 𝓭𝓮 𝓲𝓰𝓷𝓸𝓻𝓪𝓻 𝓪 𝓾𝓷 𝓪𝓷𝓲𝓶𝓪𝓵𝓲𝓽𝓸 𝓷𝓮𝓬𝓮𝓼𝓲𝓽𝓪𝓭𝓸, 𝓭𝓮𝓬𝓲𝓭𝓲ó 𝓵𝓵𝓮𝓿𝓪𝓻𝓵𝓸 𝓬𝓸𝓷𝓼𝓲𝓰𝓸.\n\n"
        "Le dio un lugar donde descansar, algo de comer y un nombre.\n\n"
        "<b>𝓔𝓬𝓵𝓲𝓹𝓼𝓮.</b>\n\n"
        "Sin saberlo, acababa de encontrar al antiguo guardián de los firmamentos.\n\n"
        "Con el tiempo, aquel pequeño establecimiento comenzó a recibir visitantes de distintas dimensiones. Los objetos que Doña Lupe había reunido resultaron ser mucho más especiales de lo que imaginaba.\n\n"
        "Había fragmentos de energía, reliquias antiguas, monedas de otros mundos y hasta pequeños huevos que contenían criaturas astrales.\n\n"
        "Así, lo que alguna vez fue un simple establecimiento terminó convirtiéndose en un punto de encuentro entre mundos.\n\n"
        "<b>𝓔𝓵 𝓒𝓱𝓪𝓷𝓰𝓪𝓻𝓻𝓸 𝓭𝓮 𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮.</b>",
        "https://images.openai.com/static-rsc-4/ezMbxFmu0l2pCN9eXlj9xQBAHNgnirVcYM-n1C4K1H7WvuUBlRJceKGzappMHYXd2eV4G951gzpGHFFLQ2ke1B8JBIGIHZppaSg-bIj6kVn4J_be_yTFxNm1_5eP-sHWZvGX62wMT5-bP2VqV_MpYGqDtuay3p9UnQCwq7yatjS2Z580STtni_Iak-S4vnNa?purpose=fullsize"
    ),
    (
        "𝓛𝓸𝓼 𝓿𝓲𝓪𝓳𝓮𝓻𝓸𝓼 𝓬𝓸𝓶𝓮𝓷𝔃𝓪𝓻𝓸𝓷 𝓪 𝓵𝓵𝓮𝓰𝓪𝓻.\n\n"
        "Algunos buscaban tesoros, otros querían conocer criaturas nuevas y muchos simplemente deseaban explorar aquel extraño universo.\n\n"
        "Para proteger las riquezas de quienes lo visitaban, se habilitó un espacio especial: el Banco Celestial.\n\n"
        "Y para conservar los acontecimientos, los descubrimientos y los antiguos conocimientos, Doña Lupe decidió crear un archivo donde ninguna historia pudiera perderse nuevamente.\n\n"
        "<b>𝓐𝓼í 𝓷𝓪𝓬𝓲ó 𝓮𝓵 𝓜𝓾𝓼𝓮𝓸 𝓭𝓮𝓵 𝓤𝓷𝓲𝓿𝓮𝓻𝓼𝓸.</b>",
        "https://images.openai.com/static-rsc-4/WvWaaQ1i0sqEYk74qRmMJpJJCl61i4B9MljpQmG3iCevR89IwkAR5MXRDjdzKidVhtxEN72eNSEd6anqDwCAH_SdcgFlNcfjwLllnnYOoTatp12QMwB5q6vV6ItaLd-zjQQMMrmxdR77AlB4AzmN91rPG_LMgO4M4otPMUTfIuRcpGWcXm6zN0Lhf8GjL4m?purpose=fullsize"
    ),
    (
        "𝓠𝓾𝓲𝔃á 𝓪𝓱𝓸𝓻𝓪 𝓽𝓮 𝓹𝓻𝓮𝓰𝓾𝓷𝓽𝓮𝓼 𝓺𝓾é 𝓱𝓪𝓬𝓮𝓼 𝓽ú 𝓮𝓷 𝓶𝓮𝓭𝓲𝓸 𝓭𝓮 𝓽𝓸𝓭𝓪 𝓮𝓼𝓽𝓪 𝓱𝓲𝓼𝓽𝓸𝓻𝓲𝓪.\n\n"
        "La respuesta es sencilla, viajero.\n\n"
        "Tu llegada también forma parte de este universo.\n\n"
        "Al entrar, recibes una pequeña manifestación de Eclipse y la oportunidad de construir tu propio recorrido. Puedes reunir fragmentos, conocer criaturas astrales, descubrir reliquias y conservar tus hallazgos.\n\n"
        "Pero recuerda algo: aquí no todo se trata de acumular tesoros.\n\n"
        "Hay historias escondidas detrás de cada objeto, secretos esperando ser descubiertos y dimensiones que todavía no han vuelto a abrir sus puertas.\n\n"
        "Porque aunque Eclipse haya perdido sus recuerdos, su historia continúa escribiéndose.\n\n"
        "Y existe una pregunta que ni siquiera los antiguos registros han podido responder:\n\n"
        "<b>¿𝓠𝓾é 𝓯𝓾𝓮 𝓻𝓮𝓪𝓵𝓶𝓮𝓷𝓽𝓮 𝓵𝓸 𝓺𝓾𝓮 𝓹𝓻𝓸𝓿𝓸𝓬ó 𝓵𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪?</b>\n\n"
        "Tal vez algún día lo descubramos.\n\n"
        "Hasta entonces, disfruta tu estancia, conoce a sus habitantes y no olvides visitar a Doña Lupe. Seguramente tendrá algo que ofrecerte... aunque nunca se sabe si será un buen negocio.",
        "https://images.openai.com/static-rsc-4/rjoR3jd70osl0yA842u9N8df3bwh9oQIfskOFddn2KueY07-FXdNZAGC0mjZi7k8DfPxbPaHQ-SDzOFBsD2TGP8JL7XExmBDcwsXf4VV6EqWyablt2K4zMwQBfmT9VL0w29qAuoXbojiieQrGoa1oIVGspkECl05Ts712Cp8lBc8G2h88alYLnL-93NlTlPQ?purpose=fullsize"
    ),
    (
        "<b>𝓕𝓘𝓝 𝓓𝓔𝓛 𝓟𝓡Ó𝓛𝓞𝓖𝓞</b>\n\n"
        "«𝓐𝓵𝓰𝓾𝓷𝓸𝓼 𝓾𝓷𝓲𝓿𝓮𝓻𝓼𝓸𝓼 𝓷𝓪𝓬𝓮𝓷 𝓭𝓮 𝓾𝓷𝓪 𝓮𝓼𝓽𝓻𝓮𝓵𝓵𝓪. 𝓞𝓽𝓻𝓸𝓼, 𝓭𝓮 𝓾𝓷 𝓮𝓷𝓬𝓾𝓮𝓷𝓽𝓻𝓸. 𝓨 𝓱𝓪𝔂 𝓱𝓲𝓼𝓽𝓸𝓻𝓲𝓪𝓼 𝓺𝓾𝓮 𝓬𝓸𝓶𝓲𝓮𝓷𝔃𝓪𝓷 𝓬𝓾𝓪𝓷𝓭𝓸 𝓪𝓵𝓰𝓾𝓲𝓮𝓷 𝓭𝓮𝓬𝓲𝓭𝓮 𝓷𝓸 𝓸𝓵𝓿𝓲𝓭𝓪𝓻».\n\n"
        "<b>𝓤𝓝𝓘𝓥𝓔𝓡𝓢𝓞 𝓔𝓒𝓛𝓘𝓟𝓢𝓔</b>\n"
        "𝓐𝓡𝓒𝓗𝓘𝓥𝓤𝓜 𝓐𝓢𝓣𝓡𝓐𝓛𝓘𝓢 · 𝓡𝓔𝓖𝓘𝓢𝓣𝓡𝓞 𝓓𝓔 𝓞𝓡𝓘𝓖𝓔𝓝\n\n"
        "✨ 𝓨𝓪 𝓭𝓮𝓼𝓫𝓵𝓸𝓺𝓾𝓮𝓪𝓼𝓽𝓮 𝓮𝓵 𝓜𝓾𝓼𝓮𝓸. 𝓐𝓱𝓸𝓻𝓪 𝓹𝓾𝓮𝓭𝓮𝓼 𝓮𝔁𝓹𝓵𝓸𝓻𝓪𝓻 𝓵𝓪𝓼 𝓼𝓪𝓵𝓪𝓼.",
        None
    ),
]

# ---------- SALAS - LETRA MISTERIOSA ----------

SALAS = {
    "sala1": (
        "🌑 𝓢𝓪𝓵𝓪 1 - 𝓛𝓸𝓼 𝓐𝓼𝓽𝓻𝓪𝓵𝓮𝓼",
        "𝓛𝓸𝓼 𝓐𝓼𝓽𝓻𝓪𝓵𝓮𝓼 𝓼𝓸𝓷 𝓵𝓸𝓼 𝓹𝓻𝓲𝓶𝓮𝓻𝓸𝓼 𝓱𝓪𝓫𝓲𝓽𝓪𝓷𝓽𝓮𝓼. 𝓝𝓸 𝓼𝓸𝓷 𝓱𝓾𝓶𝓪𝓷𝓸𝓼 𝓷𝓲 𝓪𝓷𝓲𝓶𝓪𝓵𝓮𝓼, 𝓼𝓸𝓷 𝓵𝓸𝓼 𝓭𝓸𝓼.\n\n"
        "🐱 𝓕𝓮𝓵𝓲𝓷𝓸𝓼: 𝓬𝓪𝓶𝓲𝓷𝓪𝓷 𝓮𝓷𝓽𝓻𝓮 𝓼𝓸𝓶𝓫𝓻𝓪𝓼.\n"
        "🦉 𝓑ú𝓱𝓸𝓼: 𝓮𝓷𝓬𝓾𝓮𝓷𝓽𝓻𝓪𝓷 𝓬𝓪𝓶𝓲𝓷𝓸𝓼 𝓸𝓬𝓾𝓵𝓽𝓸𝓼 𝓮𝓷𝓽𝓻𝓮 𝓮𝓼𝓽𝓻𝓮𝓵𝓵𝓪𝓼.\n"
        "🐉 𝓓𝓻𝓪𝓰𝓸𝓷𝓮𝓼: 𝓹𝓻𝓸𝓽𝓮𝓰𝓮𝓷 𝓵𝓪𝓼 𝓯𝓾𝓮𝓷𝓽𝓮𝓼 𝓭𝓮 𝓮𝓷𝓮𝓻𝓰í𝓪.\n\n"
        "𝓒𝓾𝓪𝓷𝓭𝓸 𝓬𝓸𝓶𝓹𝓻𝓪𝓼 𝓾𝓷𝓪 𝓶𝓪𝓼𝓬𝓸𝓽𝓪 𝓮𝓷 𝓮𝓵 𝓒𝓱𝓪𝓷𝓰𝓪𝓻𝓻𝓸, 𝓮𝓷 𝓻𝓮𝓪𝓵𝓲𝓭𝓪𝓭 𝓮𝓼𝓽á𝓼 𝓻𝓮𝓾𝓷𝓲𝓮𝓷𝓭𝓸 𝓪 𝓾𝓷 𝓐𝓼𝓽𝓻𝓪𝓵 𝓬𝓸𝓷 𝓔𝓬𝓵𝓲𝓹𝓼𝓮."
    ),
    "sala2": (
        "💥 𝓢𝓪𝓵𝓪 2 - 𝓛𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪",
        "𝓝𝓪𝓭𝓲𝓮 𝓼𝓪𝓫𝓮 𝓺𝓾é 𝓵𝓪 𝓹𝓻𝓸𝓿𝓸𝓬ó.\n\n"
        "𝓤𝓷𝓪 𝓯𝓾𝓮𝓻𝔃𝓪 𝓭𝓮𝓼𝓬𝓸𝓷𝓸𝓬𝓲𝓭𝓪 𝓻𝓸𝓶𝓹𝓲ó 𝓮𝓵 𝓮𝓺𝓾𝓲𝓵𝓲𝓫𝓻𝓲𝓸. 𝓛𝓸𝓼 𝓯𝓲𝓻𝓶𝓪𝓶𝓮𝓷𝓽𝓸𝓼 𝓼𝓮 𝓼𝓮𝓹𝓪𝓻𝓪𝓻𝓸𝓷 𝔂 𝓵𝓪 𝓮𝓼𝓮𝓷𝓬𝓲𝓪 𝓭𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓼𝓮 𝓱𝓲𝔃𝓸 𝓹𝓮𝓭𝓪𝓬𝓲𝓽𝓸𝓼.\n\n"
        "𝓒𝓪𝓭𝓪 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸 ⭐ 𝓺𝓾𝓮 𝓬𝓸𝓶𝓹𝓻𝓪𝓼 𝓮𝓼 𝓾𝓷 𝓹𝓮𝓭𝓪𝓬𝓲𝓽𝓸 𝓭𝓮 𝓼𝓾 𝓶𝓮𝓶𝓸𝓻𝓲𝓪. 𝓟𝓸𝓻 𝓮𝓼𝓸 𝓿𝓪𝓵𝓮𝓷 𝓽𝓪𝓷𝓽𝓸."
    ),
    "sala3": (
        "🩸 𝓢𝓪𝓵𝓪 3 - 𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮",
        "𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮 𝓻𝓮𝓬𝓸𝓻𝓻í𝓪 𝓭𝓲𝓶𝓮𝓷𝓼𝓲𝓸𝓷𝓮𝓼 𝓬𝓸𝓵𝓮𝓬𝓬𝓲𝓸𝓷𝓪𝓷𝓭𝓸 𝓸𝓫𝓳𝓮𝓽𝓸𝓼 𝓪𝓷𝓽𝓲𝓰𝓾𝓸𝓼.\n\n"
        "𝓔𝓷𝓬𝓸𝓷𝓽𝓻ó 𝓪 𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓬𝓱𝓲𝓺𝓾𝓲𝓽𝓸, 𝓼𝓲𝓷 𝓶𝓮𝓶𝓸𝓻𝓲𝓪, 𝔂 𝓵𝓮 𝓭𝓲𝓸 𝓬𝓪𝓯é 𝓭𝓮 𝓸𝓵𝓵𝓪, 𝓽𝓪𝓶𝓪𝓵𝓮𝓼 𝔂 𝓾𝓷 𝓱𝓸𝓰𝓪𝓻.\n\n"
        "𝓟𝓸𝓻 𝓮𝓼𝓸 𝓼𝓾 𝓒𝓱𝓪𝓷𝓰𝓪𝓻𝓻𝓸 𝓷𝓸 𝓮𝓼 𝓾𝓷𝓪 𝓽𝓲𝓮𝓷𝓭𝓪 𝓷𝓸𝓻𝓶𝓪𝓵, 𝓮𝓼 𝓮𝓵 𝓻𝓮𝓯𝓾𝓰𝓲𝓸 𝓭𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮."
    ),
    "sala4": (
        "🏛️ 𝓢𝓪𝓵𝓪 4 - 𝓔𝓵 𝓒𝓱𝓪𝓷𝓰𝓪𝓻𝓻𝓸, 𝓔𝓵 𝓑𝓪𝓷𝓬𝓸 𝔂 𝓔𝓵 𝓜𝓾𝓼𝓮𝓸",
        "🛍️ 𝓒𝓱𝓪𝓷𝓰𝓪𝓻𝓻𝓸: 𝓓𝓸𝓷𝓭𝓮 𝓵𝓵𝓮𝓰𝓪𝓷 𝓵𝓸𝓼 𝓸𝓫𝓳𝓮𝓽𝓸𝓼 𝓺𝓾𝓮 𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮 𝓮𝓷𝓬𝓸𝓷𝓽𝓻ó.\n"
        "🏛️ 𝓑𝓪𝓷𝓬𝓸: 𝓟𝓪𝓻𝓪 𝓺𝓾𝓮 𝓽𝓾𝓼 𝓻𝓲𝓺𝓾𝓮𝔃𝓪𝓼 𝓷𝓸 𝓼𝓮 𝓹𝓲𝓮𝓻𝓭𝓪𝓷 𝓬𝓸𝓶𝓸 𝓼𝓮 𝓹𝓮𝓻𝓭𝓲ó 𝓔𝓬𝓵𝓲𝓹𝓼𝓮.\n"
        "🌌 𝓜𝓾𝓼𝓮𝓸: 𝓟𝓪𝓻𝓪 𝓺𝓾𝓮 𝓷𝓲𝓷𝓰𝓾𝓷𝓪 𝓱𝓲𝓼𝓽𝓸𝓻𝓲𝓪 𝓼𝓮 𝓿𝓾𝓮𝓵𝓿𝓪 𝓪 𝓹𝓮𝓻𝓭𝓮𝓻."
    ),
    "sala5": (
        "❓ 𝓢𝓪𝓵𝓪 5 - 𝓔𝓵 𝓜𝓲𝓼𝓽𝓮𝓻𝓲𝓸 𝓕𝓲𝓷𝓪𝓵",
        "¿𝓠𝓾é 𝓹𝓻𝓸𝓿𝓸𝓬ó 𝓵𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪?\n\n"
        "𝓝𝓲 𝓵𝓸𝓼 𝓻𝓮𝓰𝓲𝓼𝓽𝓻𝓸𝓼 𝓵𝓸 𝓼𝓪𝓫𝓮𝓷.\n\n"
        "𝓓𝓲𝓬𝓮𝓷 𝓺𝓾𝓮 𝓬𝓾𝓪𝓷𝓭𝓸 𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓻𝓮𝓬𝓾𝓮𝓻𝓭𝓮 𝓽𝓸𝓭𝓸, 𝓬𝓾𝓪𝓷𝓭𝓸 𝓳𝓾𝓷𝓽𝓮𝓼 100 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸𝓼, é𝓵 𝓶𝓲𝓼𝓶𝓸 𝓽𝓮 𝓵𝓸 𝓭𝓲𝓻á...\n\n"
        "𝓢𝓲𝓰𝓾𝓮 𝓳𝓾𝓷𝓽𝓪𝓷𝓭𝓸 𝓯𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸𝓼, 𝓿𝓲𝓪𝓳𝓮𝓻𝓸."
    ),
}

# ---------- ARCHIVO PERDIDO - LETRA MISTERIOSA ----------

ARCHIVO_PERDIDO = {
    "verdalia": (
        "🌿 𝓥𝓮𝓻𝓭𝓪𝓵𝓲𝓪 - 𝓔𝓵 𝓣𝓮𝓻𝓻𝓲𝓽𝓸𝓻𝓲𝓸 𝓒𝓾𝓫𝓲𝓮𝓻𝓽𝓸",
        "𝓜𝓲𝓮𝓷𝓽𝓻𝓪𝓼 𝓸𝓻𝓰𝓪𝓷𝓲𝔃𝓪𝓫𝓪 𝓵𝓸𝓼 𝓪𝓷𝓽𝓲𝓰𝓾𝓸𝓼 𝓻𝓮𝓰𝓲𝓼𝓽𝓻𝓸𝓼, 𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮 𝓮𝓷𝓬𝓸𝓷𝓽𝓻ó 𝓾𝓷𝓪 𝓻𝓮𝓯𝓮𝓻𝓮𝓷𝓬𝓲𝓪 𝓪 𝓥𝓮𝓻𝓭𝓪𝓵𝓲𝓪.\n\n"
        "𝓤𝓷 𝓽𝓮𝓻𝓻𝓲𝓽𝓸𝓻𝓲𝓸 𝓭𝓸𝓷𝓭𝓮 𝓵𝓪 𝓷𝓪𝓽𝓾𝓻𝓪𝓵𝓮𝔃𝓪 𝓬𝓾𝓫𝓻𝓲ó 𝓵𝓸𝓼 𝓿𝓮𝓼𝓽𝓲𝓰𝓲𝓸𝓼 𝓭𝓮 𝓾𝓷𝓪 𝓬𝓲𝓿𝓲𝓵𝓲𝔃𝓪𝓬𝓲ó𝓷 𝓪𝓼𝓽𝓻𝓪𝓵.\n\n"
        "𝓔𝓷𝓽𝓻𝓮 𝓻𝓪í𝓬𝓮𝓼 𝔂 𝓶𝓾𝓼𝓰𝓸 𝓱𝓪𝓫í𝓪 𝓾𝓷 𝓻𝓮𝓰𝓲𝓼𝓽𝓻𝓸 𝓺𝓾𝓮 𝓭𝓮𝓬í𝓪:\n\n"
        "<i>\"𝓥𝓮𝓻𝓭𝓪𝓵𝓲𝓪 𝓷𝓸 𝓼𝓮 𝓹𝓮𝓻𝓭𝓲ó. 𝓥𝓮𝓻𝓭𝓪𝓵𝓲𝓪 𝓼𝓮 𝓮𝓼𝓬𝓸𝓷𝓭𝓲ó.\"</i>\n\n"
        "𝓝𝓪𝓭𝓲𝓮 𝓼𝓪𝓫𝓮 𝓭𝓮 𝓺𝓾é 𝓼𝓮 𝓮𝓼𝓬𝓸𝓷𝓭í𝓪.\n\n"
        "🌿 𝓛𝓪𝓼 𝓱𝓸𝓳𝓪𝓼 𝓼𝓾𝓼𝓾𝓻𝓻𝓪𝓷 𝓾𝓷 𝓷𝓸𝓶𝓫𝓻𝓮 𝓺𝓾𝓮 𝓷𝓸 𝓮𝓼 𝓔𝓬𝓵𝓲𝓹𝓼𝓮...",
        "🔮 𝓝𝓮𝓬𝓮𝓼𝓲𝓽𝓪𝓼: 📖 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮𝓵 𝓬𝓸𝓷𝓸𝓬𝓲𝓶𝓲𝓮𝓷𝓽𝓸\n🎁 𝓐𝓵 𝓮𝔁𝓹𝓵𝓸𝓻𝓪𝓻: ⭐ +1 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸 + 🌿 𝓗𝓸𝓳𝓪 𝓐𝓼𝓽𝓻𝓪𝓵"
    ),
    "sumergida": (
        "🌊 𝓛𝓪 𝓒𝓲𝓾𝓭𝓪𝓭 𝓢𝓾𝓶𝓮𝓻𝓰𝓲𝓭𝓪",
        "𝓤𝓷 𝓶𝓾𝓷𝓭𝓸 𝓺𝓾𝓮 𝓺𝓾𝓮𝓭ó 𝓸𝓬𝓾𝓵𝓽𝓸 𝓫𝓪𝓳𝓸 𝓪𝓰𝓾𝓪𝓼 𝓭𝓮 𝓸𝓻𝓲𝓰𝓮𝓷 𝓭𝓮𝓼𝓬𝓸𝓷𝓸𝓬𝓲𝓭𝓸.\n\n"
        "𝓑𝓪𝓳𝓸 𝓮𝓵 𝓪𝓰𝓾𝓪 𝓱𝓪𝔂 𝓾𝓷𝓪 𝓬𝓲𝓾𝓭𝓪𝓭 𝓺𝓾𝓮 𝓼𝓲𝓰𝓾𝓮 𝓮𝓷𝓬𝓮𝓷𝓭𝓲𝓭𝓪.\n\n"
        "𝓔𝓷 𝓾𝓷 𝓶𝓾𝓻𝓪𝓵 𝓫𝓸𝓻𝓻𝓪𝓭𝓸 𝓼𝓮 𝓵𝓮𝓮:\n\n"
        "<i>\"𝓒𝓾𝓪𝓷𝓭𝓸 𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓵𝓵𝓸𝓻ó, 𝓮𝓵 𝓶𝓪𝓻 𝓼𝓾𝓫𝓲ó 𝓹𝓪𝓻𝓪 𝓰𝓾𝓪𝓻𝓭𝓪𝓻 𝓵𝓸 𝓺𝓾𝓮 𝓷𝓸 𝓭𝓮𝓫í𝓪 𝓿𝓮𝓻𝓼𝓮.\"</i>\n\n"
        "¿𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓵𝓵𝓸𝓻ó? ¿𝓞 𝓪𝓵𝓰𝓾𝓲𝓮𝓷 𝓵𝓪 𝓱𝓲𝔃𝓸 𝓵𝓵𝓸𝓻𝓪𝓻?\n\n"
        "𝓛𝓪 𝓬𝓲𝓾𝓭𝓪𝓭 𝓷𝓸 𝓽𝓮 𝓵𝓸 𝓿𝓪 𝓪 𝓭𝓮𝓬𝓲𝓻 𝓽𝓸𝓭𝓪𝓿í𝓪.",
        "🔮 𝓝𝓮𝓬𝓮𝓼𝓲𝓽𝓪𝓼: 🌙 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮 𝓵𝓪 𝓶𝓮𝓶𝓸𝓻𝓲𝓪\n🎁 𝓐𝓵 𝓮𝔁𝓹𝓵𝓸𝓻𝓪𝓻: ⭐ +1 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸 + 🐚 𝓒𝓪𝓻𝓪𝓬𝓸𝓵𝓪 𝓐𝓼𝓽𝓻𝓪𝓵"
    ),
    "biblioteca": (
        "📚 𝓛𝓪 𝓑𝓲𝓫𝓵𝓲𝓸𝓽𝓮𝓬𝓪 𝓐𝓷𝓽𝓲𝓰𝓾𝓪",
        "𝓤𝓷 𝓪𝓻𝓬𝓱𝓲𝓿𝓸 𝓺𝓾𝓮 𝓬𝓸𝓷𝓼𝓮𝓻𝓿𝓪 𝓬𝓸𝓷𝓸𝓬𝓲𝓶𝓲𝓮𝓷𝓽𝓸𝓼 𝓪𝓷𝓽𝓮𝓻𝓲𝓸𝓻𝓮𝓼 𝓪 𝓵𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪.\n\n"
        "𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮 𝓪𝓫𝓻𝓲ó 𝓾𝓷 𝓵𝓲𝓫𝓻𝓸. 𝓛𝓪 𝓹𝓻𝓲𝓶𝓮𝓻𝓪 𝓹á𝓰𝓲𝓷𝓪 𝓮𝓼𝓽𝓪𝓫𝓪 𝓮𝓷 𝓫𝓵𝓪𝓷𝓬𝓸. 𝓛𝓪 𝓼𝓮𝓰𝓾𝓷𝓭𝓪 𝓽𝓪𝓶𝓫𝓲é𝓷. 𝓛𝓪 𝓽𝓮𝓻𝓬𝓮𝓻𝓪 𝓭𝓮𝓬í𝓪:\n\n"
        "<i>\"𝓢𝓲 𝓮𝓼𝓽á𝓼 𝓵𝓮𝔂𝓮𝓷𝓭𝓸 𝓮𝓼𝓽𝓸, 𝓮𝓼 𝓹𝓸𝓻𝓺𝓾𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝔂𝓪 𝓷𝓸 𝓻𝓮𝓬𝓾𝓮𝓻𝓭𝓪. 𝓝𝓸 𝓵𝓮 𝓭𝓲𝓰𝓪𝓼 𝓽𝓸𝓭𝓸 𝓭𝓮 𝓰𝓸𝓵𝓹𝓮.\"</i>\n\n"
        "¿𝓠𝓾𝓲é𝓷 𝓮𝓼𝓬𝓻𝓲𝓫𝓲ó 𝓮𝓼𝓸? ¿𝓠𝓾𝓲é𝓷 𝓼𝓪𝓫í𝓪 𝓺𝓾𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓲𝓫𝓪 𝓪 𝓸𝓵𝓿𝓲𝓭𝓪𝓻?",
        "🔮 𝓝𝓮𝓬𝓮𝓼𝓲𝓽𝓪𝓼: 📖 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮𝓵 𝓬𝓸𝓷𝓸𝓬𝓲𝓶𝓲𝓮𝓷𝓽𝓸\n🎁 𝓐𝓵 𝓮𝔁𝓹𝓵𝓸𝓻𝓪𝓻: ⭐ +1 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸 + 📖 𝓟á𝓰𝓲𝓷𝓪 𝓐𝓷𝓽𝓲𝓰𝓾𝓪"
    ),
    "santuario": (
        "🌑 𝓔𝓵 𝓢𝓪𝓷𝓽𝓾𝓪𝓻𝓲𝓸 𝓭𝓮 𝓵𝓪𝓼 𝓢𝓸𝓶𝓫𝓻𝓪𝓼",
        "𝓤𝓷 𝓵𝓾𝓰𝓪𝓻 𝓻𝓮𝓵𝓪𝓬𝓲𝓸𝓷𝓪𝓭𝓸 𝓬𝓸𝓷 𝓵𝓪 𝓹𝓮𝓷𝓾𝓶𝓫𝓻𝓪, 𝓾𝓷𝓪 𝓭𝓮 𝓵𝓪𝓼 𝓯𝓾𝓮𝓻𝔃𝓪𝓼 𝓸𝓻𝓲𝓰𝓲𝓷𝓪𝓵𝓮𝓼.\n\n"
        "𝓝𝓸 𝓮𝓼 𝓶𝓪𝓵𝓪. 𝓝𝓸 𝓮𝓼 𝓫𝓾𝓮𝓷𝓪. 𝓢𝓸𝓵𝓸 𝓮𝓼 𝓼𝓸𝓶𝓫𝓻𝓪.\n\n"
        "𝓔𝓷 𝓵𝓪 𝓹𝓪𝓻𝓮𝓭 𝓱𝓪𝔂 𝓾𝓷𝓪 𝓼𝓸𝓶𝓫𝓻𝓪 𝓺𝓾𝓮 𝓷𝓸 𝓮𝓼 𝓽𝓾𝔂𝓪. 𝓣𝓮 𝓶𝓲𝓻𝓪 𝔂 𝓼𝓾𝓼𝓾𝓻𝓻𝓪:\n\n"
        "<i>\"𝓛𝓪 𝓡𝓾𝓹𝓽𝓾𝓻𝓪 𝓷𝓸 𝓯𝓾𝓮 𝓾𝓷 𝓪𝓬𝓬𝓲𝓭𝓮𝓷𝓽𝓮. 𝓕𝓾𝓮 𝓾𝓷𝓪 𝓭𝓮𝓬𝓲𝓼𝓲ó𝓷.\"</i>\n\n"
        "𝓛𝓪 𝓼𝓸𝓶𝓫𝓻𝓪 𝓭𝓮𝓼𝓪𝓹𝓪𝓻𝓮𝓬𝓮 𝓪𝓷𝓽𝓮𝓼 𝓭𝓮 𝓺𝓾𝓮 𝓹𝓾𝓮𝓭𝓪𝓼 𝓹𝓻𝓮𝓰𝓾𝓷𝓽𝓪𝓻 𝓺𝓾𝓲é𝓷 𝓭𝓮𝓬𝓲𝓭𝓲ó.",
        "🔮 𝓝𝓮𝓬𝓮𝓼𝓲𝓽𝓪𝓼: 💎 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮 𝓵𝓪 𝓹𝓪𝓬𝓲𝓮𝓷𝓬𝓲𝓪\n🎁 𝓐𝓵 𝓮𝔁𝓹𝓵𝓸𝓻𝓪𝓻: ⭐ +1 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸 + 🌑 𝓟𝓵𝓾𝓶𝓪 𝓭𝓮 𝓢𝓸𝓶𝓫𝓻𝓪"
    ),
    "palacio": (
        "👑 𝓔𝓵 𝓟𝓪𝓵𝓪𝓬𝓲𝓸 𝓓𝓸𝓻𝓪𝓭𝓸",
        "𝓤𝓷𝓪 𝓬𝓸𝓷𝓼𝓽𝓻𝓾𝓬𝓬𝓲ó𝓷 𝓺𝓾𝓮 𝓹𝓸𝓭𝓻í𝓪 𝓰𝓾𝓪𝓻𝓭𝓪𝓻 𝓹𝓲𝓼𝓽𝓪𝓼 𝓼𝓸𝓫𝓻𝓮 𝓮𝓵 𝓸𝓻𝓲𝓰𝓮𝓷 𝓭𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮.\n\n"
        "𝓞𝓻𝓸 𝓹𝓸𝓻 𝓽𝓸𝓭𝓸𝓼 𝓵𝓪𝓭𝓸𝓼. 𝓓𝓮𝓶𝓪𝓼𝓲𝓪𝓭𝓸 𝓸𝓻𝓸 𝓹𝓪𝓻𝓪 𝓼𝓮𝓻 𝓿𝓮𝓻𝓭𝓪𝓭.\n\n"
        "𝓔𝓷 𝓮𝓵 𝓽𝓻𝓸𝓷𝓸 𝓱𝓪𝔂 𝓾𝓷 𝓵𝓾𝓰𝓪𝓻 𝓿𝓪𝓬í𝓸, 𝓬𝓸𝓷 𝓯𝓸𝓻𝓶𝓪 𝓭𝓮 𝓔𝓬𝓵𝓲𝓹𝓼𝓮.\n\n"
        "𝓨 𝓮𝓷 𝓮𝓵 𝓹𝓲𝓼𝓸, 𝓬𝓸𝓷 𝓵𝓮𝓽𝓻𝓪𝓼 𝓹𝓮𝓺𝓾𝓮ñ𝓲𝓽𝓪𝓼, 𝓬𝓪𝓼𝓲 𝓫𝓸𝓻𝓻𝓪𝓭𝓪𝓼:\n\n"
        "<i>\"𝓔𝓬𝓵𝓲𝓹𝓼𝓮 𝓷𝓸 𝓹𝓮𝓻𝓭𝓲ó 𝓼𝓾 𝓮𝓼𝓮𝓷𝓬𝓲𝓪. 𝓐𝓵𝓰𝓾𝓲𝓮𝓷 𝓵𝓪 𝓰𝓾𝓪𝓻𝓭ó 𝓹𝓪𝓻𝓪 𝓹𝓻𝓸𝓽𝓮𝓰𝓮𝓻𝓵𝓪. 𝓑ú𝓼𝓬𝓪𝓵𝓪 𝓮𝓷 𝓵𝓸𝓼 𝓸𝓽𝓻𝓸𝓼 𝓵𝓾𝓰𝓪𝓻𝓮𝓼.\"</i>\n\n"
        "𝓔𝓼𝓽𝓮 𝓮𝓼 𝓮𝓵 ú𝓵𝓽𝓲𝓶𝓸 𝓹𝓮𝓭𝓪𝓬𝓲𝓽𝓸 𝓹𝓸𝓻 𝓪𝓱𝓸𝓻𝓪. 𝓛𝓸 𝓭𝓮𝓶á𝓼... 𝓽𝓸𝓭𝓪𝓿í𝓪 𝓷𝓸 𝓼𝓮 𝓹𝓾𝓮𝓭𝓮 𝓬𝓸𝓷𝓽𝓪𝓻. 🌙",
        "🔮 𝓝𝓮𝓬𝓮𝓼𝓲𝓽𝓪𝓼: 💎 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮 𝓵𝓪 𝓹𝓪𝓬𝓲𝓮𝓷𝓬𝓲𝓪 + 🌙 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮 𝓵𝓪 𝓶𝓮𝓶𝓸𝓻𝓲𝓪\n🎁 𝓐𝓵 𝓮𝔁𝓹𝓵𝓸𝓻𝓪𝓻: ⭐ +2 𝓕𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓸𝓼 + 👑 𝓛𝓵𝓪𝓿𝓮 𝓓𝓸𝓻𝓪𝓭𝓪"
    ),
}

OBJETOS_ARCHIVO = {
    "📖 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮𝓵 𝓬𝓸𝓷𝓸𝓬𝓲𝓶𝓲𝓮𝓷𝓽𝓸": "𝓟𝓮𝓻𝓶𝓲𝓽𝓮 𝓬𝓸𝓶𝓹𝓻𝓮𝓷𝓭𝓮𝓻 𝓵𝓸𝓼 𝓻𝓮𝓰𝓲𝓼𝓽𝓻𝓸𝓼 𝓪𝓷𝓽𝓲𝓰𝓾𝓸𝓼.",
    "🌙 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮 𝓵𝓪 𝓶𝓮𝓶𝓸𝓻𝓲𝓪": "𝓡𝓮𝓬𝓾𝓹𝓮𝓻𝓪 𝓻𝓮𝓬𝓾𝓮𝓻𝓭𝓸𝓼 𝓯𝓻𝓪𝓰𝓶𝓮𝓷𝓽𝓪𝓭𝓸𝓼.",
    "💎 𝓢𝓮𝓵𝓵𝓸 𝓭𝓮 𝓵𝓪 𝓹𝓪𝓬𝓲𝓮𝓷𝓬𝓲𝓪": "𝓢𝓾𝓹𝓮𝓻𝓪 𝓵𝓪𝓼 𝓹𝓻𝓾𝓮𝓫𝓪𝓼 𝓭𝓮 𝓵𝓪𝓼 𝓪𝓷𝓽𝓲𝓰𝓾𝓪𝓼 𝓭𝓲𝓶𝓮𝓷𝓼𝓲𝓸𝓷𝓮𝓼.",
    "🌟 𝓒á𝓶𝓪𝓻𝓪": "𝓡𝓮𝓰𝓲𝓼𝓽𝓻𝓪 𝓭𝓮𝓼𝓬𝓾𝓫𝓻𝓲𝓶𝓲𝓮𝓷𝓽𝓸𝓼 𝓮𝔁𝓽𝓻𝓪𝓸𝓻𝓭𝓲𝓷𝓪𝓻𝓲𝓸𝓼.",
    "🐈 𝓖𝓪𝓽𝓲𝓽𝓸": "𝓤𝓷𝓪 𝓬𝓻𝓲𝓪𝓽𝓾𝓻𝓪 𝓪𝓼𝓽𝓻𝓪𝓵 𝓮𝓷𝓬𝓸𝓷𝓽𝓻𝓪𝓭𝓪 𝓭𝓾𝓻𝓪𝓷𝓽𝓮 𝓵𝓪 𝓮𝔁𝓹𝓮𝓭𝓲𝓬𝓲ó𝓷.",
    "👤 𝓖𝓾𝓪𝓻𝓭𝓲á𝓷": "𝓟𝓻𝓸𝓽𝓮𝓬𝓽𝓸𝓻 𝓭𝓮 𝓾𝓷𝓸 𝓭𝓮 𝓵𝓸𝓼 𝓼𝓮𝓬𝓻𝓮𝓽𝓸𝓼 𝓭𝓮𝓵 𝓹𝓪𝓼𝓪𝓭𝓸.",
    "🎉 𝓣𝓮𝓼𝓸𝓻𝓸": "𝓤𝓷𝓪 𝓻𝓮𝓵𝓲𝓺𝓾𝓲𝓪 𝓬𝓾𝔂𝓸 𝓸𝓻𝓲𝓰𝓮𝓷 𝓽𝓸𝓭𝓪𝓿í𝓪 𝓼𝓮 𝓭𝓮𝓼𝓬𝓸𝓷𝓸𝓬𝓮.",
}

# ---------- TECLADOS - LETRA MISTERIOSA ----------

def menu_museo():
    kb = [
        [InlineKeyboardButton("📖 𝓛𝓮𝓮𝓻 𝓟𝓻ó𝓵𝓸𝓰𝓸 - 𝓔𝓵 𝓞𝓻𝓲𝓰𝓮𝓷", callback_data="museo_prologo_0")],
        [InlineKeyboardButton("🌑 𝓢𝓪𝓵𝓪 1 - 𝓛𝓸𝓼 𝓐𝓼𝓽𝓻𝓪𝓵𝓮𝓼", callback_data="museo_sala_sala1")],
        [InlineKeyboardButton("💥 𝓢𝓪𝓵𝓪 2 - 𝓛𝓪 𝓖𝓻𝓪𝓷 𝓡𝓾𝓹𝓽𝓾𝓻𝓪", callback_data="museo_sala_sala2")],
        [InlineKeyboardButton("🩸 𝓢𝓪𝓵𝓪 3 - 𝓓𝓸ñ𝓪 𝓛𝓾𝓹𝓮", callback_data="museo_sala_sala3")],
        [InlineKeyboardButton("🏛️ 𝓢𝓪𝓵𝓪 4 - 𝓒𝓱𝓪𝓷𝓰𝓪𝓻𝓻𝓸, 𝓑𝓪𝓷𝓬𝓸 𝔂 𝓜𝓾𝓼𝓮𝓸", callback_data="museo_sala_sala4")],
        [InlineKeyboardButton("❓ 𝓢𝓪𝓵𝓪 5 - 𝓔𝓵 𝓜𝓲𝓼𝓽𝓮𝓻𝓲𝓸 𝓕𝓲𝓷𝓪𝓵", callback_data="museo_sala_sala5")],
        [InlineKeyboardButton("📂 🌌 𝓐𝓻𝓬𝓱𝓲𝓿𝓸 𝓟𝓮𝓻𝓭𝓲𝓭𝓸 - 𝓝𝓤𝓔𝓥𝓞", callback_data="museo_archivo")],
        [InlineKeyboardButton("⬅️ 𝓥𝓸𝓵𝓿𝓮𝓻 𝓪𝓵 𝓘𝓷𝓲𝓬𝓲𝓸", callback_data="volver")],
    ]
    return InlineKeyboardMarkup(kb)

def teclado_prologo(i):
    botones = []
    if i > 0:
        botones.append(InlineKeyboardButton("⬅️ 𝓐𝓷𝓽𝓮𝓻𝓲𝓸𝓻", callback_data=f"museo_prologo_{i-1}"))
    if i < len(PROLOGO) - 1:
        botones.append(InlineKeyboardButton("𝓢𝓲𝓰𝓾𝓲𝓮𝓷𝓽𝓮 ➡️", callback_data=f"museo_prologo_{i+1}"))
    else:
        botones.append(InlineKeyboardButton("🏛️ 𝓘𝓻 𝓪𝓵 𝓜𝓾𝓼𝓮𝓸", callback_data="museo_menu"))
    return InlineKeyboardMarkup([botones, [InlineKeyboardButton("⬅️ 𝓢𝓪𝓵𝓲𝓻 𝓭𝓮𝓵 𝓒𝓾𝓮𝓷𝓽𝓸", callback_data="museo_menu")]])

def teclado_sala():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ 𝓥𝓸𝓵𝓿𝓮𝓻 𝓪𝓵 𝓜𝓾𝓼𝓮𝓸", callback_data="museo_menu")]])

def menu_archivo():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🌿 𝓥𝓮𝓻𝓭𝓪𝓵𝓲𝓪", callback_data="archivo_verdalia")],
        [InlineKeyboardButton("🌊 𝓒𝓲𝓾𝓭𝓪𝓭 𝓢𝓾𝓶𝓮𝓻𝓰𝓲𝓭𝓪", callback_data="archivo_sumergida")],
        [InlineKeyboardButton("📚 𝓑𝓲𝓫𝓵𝓲𝓸𝓽𝓮𝓬𝓪 𝓐𝓷𝓽𝓲𝓰𝓾𝓪", callback_data="archivo_biblioteca")],
        [InlineKeyboardButton("🌑 𝓢𝓪𝓷𝓽𝓾𝓪𝓻𝓲𝓸 𝓭𝓮 𝓵𝓪𝓼 𝓢𝓸𝓶𝓫𝓻𝓪𝓼", callback_data="archivo_santuario")],
        [InlineKeyboardButton("👑 𝓟𝓪𝓵𝓪𝓬𝓲𝓸 𝓓𝓸𝓻𝓪𝓭𝓸", callback_data="archivo_palacio")],
        [InlineKeyboardButton("🔮 ¿𝓠𝓾é 𝓱𝓪𝓬𝓮 𝓬𝓪𝓭𝓪 𝓸𝓫𝓳𝓮𝓽𝓸?", callback_data="archivo_objetos")],
        [InlineKeyboardButton("⬅️ 𝓥𝓸𝓵𝓿𝓮𝓻 𝓪𝓵 𝓜𝓾𝓼𝓮𝓸", callback_data="museo_menu")],
    ])

def teclado_archivo_lugar(clave):
    orden = ["verdalia", "sumergida", "biblioteca", "santuario", "palacio"]
    idx = orden.index(clave)
    botones = []
    if idx < len(orden) - 1:
        sig = orden[idx + 1]
        nombre_sig = ARCHIVO_PERDIDO[sig][0]
        botones.append([InlineKeyboardButton(f"𝓢𝓲𝓰𝓾𝓲𝓮𝓷𝓽𝓮 ➡️ {nombre_sig}", callback_data=f"archivo_{sig}")])
    botones.append([InlineKeyboardButton("📂 𝓥𝓮𝓻 𝓐𝓻𝓬𝓱𝓲𝓿𝓸 𝓟𝓮𝓻𝓭𝓲𝓭𝓸", callback_data="museo_archivo")])
    botones.append([InlineKeyboardButton("🏛️ 𝓥𝓸𝓵𝓿𝓮𝓻 𝓪𝓵 𝓜𝓾𝓼𝓮𝓸", callback_data="museo_menu")])
    return InlineKeyboardMarkup(botones)
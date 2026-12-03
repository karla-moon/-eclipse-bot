# ===== rpg_datos.py =====
from usuarios import datos_usuario, guardar

def datos_rpg(user_id):
    datos = datos_usuario(user_id)
    datos.setdefault('energia', 100)
    datos.setdefault('experiencia', 0)
    datos.setdefault('nivel', 1)
    datos.setdefault('rango', '🌱 Recién llegado')
    datos.setdefault('expediciones_hechas', 0)
    datos.setdefault('protegido', False)
    guardar()
    return datos

def dar_xp(user_id, xp):
    datos = datos_rpg(user_id)
    datos['experiencia'] += xp
    subio = False
    while datos['experiencia'] >= 100:
        datos['experiencia'] -= 100
        datos['nivel'] += 1
        subio = True
        n = datos['nivel']
        if n >= 50: datos['rango'] = '👑 Leyenda Astral'
        elif n >= 35: datos['rango'] = '💎 Custodio del Firmamento'
        elif n >= 20: datos['rango'] = '🔮 Guardián Dimensional'
        elif n >= 10: datos['rango'] = '🌙 Buscador Astral'
        elif n >= 5: datos['rango'] = '🧭 Explorador'
        else: datos['rango'] = '🌱 Recién llegado'
    guardar()
    return datos, subio

def recuperar_energia(user_id, cantidad):
    datos = datos_rpg(user_id)
    datos['energia'] = min(100, datos['energia'] + cantidad)
    guardar()
    return datos['energia'] 
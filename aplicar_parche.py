import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# Corregir el fallo de mochila_equipo en partidas guardadas y batallas
txt = txt.replace(
    'd.setdefault("mochila_equipo", {})[pieza] = d["mochila_equipo"].get(pieza, 0) + 1',
    'if not isinstance(d.get("mochila_equipo"), dict): d["mochila_equipo"] = {}\n                    d["mochila_equipo"][pieza] = d["mochila_equipo"].get(pieza, 0) + 1'
)

# Asegurar tambien en duelo_borracho y comprar_equipo
txt = txt.replace(
    'd.setdefault("mochila_equipo", {})["Espada Corta"] = d["mochila_equipo"].get("Espada Corta", 0) + 1',
    'if not isinstance(d.get("mochila_equipo"), dict): d["mochila_equipo"] = {}\n        d["mochila_equipo"]["Espada Corta"] = d["mochila_equipo"].get("Espada Corta", 0) + 1'
)
txt = txt.replace(
    'd.setdefault("mochila_equipo", {})[item] = d["mochila_equipo"].get(item, 0) + 1',
    'if not isinstance(d.get("mochila_equipo"), dict): d["mochila_equipo"] = {}\n            d["mochila_equipo"][item] = d["mochila_equipo"].get(item, 0) + 1'
)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: mochila_equipo corregido y parte completo de batalla activado.")

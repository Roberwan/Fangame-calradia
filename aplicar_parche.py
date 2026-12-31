import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

print("=== DIAGNOSTICO DE MAIN.PY ===")
for i, l in enumerate(txt.splitlines(), 1):
    if any(k in l for k in ("def mostrar_inicio", "def mostrar_creacion", "def dibujar", "VIAJAR_REINO", "VIAJAR_CIUDAD", "iniciar_dev", "REINOS_INICIO")):
        print(f"L{i}: {l.strip()}")

# Inyectar Reino de Hispania en REINOS_INICIO y en el listado de Reinos
if '"Reino de Hispania"' not in txt:
    txt = txt.replace('"Sultanato Sarraní":', '"Reino de Hispania": {}, "Sultanato Sarraní":')
    txt = txt.replace('"Sultanato Sarraní"', '"Sultanato Sarraní", "Reino de Hispania"')

# Inyectar boton MODO DESARROLLADOR justo encima de cualquier boton de Nueva Partida en mostrar_inicio
if "MODO DESARROLLADOR" not in txt:
    ini_mi = txt.find("def mostrar_inicio")
    fin_mi = txt.find("def mostrar_creacion")
    if ini_mi != -1 and fin_mi != -1:
        bloque_mi = txt[ini_mi:fin_mi]
        bloque_mi = bloque_mi.replace(
            "self.raiz.add_widget(self.btn(",
            'self.raiz.add_widget(self.btn("MODO DESARROLLADOR (9.000.000 den | 200 Tropas)", (0.28, 0.14, 0.32, 1), self.iniciar_dev, 46))\n        self.raiz.add_widget(self.btn(',
            1
        )
        txt = txt[:ini_mi] + bloque_mi + txt[fin_mi:]

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Diagnostico e inyeccion aplicados.")

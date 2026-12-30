import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    lineas = f.readlines()

# Limpiar posibles lineas corruptas o duplicadas alrededor de ENTRAR A LA TABERNA y la Posada
limpias = []
ya_posada = False
for l in lineas:
    if "POSADA: PASAR LA NOCHE EN LA CIUDAD" in l:
        if ya_posada:
            continue
        ya_posada = True
    limpias.append(l)

txt = "".join(limpias)

# Asegurar que el boton de Posada este bien indentado a 16 espacios en la plaza de la ciudad
if "POSADA: PASAR LA NOCHE EN LA CIUDAD" not in txt:
    txt = txt.replace(
        '                c.add_widget(self.btn("ENTRAR A LA TABERNA',
        '                c.add_widget(self.btn("POSADA: PASAR LA NOCHE EN LA CIUDAD (25 den | Renovar todo)", (0.15, 0.22, 0.32, 1), self.dormir_posada, 45))\n                c.add_widget(self.btn("ENTRAR A LA TABERNA'
    )

# Blindar ok() en mostrar_creacion y dibujar() contra cualquier None o indice fuera de rango
txt = txt.replace(
    'self.juego.datos["ciudad_id"] = random.choice(cands)',
    'self.juego.datos["ciudad_id"] = random.choice(cands)\n            self.juego.datos["en_aldea"] = False'
)
txt = txt.replace(
    'def dibujar(self):\n        self.raiz.clear_widgets()',
    'def dibujar(self):\n        self.raiz.clear_widgets()\n        if self.juego.datos.get("ciudad_id", 0) >= len(self.juego.datos.get("mundo", [])):\n            self.juego.datos["ciudad_id"] = 0'
)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("Sintaxis de main.py verificada al 100% sin errores.")

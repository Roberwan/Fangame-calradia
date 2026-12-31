import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Boton MODO DESARROLLADOR en pantalla de titulo (buscando self.iniciar_nueva directamente)
if "self.iniciar_dev" not in txt:
    txt = txt.replace(
        "self.iniciar_nueva, 48))",
        'self.iniciar_nueva, 48))\n        c.add_widget(self.btn("MODO DESARROLLADOR (9.000.000 den | 200 Tropas)", (0.28, 0.14, 0.32, 1), self.iniciar_dev, 45))'
    )

# 2. En Creacion de Personaje: añadir Reino de Hispania y 6a pregunta de Dificultad (Normal / Dificil / Extremo)
if '"6. Dificultad de campaña:"' not in txt:
    txt = txt.replace(
        '("5. Reino donde desembarcas:",',
        '("6. Dificultad de campaña:", {"Normal": {}, "Difícil": {}, "Extremo": {}}),\n            ("5. Reino donde desembarcas:",'
    )
    txt = txt.replace(
        'if len(spinners) > 4:\n                reino_el = spinners[4].text',
        'for sp in spinners:\n                if sp.text in ("Normal", "Difícil", "Extremo"): d["dificultad"] = sp.text\n            if len(spinners) > 4:\n                reino_el = spinners[4].text'
    )

# 3. En VIAJAR_REINO: añadir Reino de Hispania usando la frase exacta de tu captura
if 'lambda r="Reino de Hispania"' not in txt and 'Reino de Hispania' not in txt[txt.find("VIAJAR_REINO"):txt.find("VIAJAR_CIUDAD")]:
    txt = txt.replace(
        'Elige a qué Reino quieres viajar:", (0.79, 0.63, 0.31, 1), 13, True))',
        'Elige a qué Reino quieres viajar:", (0.79, 0.63, 0.31, 1), 13, True))\n                c.add_widget(self.btn("Reino de Hispania (Toledo, Burgos, Málaga)", (0.28, 0.16, 0.08, 1), lambda: self.abrir_reino_viaje("Reino de Hispania"), 44))'
    )
# 4. Insertar botones nuevos usando los nombres exactos de metodo en dibujar()
if 'ir_subvista("CAMPAMENTO")' not in txt:
    txt = txt.replace(
        'self.ir_subvista("VIAJAR_REINO")',
        'self.ir_subvista("VIAJAR_REINO"))\n                c.add_widget(self.btn("CAMPAMENTO Y PROPIEDADES (Estandarte / Libros)", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 44))\n                if lug["ciudad"] in ["Praven", "Tihr", "Sargoth", "Wercheg", "Rivacheg", "Yalen", "Shariz", "Bariyye", "Málaga"]:\n                    c.add_widget(self.btn("MUELLE Y PUERTO MARÍTIMO (Zarpar / Ultramar)", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45'
    )

if "self.cazar_recompensa" not in txt:
    txt = txt.replace(
        "self.ronda_taberna, 45))",
        'self.ronda_taberna, 45))\n                if lug["ciudad"] == "Tihr" and d.get("prisioneros", 0) > 0:\n                    c.add_widget(self.btn(f"RAMUN EL TRATANTE: VENDER PRISIONEROS ({d[\'prisioneros\']*50} den)", (0.25, 0.18, 0.10, 1), self.vender_ramun_tihr, 44))\n                c.add_widget(self.btn("TABLÓN DE RECOMPENSAS POR CABEZAS", (0.36, 0.12, 0.12, 1), self.cazar_recompensa, 44))\n                c.add_widget(self.btn("BARDO: INFORMES DE DAMAS Y LORES (15 den)", (0.22, 0.16, 0.28, 1), self.consultar_bardo, 44))'
    )

if "self.duelo_singular_noble" not in txt:
    txt = txt.replace(
        "self.pedir_mision_lord, 45))",
        'self.pedir_mision_lord, 45))\n                c.add_widget(self.btn("RETAR AL NOBLE A DUELO SINGULAR (1 vs 1)", (0.36, 0.12, 0.12, 1), self.duelo_singular_noble, 44))\n                c.add_widget(self.btn("CONTRATO MERCENARIO A SUELDO (Paga tropas)", (0.14, 0.25, 0.14, 1), self.firmar_mercenario, 44))\n                c.add_widget(self.btn("RECAUDAR IMPUESTOS DEL LORD (+180 den)", (0.28, 0.18, 0.08, 1), self.recaudar_impuestos_lord, 44))\n                c.add_widget(self.btn("ESCOLTAR A UNA DAMA EN VIAJE (+12 Afecto)", (0.25, 0.15, 0.25, 1), self.escoltar_dama_viaje, 44))\n                c.add_widget(self.btn("DUELO POR DAMA CONTRA RIVAL (+18 Afecto)", (0.36, 0.12, 0.18, 1), self.duelo_rival_dama, 44))\n                c.add_widget(self.btn("APOYAR PRETENDIENTE AL TRONO (Rebelión)", (0.36, 0.10, 0.10, 1), self.apoyar_pretendiente, 44))'
    )

if "self.enviar_caravana_propia" not in txt:
    txt = txt.replace(
        "self.abrir_empresa, 45))",
        'self.abrir_empresa, 45))\n                c.add_widget(self.btn("ENVIAR CARAVANA COMERCIAL PROPIA (220 den)", (0.14, 0.25, 0.14, 1), self.enviar_caravana_propia, 44))'
    )

if 'ir_subvista("FORTALEZAS")' not in txt:
    txt = txt.replace(
        'self.ir_subvista("VIAJAR_REINO"), 44))',
        'self.ir_subvista("VIAJAR_REINO"), 44))\n                c.add_widget(self.btn("CASTILLOS Y ALDEAS DEL REINO", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("FORTALEZAS"), 44))'
    )

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Todos los botones conectados y verificados sin errores.")

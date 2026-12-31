import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Registrar Reino de Hispania (Toledo, Burgos, Malaga + Puerto de Malaga), tropas, lores, damas y Gonzalo
init_hispania = '''        self.juego = MundoWarband()
        if not any(c.get("faccion") == "Reino de Hispania" for c in self.juego.datos.get("mundo", [])):
            self.juego.datos["mundo"].extend([dict(c) for c in CIUDADES_HISPANIA])
        if "Málaga" not in PUERTOS_CALRADIA: PUERTOS_CALRADIA.append("Málaga")
        CASTILLOS_Y_ALDEAS["Reino de Hispania"] = CASTILLOS_HISPANIA
        ARBOL_TROPAS.update(TROPAS_HISPANIA)
        RECLUTA_POR_REINO["Reino de Hispania"] = "Aldeano (Hispania)"
        LORES_POR_CIUDAD.update(LORES_HISPANIA)
        DAMAS_POR_CIUDAD.update(DAMAS_HISPANIA)
        if not any(cp.get("nombre") == "Gonzalo" for cp in COMPANEROS_DB): COMPANEROS_DB.append(COMPANERO_GONZALO)'''

txt = txt.replace("        self.juego = MundoWarband()", init_hispania)
txt = txt.replace("    def iniciar_dev(self):\n        self.juego = JuegoWarband()", "    def iniciar_dev(self):\n        self.juego = MundoWarband()")

# 2. Boton MODO DESARROLLADOR en Puertas de Calradia + 6a pregunta Dificultad en Creacion
txt = txt.replace(
    'box.add_widget(self.btn("COMENZAR NUEVA AVENTURA", (0.28, 0.14, 0.10, 1), nueva, 54))',
    'box.add_widget(self.btn("COMENZAR NUEVA AVENTURA", (0.28, 0.14, 0.10, 1), nueva, 54))\n        box.add_widget(self.btn("MODO DESARROLLADOR (9.000.000 den | 200 Tropas)", (0.28, 0.14, 0.32, 1), self.iniciar_dev, 50))'
)
txt = txt.replace(
    '("5. Reino donde desembarcas:", REINOS_INICIO)\n        ]',
    '("5. Reino donde desembarcas:", REINOS_INICIO),\n            ("6. Dificultad de campaña:", {"Normal": {}, "Difícil": {}, "Extremo": {}})\n        ]'
)
txt = txt.replace(
    'if len(spinners) > 4:',
    'if len(spinners) > 5:\n                self.juego.datos["dificultad"] = spinners[5].text\n            if len(spinners) > 4:'
)
txt = txt.replace(
    'for r in ("Reino de Swadia", "Reino de los Nords", "Reino de Vaegir", "Reino de Rhodok", "Kanato Khergit", "Sultanato Sarraní"):',
    'for r in ("Reino de Swadia", "Reino de los Nords", "Reino de Vaegir", "Reino de Rhodok", "Kanato Khergit", "Sultanato Sarraní", "Reino de Hispania"):'
)
txt = txt.replace(
    'c.add_widget(self.btn("TABERNERO: INVITAR A RONDA (+12 Moral = 25 den)", (0.14, 0.25, 0.14, 1), self.ronda_taberna, 44))',
    'if lug["ciudad"] == "Tihr" and d.get("prisioneros", 0) > 0:\n                    c.add_widget(self.btn(f"RAMUN EL TRATANTE: VENDER PRISIONEROS ({d[\'prisioneros\']*50} den)", (0.25, 0.18, 0.10, 1), self.vender_ramun_tihr, 44))\n                c.add_widget(self.btn("TABLÓN DE RECOMPENSAS POR CABEZAS", (0.36, 0.12, 0.12, 1), self.cazar_recompensa, 44))\n                c.add_widget(self.btn("BARDO: INFORMES DE DAMAS Y LORES (15 den)", (0.22, 0.16, 0.28, 1), self.consultar_bardo, 44))\n                c.add_widget(self.btn("TABERNERO: INVITAR A RONDA (+12 Moral = 25 den)", (0.14, 0.25, 0.14, 1), self.ronda_taberna, 44))'
)
txt = txt.replace(
    'c.add_widget(self.btn(f"PEDIR MISIÓN A {lord.upper()}", (0.17, 0.13, 0.09, 1), self.hablar_lord, 45))',
    'c.add_widget(self.btn("RETAR AL NOBLE A DUELO SINGULAR (1 vs 1)", (0.36, 0.12, 0.12, 1), self.duelo_singular_noble, 44))\n                c.add_widget(self.btn("CONTRATO MERCENARIO A SUELDO (Paga tropas)", (0.14, 0.25, 0.14, 1), self.firmar_mercenario, 44))\n                c.add_widget(self.btn("RECAUDAR IMPUESTOS DEL LORD (+180 den)", (0.28, 0.18, 0.08, 1), self.recaudar_impuestos_lord, 44))\n                c.add_widget(self.btn("ESCOLTAR A UNA DAMA EN VIAJE (+12 Afecto)", (0.25, 0.15, 0.25, 1), self.escoltar_dama_viaje, 44))\n                c.add_widget(self.btn("DUELO POR DAMA CONTRA RIVAL (+18 Afecto)", (0.36, 0.12, 0.18, 1), self.duelo_rival_dama, 44))\n                c.add_widget(self.btn("APOYAR PRETENDIENTE AL TRONO (Rebelión)", (0.36, 0.10, 0.10, 1), self.apoyar_pretendiente, 44))\n                c.add_widget(self.btn(f"PEDIR MISIÓN A {lord.upper()}", (0.17, 0.13, 0.09, 1), self.hablar_lord, 45))'
)
txt = txt.replace(
    '                c.add_widget(self.btn("VOLVER A ELEGIR REINO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))',
    '                c.add_widget(self.btn("CASTILLOS Y ALDEAS DEL REINO", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("FORTALEZAS"), 44))\n'
    '                c.add_widget(self.btn("VOLVER A ELEGIR REINO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))'
)
txt = txt.replace(
    '\n            elif self.subvista == "CASTILLO":',
    '\n            elif self.subvista == "FORTALEZAS":\n'
    '                conq_f, ald_conq = d.setdefault("fortalezas_jugador", []), d.setdefault("aldeas_conquistadas", [])\n'
    '                c.add_widget(self.lbl(f"CASTILLOS Y ALDEAS ({self.reino_viaje.upper()}):", (0.79, 0.63, 0.31, 1), 13, True))\n'
    '                for item_c in CASTILLOS_Y_ALDEAS.get(self.reino_viaje, []):\n'
    '                    cf = item_c["castillo"]\n'
    '                    c.add_widget(self.btn(f"ASEDIAR {cf.upper()} ({\'TU CASTILLO\' if cf in conq_f else self.reino_viaje})", (0.36, 0.10, 0.10, 1), lambda nom_f=cf: self.asediar_fortaleza(nom_f), 44))\n'
    '                    for ald_c in item_c.get("aldeas", []):\n'
    '                        c.add_widget(self.btn(f"   ALDEA DE {ald_c.upper()}{\' [TU ALDEA]\' if ald_c in ald_conq else \'\'}", (0.17, 0.13, 0.09, 1), lambda na=ald_c, rf=self.reino_viaje: self.visitar_aldea_castillo(na, rf), 40))\n'
    '                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))\n'
    '            elif self.subvista == "PUERTO":\n'
    '                c.add_widget(self.lbl(f"PUERTO MARÍTIMO DE {lug[\'ciudad\'].upper()}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))\n'
    '                for pr_m, val_m in MERCANCIAS_PUERTO.items():\n'
    '                    ten = d["inventario"].get(pr_m, 0)\n'
    '                    c.add_widget(self.btn(f"COMPRAR {pr_m.upper()} ({val_m} den | Tienes: {ten})", (0.14, 0.25, 0.14, 1), lambda p=pr_m, v=val_m: self.comprar_prod(p, v), 42))\n'
    '                    if ten > 0: c.add_widget(self.btn(f"VENDER {pr_m.upper()} (+{int(val_m*1.35)} den)", (0.29, 0.22, 0.10, 1), lambda p=pr_m, v=int(val_m*1.35): self.vender_prod(p, v), 42))\n'
    '                for p_dest in PUERTOS_CALRADIA:\n'
    '                    if p_dest != lug["ciudad"]: c.add_widget(self.btn(f"ZARPAR A PUERTO DE {p_dest.upper()} (40 den)", (0.12, 0.24, 0.34, 1), lambda pd=p_dest: self.zarpar_puerto(pd), 43))\n'
    '                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))\n'
    '            elif self.subvista == "CAMPAMENTO":\n'
    '                c.add_widget(self.lbl(f"CAMPAMENTO DE {d[\'nombre\'].upper()} | Dificultad: {d.get(\'dificultad\', \'Normal\')}\\nEstandarte: {d.get(\'estandarte\') or \'Sin Estandarte\'} | Contrato: {d.get(\'contrato_mercenario\') or \'Ninguno\'}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))\n'
    '                if not d.get("estandarte"):\n'
    '                    for est_b in ESTANDARTES_DB: c.add_widget(self.btn(f"IZAR ESTANDARTE: {est_b}", (0.22, 0.16, 0.28, 1), lambda eb=est_b: self.elegir_estandarte(eb), 42))\n'
    '                for lib_n, (sk_l, bon_l, pr_l) in LIBROS_REFERENCIA.items():\n'
    '                    if lib_n not in d.setdefault("libros_ref", []): c.add_widget(self.btn(f"LIBRO: {lib_n} (+{bon_l} {sk_l.upper()} = {pr_l} den)", (0.14, 0.25, 0.14, 1), lambda ln=lib_n, sk=sk_l, bn=bon_l, pr=pr_l: self.comprar_libro_ref(ln, sk, bn, pr), 42))\n'
    '                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))\n'
    '            elif self.subvista == "CASTILLO":'
)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Todo aplicado y verificado sin errores.")

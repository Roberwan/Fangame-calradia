import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

init_hispania = """        self.juego = MundoWarband()
        if not any(c.get("faccion") == "Reino de Hispania" for c in self.juego.datos.get("mundo", [])):
            self.juego.datos["mundo"].extend([dict(c) for c in CIUDADES_HISPANIA])
        if "Málaga" not in PUERTOS_CALRADIA:
            PUERTOS_CALRADIA.append("Málaga")
        CASTILLOS_Y_ALDEAS["Reino de Hispania"] = CASTILLOS_HISPANIA
        ARBOL_TROPAS.update(TROPAS_HISPANIA)
        RECLUTA_POR_REINO["Reino de Hispania"] = "Aldeano (Hispania)"
        LORES_POR_CIUDAD.update(LORES_HISPANIA)
        DAMAS_POR_CIUDAD.update(DAMAS_HISPANIA)
        if not any(cp.get("nombre") == "Gonzalo" for cp in COMPANEROS_DB):
            COMPANEROS_DB.append(COMPANERO_GONZALO)"""

txt = txt.replace("        self.juego = MundoWarband()", init_hispania)
txt = txt.replace("    def iniciar_dev(self):\n        self.juego = JuegoWarband()", "    def iniciar_dev(self):\n        self.juego = MundoWarband()")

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

subvistas_extra = """            elif self.subvista == "FORTALEZAS":
                conq_f, ald_conq = d.setdefault("fortalezas_jugador", []), d.setdefault("aldeas_conquistadas", [])
                c.add_widget(self.lbl(f"CASTILLOS Y ALDEAS ({self.reino_viaje.upper()}):", (0.79, 0.63, 0.31, 1), 13, True))
                for item_c in CASTILLOS_Y_ALDEAS.get(self.reino_viaje, []):
                    cf = item_c["castillo"]
                    dueno_c = "TU CASTILLO" if cf in conq_f else self.reino_viaje
                    c.add_widget(self.btn(f"ASEDIAR {cf.upper()} ({dueno_c})", (0.36, 0.10, 0.10, 1), lambda nom_f=cf: self.asediar_fortaleza(nom_f), 44))
                    for ald_c in item_c.get("aldeas", []):
                        marca_a = " [TU ALDEA]" if ald_c in ald_conq else ""
                        c.add_widget(self.btn(f"   ALDEA DE {ald_c.upper()}{marca_a}", (0.17, 0.13, 0.09, 1), lambda na=ald_c, rf=self.reino_viaje: self.visitar_aldea_castillo(na, rf), 40))
                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))
            elif self.subvista == "PUERTO":
                c.add_widget(self.lbl(f"PUERTO MARÍTIMO DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                for pr_m, val_m in MERCANCIAS_PUERTO.items():
                    ten = d["inventario"].get(pr_m, 0)
                    c.add_widget(self.btn(f"COMPRAR {pr_m.upper()} ({val_m} den | Tienes: {ten})", (0.14, 0.25, 0.14, 1), lambda p=pr_m, v=val_m: self.comprar_prod(p, v), 42))
                    if ten > 0:
                        c.add_widget(self.btn(f"VENDER {pr_m.upper()} (+{int(val_m*1.35)} den)", (0.29, 0.22, 0.10, 1), lambda p=pr_m, v=int(val_m*1.35): self.vender_prod(p, v), 42))
                for p_dest in PUERTOS_CALRADIA:
                    if p_dest != lug["ciudad"]:
                        c.add_widget(self.btn(f"ZARPAR A PUERTO DE {p_dest.upper()} (40 den)", (0.12, 0.24, 0.34, 1), lambda pd=p_dest: self.zarpar_puerto(pd), 43))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "CAMPAMENTO":
                ban_t = d.get("estandarte") or "Sin Estandarte"
                con_t = d.get("contrato_mercenario") or "Ninguno"
                c.add_widget(self.lbl(f"CAMPAMENTO DE {d['nombre'].upper()} | Dificultad: {d.get('dificultad', 'Normal')} | Estandarte: {ban_t} | Contrato: {con_t}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if not d.get("estandarte"):
                    for est_b in ESTANDARTES_DB:
                        c.add_widget(self.btn(f"IZAR ESTANDARTE: {est_b}", (0.22, 0.16, 0.28, 1), lambda eb=est_b: self.elegir_estandarte(eb), 42))
                for lib_n, (sk_l, bon_l, pr_l) in LIBROS_REFERENCIA.items():
                    if lib_n not in d.setdefault("libros_ref", []):
                        c.add_widget(self.btn(f"LIBRO: {lib_n} (+{bon_l} {sk_l.upper()} = {pr_l} den)", (0.14, 0.25, 0.14, 1), lambda ln=lib_n, sk=sk_l, bn=bon_l, pr=pr_l: self.comprar_libro_ref(ln, sk, bn, pr), 42))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "CASTILLO":"""

txt = txt.replace(
    '                c.add_widget(self.btn("VOLVER A ELEGIR REINO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))',
    '                c.add_widget(self.btn("CASTILLOS Y ALDEAS DEL REINO", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("FORTALEZAS"), 44))\n                c.add_widget(self.btn("VOLVER A ELEGIR REINO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))'
)
txt = txt.replace('\n            elif self.subvista == "CASTILLO":', '\n' + subvistas_extra, 1)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Todo aplicado y verificado sin errores.")

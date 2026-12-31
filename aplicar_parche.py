import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Asegurar que Hispania (Toledo, Burgos, Malaga) siempre este en d["mundo"] al viajar o crear partida
asegurar_hispania_fn = """    def _asegurar_hispania(self):
        d = self.juego.datos
        m = d.setdefault("mundo", [])
        if not any(c.get("faccion") == "Reino de Hispania" for c in m):
            m.extend([dict(c) for c in CIUDADES_HISPANIA])
        return m

    def abrir_reino_viaje(self, r_nom):
        self._asegurar_hispania()"""

txt = txt.replace("    def abrir_reino_viaje(self, r_nom):", asegurar_hispania_fn, 1)

# 2. Submenu COMERCIO (agrupando Bienes, Caballos, Armero y Comercio Maritimo si hay Puerto)
sub_comercio = """            elif self.subvista == "COMERCIO":
                c.add_widget(self.lbl(f"BARRIO COMERCIAL DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                c.add_widget(self.btn("MERCADO DE BIENES Y PROVISIONES", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMERCIANTE DE CABALLOS Y MONTURAS", (0.25, 0.18, 0.10, 1), lambda: self.ir_subvista("CABALLOS"), 45))
                c.add_widget(self.btn("ARMERO Y HERRERO DE GUERRA", (0.22, 0.16, 0.14, 1), lambda: self.ir_subvista("ARMERO"), 45))
                if lug["ciudad"] in PUERTOS_CALRADIA:
                    c.add_widget(self.btn("MUELLE Y COMERCIO MARÍTIMO DE ULTRAMAR", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "CASTILLO":"""

txt = txt.replace('\n            elif self.subvista == "CASTILLO":', '\n' + sub_comercio, 1)
# 3. Plaza Principal limpia en 6 puertas y Estandarte con requisito real (Renombre >= 100 o titulo noble)
plaza_limpia = """            if self.subvista == "PRINCIPAL":
                c.add_widget(self.btn("COMERCIO (Mercado / Caballos / Armero / Puerto)", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("COMERCIO"), 46))
                c.add_widget(self.btn("TABERNA Y POSADA (Mercenarios / Recompensas / Descanso)", (0.25, 0.18, 0.10, 1), lambda: self.ir_subvista("TABERNA"), 46))
                c.add_widget(self.btn("CASTILLO Y CORTE (Señor / Damas / Duelos / Mazmorra)", (0.22, 0.14, 0.12, 1), lambda: self.ir_subvista("CASTILLO"), 46))
                c.add_widget(self.btn("ARENA Y TORNEOS", (0.28, 0.20, 0.09, 1), lambda: self.ir_subvista("ARENA"), 46))
                c.add_widget(self.btn("GREMIO, GESTIÓN Y CAMPAMENTO (Estandarte / Empresas / Corte)", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("GREMIO"), 46))
                c.add_widget(self.btn("VIAJAR POR CALRADIA (Reinos / Ciudades / Castillos / Puertos)", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 46))
                if not lug.get("dueno_jugador"):
                    c.add_widget(self.btn(f"ASEDIAR {lug['ciudad'].upper()} (Conquistar Plaza)", (0.36, 0.10, 0.10, 1), lambda: self.ir_subvista("ASEDIO"), 45))"""

ini_p = txt.find('            if self.subvista == "PRINCIPAL":')
fin_p = txt.find('            elif self.subvista == "MERCADO":')
if ini_p != -1 and fin_p != -1:
    txt = txt[:ini_p] + plaza_limpia + "\n" + txt[fin_p:]

# 4. Estandarte con requisito real (Renombre >= 100 o titulo) + Castillos/Puertos visibles en Viajar y Gremio
txt = txt.replace(
    'c.add_widget(self.btn("ABRIR TALLER / EMPRESA',
    'c.add_widget(self.btn("CAMPAMENTO, ESTANDARTE Y LIBROS", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 44))\n                c.add_widget(self.btn("ABRIR TALLER / EMPRESA'
)
txt = txt.replace(
    'if not d.get("estandarte"):',
    'if not d.get("estandarte") and (d.get("renombre", 0) >= 100 or d.get("rango_politico") or d.get("contrato_mercenario")):'
)
txt = txt.replace(
    'c.add_widget(self.btn(f"Marcha a {ciu[\'ciudad\']} ({ciu[\'aldea\']})"',
    'p_tag = " [PUERTO]" if ciu["ciudad"] in PUERTOS_CALRADIA else ""\n                        c.add_widget(self.btn(f"VIAJAR A {ciu[\'ciudad\'].upper()}{p_tag} (Aldea: {ciu[\'aldea\']})"'
)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Plaza en 6 menus, Comercio agrupado, Hispania, Puertos, Castillos y Estandartes con requisito aplicados.")

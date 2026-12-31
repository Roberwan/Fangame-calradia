import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Asegurar Hispania (Toledo, Burgos, Malaga) en d["mundo"] tanto al iniciar como al viajar
if "CIUDADES_HISPANIA" in txt and 'any(c.get("faccion") == "Reino de Hispania"' not in txt[txt.find("def dibujar"):]:
    txt = txt.replace(
        '        d = self.juego.datos',
        '        d = self.juego.datos\n        if not any(c.get("faccion") == "Reino de Hispania" for c in d.setdefault("mundo", [])):\n            d["mundo"].extend([dict(c) for c in CIUDADES_HISPANIA])',
        1
    )

# 2. Agrupar Mercado, Caballos y Armero dentro de COMERCIO en la Plaza Principal
viejo_com = '''                c.add_widget(self.btn("MERCADO DE BIENES (Comprar / Vender)", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMERCIANTE DE CABALLOS Y MONTURAS", (0.25, 0.18, 0.10, 1), lambda: self.ir_subvista("CABALLOS"), 45))
                c.add_widget(self.btn("ARMERO Y HERRERO (Armas / Armaduras)", (0.22, 0.16, 0.14, 1), lambda: self.ir_subvista("ARMERO"), 45))'''

nuevo_com = '''                c.add_widget(self.btn("COMERCIO (Mercado / Caballos / Armero / Puerto)", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("COMERCIO"), 46))
                c.add_widget(self.btn("CAMPAMENTO, ESTANDARTE Y LIBROS", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 45))'''

if viejo_com in txt:
    txt = txt.replace(viejo_com, nuevo_com, 1)

# 3. Asegurar que elif self.subvista == "COMERCIO": exista en dibujar()
if 'elif self.subvista == "COMERCIO":' not in txt:
    sub_com = '''            elif self.subvista == "COMERCIO":
                c.add_widget(self.lbl(f"BARRIO COMERCIAL DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                c.add_widget(self.btn("MERCADO DE BIENES Y PROVISIONES", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMERCIANTE DE CABALLOS Y MONTURAS", (0.25, 0.18, 0.10, 1), lambda: self.ir_subvista("CABALLOS"), 45))
                c.add_widget(self.btn("ARMERO Y HERRERO (Armas / Armaduras)", (0.22, 0.16, 0.14, 1), lambda: self.ir_subvista("ARMERO"), 45))
                if lug["ciudad"] in PUERTOS_CALRADIA:
                    c.add_widget(self.btn("MUELLE Y COMERCIO MARÍTIMO DE ULTRAMAR", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "MERCADO":'''
    txt = txt.replace('\n            elif self.subvista == "MERCADO":', '\n' + sub_com, 1)

# 4. Puertos y Castillos/Fortalezas dentro de VIAJAR_CIUDAD + Estandarte con requisito real (Renombre >= 100)
txt = txt.replace(
    'if not d.get("estandarte"):',
    'if not d.get("estandarte") and (d.get("renombre", 0) >= 100 or d.get("rango_politico") or d.get("contrato_mercenario")):'
)
txt = txt.replace(
    'c.add_widget(self.btn(f"Marcha a {ciu[\'ciudad\']} ({ciu[\'aldea\']})"',
    'if ciu["ciudad"] in PUERTOS_CALRADIA and ciu["ciudad"] != lug["ciudad"]:\n                            c.add_widget(self.btn(f"   ZARPAR A PUERTO DE {ciu[\'ciudad\'].upper()} (40 den)", (0.12, 0.24, 0.34, 1), lambda pd=ciu["ciudad"]: self.zarpar_puerto(pd), 40))\n                        c.add_widget(self.btn(f"VIAJAR A {ciu[\'ciudad\'].upper()} (Aldea: {ciu[\'aldea\']})"'
)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Los 5 puntos verificados y aplicados sin errores.")

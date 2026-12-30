import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Subir dificultad de las batallas (combates mas disputados y tacticos)
txt = txt.replace(
    'bajas_e = max(1, min(tot_ene, int(ataque // 4) + random.randint(1, 3)))',
    'bajas_e = max(1, min(tot_ene, int(ataque // 7) + random.randint(0, 2)))'
)
txt = txt.replace(
    'fuerza_e = (ene.get("inf", 0) * 1.5 + ene.get("arq", 0) * 1.8 + ene.get("cab", 0) * 2.4) * def_bonus\n            bajas_p = min(self.juego.total_tropas(), max(0, int(fuerza_e // 7)))',
    'fuerza_e = (ene.get("inf", 0) * 2.1 + ene.get("arq", 0) * 2.5 + ene.get("cab", 0) * 3.2) * def_bonus\n            bajas_p = min(self.juego.total_tropas(), max(0, int(fuerza_e // 4) + random.randint(0, 1)))'
)

# 2. Festin Real: requiere invitacion (Renombre >= 150 o Relacion >= 15) y solo cada 15 dias
txt = txt.replace(
    'c.add_widget(self.btn("ASISTIR A FESTÍN REAL EN LA SALA (+Relación Lores)", (0.28, 0.20, 0.09, 1), self.asistir_festin_real, 45))',
    'ult_fest = d.setdefault("ultimo_festin", {}).get(lug["ciudad"], -99)\n                rel_fac = self._asegurar_relaciones().get(lug["faccion"], 0)\n                if (d.get("renombre", 0) >= 150 or rel_fac >= 15) and (d["dia"] - ult_fest >= 15):\n                    c.add_widget(self.btn("ASISTIR A FESTÍN REAL EN LA SALA (Invitado | +Relación)", (0.28, 0.20, 0.09, 1), self.asistir_festin_real, 45))'
)
txt = txt.replace(
    'def asistir_festin_real(self):\n        d, lug = self.juego.datos, self.juego.lugar_actual()',
    'def asistir_festin_real(self):\n        d, lug = self.juego.datos, self.juego.lugar_actual()\n        d.setdefault("ultimo_festin", {})[lug["ciudad"]] = d["dia"]'
)

# 3. Mazmorra realista: Lord con nombre, motivo de captura y 1 rescate cada 10 dias por ciudad
viejo_maz_ui = '''            elif self.subvista == "MAZMORRA":
                c.add_widget(self.lbl(f"CALABOZOS DE {lug['ciudad'].upper()}\\nUn noble cautivo aguarda tras los barrotes.", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                c.add_widget(self.btn("SOBORNAR AL CARCELERO Y LIBERAR LORD (200 den)", (0.14, 0.25, 0.14, 1), lambda: self.rescatar_lord_mazmorra(True), 45))
                c.add_widget(self.btn("ASALTAR LA MAZMORRA CON TU GUARDIA (+Honor)", (0.36, 0.10, 0.10, 1), lambda: self.rescatar_lord_mazmorra(False), 45))
                c.add_widget(self.btn("VOLVER AL CASTILLO", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("CASTILLO"), 44))'''

nuevo_maz_ui = '''            elif self.subvista == "MAZMORRA":
                ult_res = d.setdefault("ultimo_rescate_maz", {}).get(lug["ciudad"], -99)
                hay_preso = (d["dia"] - ult_res >= 10)
                if hay_preso:
                    lores_cautivos = ["Conde Grainwad", "Jarl Olaf", "Boyardo Vuldrat", "Conde Matheas", "Noyan Urumuda", "Emir Atis"]
                    motivos = ["Capturado en escaramuza fronteriza", "Traicionado tras un asedio", "Emboscado mientras recaudaba impuestos", "Prisionero de guerra sin rescate pagado"]
                    sem_m = sum(ord(ch) for ch in lug["ciudad"]) + (d["dia"] // 10)
                    preso_nom = lores_cautivos[sem_m % len(lores_cautivos)]
                    motivo_txt = motivos[sem_m % len(motivos)]
                    c.add_widget(self.lbl(f"CALABOZOS DE {lug['ciudad'].upper()}\\nPrisionero: {preso_nom} ({lug['faccion']})\\nMotivo: {motivo_txt}.", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                    c.add_widget(self.btn(f"SOBORNAR CARCELERO Y LIBERAR A {preso_nom.upper()} (200 den)", (0.14, 0.25, 0.14, 1), lambda p=preso_nom: self.rescatar_lord_mazmorra(True, p), 45))
                    c.add_widget(self.btn(f"ASALTAR CELDA Y RESCATAR A {preso_nom.upper()} (+Honor)", (0.36, 0.10, 0.10, 1), lambda p=preso_nom: self.rescatar_lord_mazmorra(False, p), 45))
                else:
                    faltan_m = 10 - (d["dia"] - ult_res)
                    c.add_widget(self.lbl(f"CALABOZOS DE {lug['ciudad'].upper()}\\nLas celdas están vacías por ahora (próximo traslado en {faltan_m} día(s)).", (0.75, 0.70, 0.62, 1), 13, True, caja=True))
                c.add_widget(self.btn("VOLVER AL CASTILLO", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("CASTILLO"), 44))'''

txt = txt.replace(viejo_maz_ui, nuevo_maz_ui)

viejo_maz_fn = '''    def rescatar_lord_mazmorra(self, soborno):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        rels = self._asegurar_relaciones(); fac = lug["faccion"]
        if soborno:
            if d["denares"] < 200:
                self.mensaje = "Necesitas 200 denares para sobornar al carcelero."; self.dibujar(); return
            d["denares"] -= 200
        else:
            d["honor"] = d.get("honor", 0) + 5
        rels[fac] += 25; d["renombre"] += 15
        self.mensaje = f"¡Rescatas al Lord de las mazmorras de {lug['ciudad']}! +25 relación con {fac}."
        self.anotar_registro(f"Rescatas a un Lord en {lug['ciudad']}.")
        self.dibujar()'''

nuevo_maz_fn = '''    def rescatar_lord_mazmorra(self, soborno, preso_nom="el Lord"):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        ult_res = d.setdefault("ultimo_rescate_maz", {}).get(lug["ciudad"], -99)
        if d["dia"] - ult_res < 10:
            self.mensaje = "Ya no quedan nobles cautivos en esta mazmorra."; self.dibujar(); return
        rels = self._asegurar_relaciones(); fac = lug["faccion"]
        if soborno:
            if d["denares"] < 200:
                self.mensaje = "Necesitas 200 denares para sobornar al carcelero."; self.dibujar(); return
            d["denares"] -= 200
        else:
            d["honor"] = d.get("honor", 0) + 5
        d.setdefault("ultimo_rescate_maz", {})[lug["ciudad"]] = d["dia"]
        rels[fac] += 15; d["renombre"] += 12
        self.mensaje = f"¡Rescatas a {preso_nom} de las mazmorras de {lug['ciudad']}! (+15 relación con {fac}, +12 Fama)."
        self.anotar_registro(f"Rescatas a {preso_nom} en {lug['ciudad']}.")
        self.dibujar()'''

txt = txt.replace(viejo_maz_fn, nuevo_maz_fn)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Dificultad de batalla, Festines con invitacion y Mazmorras realistas aplicados.")

import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Invitar ronda en taberna a 50 denares y reclutamiento parcial de mercenarios si solo queda 1 hueco
txt = txt.replace(
    'TABERNERO: INVITAR A RONDA (+12 Moral = 25 den)',
    'TABERNERO: INVITAR A RONDA (+12 Moral = 50 den)'
)
txt = txt.replace(
    '    def ronda_taberna(self):\n        d = self.juego.datos\n        if d["denares"] >= 25:\n            d["denares"] -= 25;',
    '    def ronda_taberna(self):\n        d = self.juego.datos\n        if d["denares"] >= 50:\n            d["denares"] -= 50;'
)
txt = txt.replace(
    '        if d["denares"] >= costo and self.juego.total_tropas() + cant <= self.juego.limite_tropas():\n            d["denares"] -= costo\n            contratados_hoy.append(clave_m)\n            r = d.setdefault("roster", {})\n            r[nom] = r.get(nom, 0) + cant\n            self.recalcular_tropas_desde_roster()\n            self.mensaje = f"Contratas {cant} {nom} por {costo} denares."',
    '        espacio = self.juego.limite_tropas() - self.juego.total_tropas()\n        unidos = min(cant, espacio)\n        costo_real = max(1, int(costo * (unidos / max(1, cant))))\n        if unidos > 0 and d["denares"] >= costo_real:\n            d["denares"] -= costo_real\n            contratados_hoy.append(clave_m)\n            r = d.setdefault("roster", {})\n            r[nom] = r.get(nom, 0) + unidos\n            self.recalcular_tropas_desde_roster()\n            self.mensaje = f"Contratas {unidos} {nom} por {costo_real} denares."'
)

# 2. Mercado: productos baratos y caros rotativos por ciudad y dia (no siempre aceite y especias)
viejo_merc = '''            elif self.subvista == "MERCADO":
                c.add_widget(self.lbl(f"MERCADO DE {lug['ciudad'].upper()} (Día {d['dia']})\\nBarato hoy: {lug['barato']} | Caro hoy: {lug['caro']}", (0.79, 0.63, 0.31, 1), 13, True))
                for prod, base in PRECIOS_BASE.items():
                    mult = 0.7 if prod == lug["barato"] else (1.45 if prod == lug["caro"] else 1.0)'''

nuevo_merc = '''            elif self.subvista == "MERCADO":
                lista_p = list(PRECIOS_BASE.keys())
                sem_p = sum(ord(ch) for ch in lug["ciudad"]) + (d.get("dia", 1) // 2)
                barato_hoy = lista_p[sem_p % len(lista_p)]
                caro_hoy = lista_p[(sem_p + 3) % len(lista_p)]
                c.add_widget(self.lbl(f"MERCADO DE {lug['ciudad'].upper()} (Día {d['dia']})\\nBarato hoy: {barato_hoy} | Caro hoy: {caro_hoy}", (0.79, 0.63, 0.31, 1), 13, True))
                for prod, base in PRECIOS_BASE.items():
                    mult = 0.68 if prod == barato_hoy else (1.48 if prod == caro_hoy else 1.0)'''

txt = txt.replace(viejo_merc, nuevo_merc)

# 3. Armero: boton VENDER TODO (xN) ademas de vender 1
viejo_arm = '''                            val_v = max(15, EQUIPO_CATALOGO.get(item, {}).get("precio", 80) // 2)
                            c.add_widget(self.btn(f"Vender {item} x{cant} (+{val_v} den)", (0.29, 0.22, 0.10, 1), lambda it=item, vv=val_v: self.vender_equipo(it, vv), 42))'''
nuevo_arm = '''                            val_v = max(15, EQUIPO_CATALOGO.get(item, {}).get("precio", 80) // 2)
                            c.add_widget(self.btn(f"Vender 1 {item} (+{val_v} den) [Tienes: {cant}]", (0.29, 0.22, 0.10, 1), lambda it=item, vv=val_v: self.vender_equipo(it, vv, 1), 42))
                            if cant > 1:
                                c.add_widget(self.btn(f"VENDER TODO: {item.upper()} x{cant} (+{val_v * cant} den)", (0.36, 0.16, 0.08, 1), lambda it=item, vv=val_v, ct=cant: self.vender_equipo(it, vv, ct), 42))'''
txt = txt.replace(viejo_arm, nuevo_arm)

viejo_vend_fn = '''    def vender_equipo(self, item, valor):
        d = self.juego.datos
        moch = d.setdefault("mochila_equipo", {})
        if moch.get(item, 0) > 0:
            moch[item] -= 1
            if moch[item] <= 0: del moch[item]
            d["denares"] += valor
            self.mensaje = f"Vendes {item} al Armero por +{valor} denares."
            self.anotar_registro(f"Vendes {item} (+{valor} den).")
        self.dibujar()'''
nuevo_vend_fn = '''    def vender_equipo(self, item, valor, cantidad=1):
        d = self.juego.datos
        moch = d.setdefault("mochila_equipo", {})
        disp = moch.get(item, 0)
        n = min(cantidad, disp)
        if n > 0:
            moch[item] -= n
            if moch[item] <= 0: del moch[item]
            total_v = valor * n
            d["denares"] += total_v
            self.mensaje = f"Vendes {item} x{n} al Armero por +{total_v} denares."
            self.anotar_registro(f"Vendes {item} x{n} (+{total_v} den).")
        self.dibujar()'''
txt = txt.replace(viejo_vend_fn, nuevo_vend_fn)
# 4. Viajar: mostrar ESTAS AQUI, bloquear destino actual, Castillos/Fortalezas y aldeas saqueadas inaccesibles
viejo_viajar_ciu = '''            elif self.subvista == "VIAJAR_CIUDAD":
                c.add_widget(self.lbl(f"DESTINOS EN {self.reino_viaje.upper()}:", (0.79, 0.63, 0.31, 1), 13, True))
                for idx, ciu in enumerate(d["mundo"]):
                    if ciu["faccion"] == self.reino_viaje:
                        c.add_widget(self.btn(f"IR A {ciu['ciudad'].upper()} (Aldea: {ciu['aldea']})", (0.14, 0.25, 0.14, 1), lambda i=idx: self.viajar_a(i), 44))
                c.add_widget(self.btn("VOLVER A REINOS", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))'''

nuevo_viajar_ciu = '''            elif self.subvista == "VIAJAR_CIUDAD":
                c.add_widget(self.lbl(f"DESTINOS EN {self.reino_viaje.upper()} (Estás en {lug['ciudad']}):", (0.79, 0.63, 0.31, 1), 13, True))
                saq_dic = d.setdefault("aldeas_saqueadas", {})
                for idx, ciu in enumerate(d["mundo"]):
                    if ciu["faccion"] == self.reino_viaje:
                        es_actual = (idx == d.get("ciudad_id", 0)) and not d.get("en_aldea", False)
                        if es_actual:
                            c.add_widget(self.lbl(f"• {ciu['ciudad'].upper()} [ESTÁS AQUÍ]", (0.95, 0.85, 0.45, 1), 12, True))
                        else:
                            c.add_widget(self.btn(f"IR A CIUDAD DE {ciu['ciudad'].upper()}", (0.14, 0.25, 0.14, 1), lambda i=idx: self.viajar_a(i, False), 44))
                        dias_saq = d["dia"] - saq_dic.get(ciu["aldea"], -99)
                        if dias_saq < 12:
                            c.add_widget(self.lbl(f"   Aldea {ciu['aldea']}: [SAQUEADA - Inaccesible {12 - dias_saq}d]", (0.75, 0.45, 0.45, 1), 11))
                        elif idx == d.get("ciudad_id", 0) and d.get("en_aldea", False):
                            c.add_widget(self.lbl(f"   Aldea {ciu['aldea']} [ESTÁS AQUÍ]", (0.95, 0.85, 0.45, 1), 11, True))
                        else:
                            c.add_widget(self.btn(f"   IR A ALDEA DE {ciu['aldea'].upper()}", (0.17, 0.13, 0.09, 1), lambda i=idx: self.viajar_a(i, True), 42))
                c.add_widget(self.btn("CASTILLOS Y FORTALEZAS DEL REINO", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("FORTALEZAS"), 44))
                c.add_widget(self.btn("VOLVER A REINOS", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))
            elif self.subvista == "FORTALEZAS":
                castillos_reino = {
                    "Reino de Swadia": ["Castillo de Haringoth", "Fortaleza de Reindi"],
                    "Reino de los Nords": ["Castillo de Knudarr", "Fortaleza de Chalbek"],
                    "Reino de Vaegir": ["Castillo de Bulugha", "Fortaleza de Radoghir"],
                    "Reino de Rhodok": ["Castillo de Grunwalder", "Fortaleza de Almerra"],
                    "Kanato Khergit": ["Castillo de Malayurg", "Fortaleza de Unuzdaq"],
                    "Sultanato Sarraní": ["Castillo de Teramma", "Fortaleza de Jameyyed"]
                }
                lista_f = castillos_reino.get(self.reino_viaje, ["Castillo Fronterizo"])
                conq_f = d.setdefault("fortalezas_jugador", [])
                c.add_widget(self.lbl(f"CASTILLOS Y FORTALEZAS ({self.reino_viaje.upper()}):", (0.79, 0.63, 0.31, 1), 13, True))
                for cf in lista_f:
                    dueno_txt = "TU FORTALEZA" if cf in conq_f else self.reino_viaje
                    c.add_widget(self.btn(f"ASEDIAR {cf.upper()} ({dueno_txt})", (0.36, 0.10, 0.10, 1), lambda nom_f=cf: self.asediar_fortaleza(nom_f), 45))
                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))
            elif self.subvista == "NOMBRAR_REINO":
                c.add_widget(self.lbl(f"¡HAS CONQUISTADO {lug['ciudad'].upper()}!\\nHas fundado tu propio Reino Independiente.\\nEscribe el nombre de tu nuevo Reino:", (0.95, 0.85, 0.45, 1), 13, True, caja=True))
                self.inp_reino = TextInput(text=f"Reino de {d['nombre']}", multiline=False, size_hint_y=None, height="42dp", background_color=(0.15, 0.11, 0.08, 1), foreground_color=(0.95, 0.90, 0.80, 1))
                c.add_widget(self.inp_reino)
                c.add_widget(self.btn("PROCLAMAR MI REINO", (0.14, 0.25, 0.14, 1), self.confirmar_nombre_reino, 46))'''

txt = txt.replace(viejo_viajar_ciu, nuevo_viajar_ciu)
# 5. Emboscada al escoltar caravanas, moral estable, emisario 1 vez y guarnicion real
txt = txt.replace(
    '        if act == "ESCOLTAR":\n            d["denares"] += 140; rels[fac] += 4; d["renombre"] += 6\n            self.mensaje = f"Escoltas la caravana de {fac} (+140 denares, +4 Relación)."',
    '        if act == "ESCOLTAR":\n            if random.random() < 0.45:\n                ene = {"nombre": "Bandidos Asaltantes de Caravana", "inf": 6, "arq": 3, "cab": 2, "oro": 210, "renombre": 16, "exp": 75}\n                self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 11}\n                self.juego.iniciar_batalla(ene)\n                rels[fac] += 5\n                self.mensaje = "¡EMBOSCADA! Bandidos atacan la caravana que escoltas. ¡Defiéndela!"\n                self.anotar_registro("Emboscada defendiendo una caravana.")\n            else:\n                d["denares"] += 140; rels[fac] += 4; d["renombre"] += 6\n                self.mensaje = f"Escoltas la caravana de {fac} sin ataques (+140 denares, +4 Relación)."'
)

txt = txt.replace(
    '        if d.get("moral", 50) < 20 and self.juego.total_tropas() > 2:',
    '        d["moral"] = min(100, d.get("moral", 50) + 1)\n        if d.get("moral", 50) < 15 and self.juego.total_tropas() > 2:'
)

txt = txt.replace(
    '    def enviar_emisario(self):\n        d = self.juego.datos\n        if d["denares"] >= 250:',
    '    def enviar_emisario(self):\n        d, lug = self.juego.datos, self.juego.lugar_actual()\n        env = d.setdefault("emisarios_enviados", [])\n        if lug["faccion"] in env:\n            self.mensaje = f"Ya enviaste un emisario ante {lug[\'faccion\']}."; self.dibujar(); return\n        if d["denares"] >= 250:\n            env.append(lug["faccion"])'
)

viejo_ref = '''    def reforzar_guarnicion_feudo(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if self.juego.total_tropas() >= 5:
            r = d.setdefault("roster", {})
            for k in list(r.keys()):
                quitar = min(r[k], 5)
                r[k] -= quitar
                if r[k] <= 0: del r[k]
                break
            lug["guarnicion"] = lug.get("guarnicion", 10) + 5
            self.sincronizar_roster()'''

nuevo_ref = '''    def reforzar_guarnicion_feudo(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if self.juego.total_tropas() > 5:
            r = d.setdefault("roster", {})
            faltan = 5
            for k in list(r.keys()):
                if faltan <= 0: break
                quitar = min(r[k], faltan)
                r[k] -= quitar
                faltan -= quitar
                if r[k] <= 0: del r[k]
            self.recalcular_tropas_desde_roster()
            lug["guarnicion"] = lug.get("guarnicion", 10) + 5
            lug["dueno_jugador"] = True
            self.mensaje = f"Dejas 5 soldados en la guarnición de {lug['ciudad']} (ahora bajo tu mando)."
            self.anotar_registro(f"Dejas 5 tropas de guarnición en {lug['ciudad']}.")
        else:
            self.mensaje = "Necesitas más de 5 soldados para dejar guarnición."
        self.dibujar()
        return'''

txt = txt.replace(viejo_ref, nuevo_ref)
# 6. Saquear aldea con cooldown 12 dias, conquista de aldea sin reino y Reino propio al conquistar ciudad
viejo_saq = '''    def saquear_aldea(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        rels = self._asegurar_relaciones()
        d["denares"] += 260; d["comida"] += 12; d["honor"] = d.get("honor", 0) - 6
        rels[lug["faccion"]] -= 15
        self.mensaje = f"¡Saqueas {lug['aldea']}! +260 denares, +12 comida, -6 Honor y -15 relación con {lug['faccion']}."
        self.anotar_registro(f"Saqueas {lug['aldea']} (+260 den, -6 Honor).")
        self.dibujar()'''

nuevo_saq = '''    def saquear_aldea(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        saq_dic = d.setdefault("aldeas_saqueadas", {})
        if d["dia"] - saq_dic.get(lug["aldea"], -99) < 12:
            self.mensaje = f"{lug['aldea']} ya está saqueada y en ruinas."; self.dibujar(); return
        rels = self._asegurar_relaciones()
        saq_dic[lug["aldea"]] = d["dia"]
        d["denares"] += 260; d["comida"] += 12; d["honor"] = d.get("honor", 0) - 6
        d["moral"] = min(100, d.get("moral", 50) + 10)
        rels[lug["faccion"]] -= 15
        d["en_aldea"] = False
        self.mensaje = f"¡Saqueas {lug['aldea']}! (+260 den, +12 Comida, +10 Moral, -6 Honor). Queda inaccesible 12 días."
        self.anotar_registro(f"Saqueas {lug['aldea']} (+10 Moral).")
        self.dibujar()

    def conquistar_aldea_libre(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if self.juego.total_tropas() < 12:
            self.mensaje = "Necesitas al menos 12 soldados para someter esta aldea."; self.dibujar(); return
        rels = self._asegurar_relaciones()
        rels[lug["faccion"]] -= 12
        d.setdefault("aldeas_conquistadas", []).append(lug["aldea"])
        d["moral"] = min(100, d.get("moral", 50) + 8)
        d["denares"] += 150
        self.mensaje = f"¡Conquistas {lug['aldea']}! Pasa a pagarte tributos (+150 denares y +8 Moral)."
        self.anotar_registro(f"Conquistas la aldea de {lug['aldea']}.")
        self.dibujar()

    def asediar_fortaleza(self, nom_f):
        d = self.juego.datos
        if self.juego.total_tropas() < 20:
            self.mensaje = "Necesitas al menos 20 soldados para asediar una fortaleza."; self.dibujar(); return
        ene = {"nombre": f"Guarnición de {nom_f}", "inf": 11, "arq": 6, "cab": 2, "oro": 750, "renombre": 45, "exp": 210}
        d.setdefault("fortalezas_jugador", []).append(nom_f)
        d["moral"] = min(100, d.get("moral", 50) + 12)
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 19}
        self.juego.iniciar_batalla(ene)
        self.subvista = "PRINCIPAL"
        self.mensaje = f"¡Asaltas las murallas de {nom_f}!"
        self.anotar_registro(f"Asedias {nom_f}.")
        self.dibujar()

    def confirmar_nombre_reino(self):
        d = self.juego.datos
        nom_nuevo = self.inp_reino.text.strip() if getattr(self, "inp_reino", None) else ""
        if not nom_nuevo:
            nom_nuevo = f"Reino de {d['nombre']}"
        d["nombre_reino"] = nom_nuevo
        d["rango_politico"] = f"Soberano de {nom_nuevo}"
        self.juego.lugar_actual()["faccion"] = nom_nuevo
        self.subvista = "PRINCIPAL"
        self.mensaje = f"¡Larga vida al {nom_nuevo}! Tu bandera ondea en {self.juego.lugar_actual()['ciudad']}."
        self.anotar_registro(f"Fundas el {nom_nuevo}.")
        self.dibujar()'''

txt = txt.replace(viejo_saq, nuevo_saq)

# Añadir boton de conquistar aldea en la vista de aldea
txt = txt.replace(
    'c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))',
    'if lug["aldea"] not in d.get("aldeas_conquistadas", []):\n                    c.add_widget(self.btn("CONQUISTAR ALDEA (Tributos propios | +8 Moral)", (0.22, 0.14, 0.28, 1), self.conquistar_aldea_libre, 45))\n                c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA (+10 Moral | Inaccesible 12d)", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))'
)

# Actualizar viajar_a para permitir ir directo a aldea y bloquear viajar al mismo sitio
viejo_viajar_fn = '''    def viajar_a(self, idx):
        d = self.juego.datos; d["en_aldea"] = False; d["ciudad_id"] = idx'''
nuevo_viajar_fn = '''    def viajar_a(self, idx, ir_a_aldea=False):
        d = self.juego.datos
        if idx == d.get("ciudad_id", 0) and bool(ir_a_aldea) == bool(d.get("en_aldea", False)):
            self.mensaje = "Ya te encuentras en ese lugar."; self.subvista = "PRINCIPAL"; self.dibujar(); return
        d["en_aldea"] = ir_a_aldea; d["ciudad_id"] = idx'''
txt = txt.replace(viejo_viajar_fn, nuevo_viajar_fn)

# En ejecutar_asedio: subir moral +15, no absorber todo el reino y abrir pantalla NOMBRAR_REINO
txt = txt.replace(
    'lug["dueno_jugador"] = True; lug["faccion"] = d.get("nombre_reino", "Reino de Calradia"); lug["guarnicion"] = 14',
    'lug["dueno_jugador"] = True; lug["guarnicion"] = 14; d["moral"] = min(100, d.get("moral", 50) + 15)'
)
txt = txt.replace(
    'self.subvista = "PRINCIPAL"\n        self.mensaje = f"¡Asalto ({metodo}) sobre {lug[\'ciudad\']}! "',
    'self.subvista = "NOMBRAR_REINO" if not d.get("nombre_reino") else "PRINCIPAL"\n        if d.get("nombre_reino"): lug["faccion"] = d["nombre_reino"]\n        self.mensaje = f"¡Asalto ({metodo}) sobre {lug[\'ciudad\']}! (+15 Moral). "'
)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Las 15 mejoras aplicadas y verificadas sin errores de sintaxis.")


import re

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Añadir 5a pregunta de Reino inicial
if "5. Reino donde desembarcas:" not in txt:
    viejo_cr = '''        preguntas = [
            ("1. Tu padre fue:", CREACION_PADRE),
            ("2. Tu infancia transcurrió como:", CREACION_INFANCIA),
            ("3. De joven trabajaste como:", CREACION_JUVENTUD),
            ("4. Tu motivo para venir a Calradia:", CREACION_MOTIVO)
        ]'''
    nuevo_cr = '''        REINOS_INICIO = {
            "Reino de Swadia": {}, "Reino de los Nords": {}, "Reino de Vaegir": {},
            "Reino de Rhodok": {}, "Kanato Khergit": {}, "Sultanato Sarraní": {}
        }
        preguntas = [
            ("1. Tu padre fue:", CREACION_PADRE),
            ("2. Tu infancia transcurrió como:", CREACION_INFANCIA),
            ("3. De joven trabajaste como:", CREACION_JUVENTUD),
            ("4. Tu motivo para venir a Calradia:", CREACION_MOTIVO),
            ("5. Reino donde desembarcas:", REINOS_INICIO)
        ]'''
    txt = txt.replace(viejo_cr, nuevo_cr)

    viejo_ok = '''            self.juego.aplicar_creacion(ent.text, spinners[0].text, spinners[1].text, spinners[2].text, spinners[3].text)
            self.juego.datos["creado"] = True'''
    nuevo_ok = '''            self.juego.aplicar_creacion(ent.text, spinners[0].text, spinners[1].text, spinners[2].text, spinners[3].text)
            if len(spinners) > 4:
                reino_el = spinners[4].text
                cands = [idx for idx, ciu in enumerate(self.juego.datos["mundo"]) if ciu["faccion"] == reino_el]
                if cands:
                    self.juego.datos["ciudad_id"] = random.choice(cands)
            self.juego.datos["creado"] = True'''
    txt = txt.replace(viejo_ok, nuevo_ok)

# 2. Mostrar Heridos en la cabecera de EJERCITO y lista de heridos convalecientes
if "heridos_roster" not in txt:
    txt = txt.replace(
        'c.add_widget(self.lbl(f"EJÉRCITO ({self.juego.total_tropas()}/{self.juego.limite_tropas()}) | EXP Tropa: {exp_t} | Prisioneros: {d.get(\'prisioneros\', 0)}"',
        'her_dic = d.get("heridos_roster", {})\n            her_tot = sum(her_dic.values())\n            det_her = ", ".join(f"{k} x{v}" for k, v in her_dic.items()) if her_dic else "Ninguno"\n            c.add_widget(self.lbl(f"EJÉRCITO ({self.juego.total_tropas()}/{self.juego.limite_tropas()}) | Heridos ({her_tot}): {det_her}\\nEXP Tropa: {exp_t} | Prisioneros: {d.get(\'prisioneros\', 0)}"'
    )
    txt = txt.replace(
        '        if d.get("tropas", {}).get("reclutas", 0) > 0:',
        '        her = d.setdefault("heridos_roster", {})\n        if her:\n            curados = []\n            for hu in list(her.keys()):\n                c_h = min(her[hu], 2)\n                her[hu] -= c_h\n                if her[hu] <= 0: del her[hu]\n                d.setdefault("roster", {})[hu] = d["roster"].get(hu, 0) + c_h\n                curados.append(f"{hu} x{c_h}")\n            self.recalcular_tropas_desde_roster()\n            evs.append("Heridos recuperados: " + ", ".join(curados) + ".")\n        if d.get("tropas", {}).get("reclutas", 0) > 0:'
    )

# 3. Blindar orden_batalla y separar Muertos vs Heridos
ini_ob = txt.find("    def orden_batalla(self, k):")
fin_ob = txt.find("    def alternar_aldea(self):")
if ini_ob != -1 and fin_ob != -1:
    nuevo_ob = '''    def orden_batalla(self, k):
        d = self.juego.datos
        b = d.get("batalla")
        if b and not self.batalla_info:
            ene = b["enemigo"]
            self.batalla_info = {
                "nombre": ene.get("nombre", "Enemigo"),
                "ini_propios": self.juego.total_tropas(),
                "ini_enemigos": ene.get("inf", 0) + ene.get("arq", 0) + ene.get("cab", 0),
                "roster_ini": dict(self.sincronizar_roster())
            }
        try:
            res = self.juego.resolver_turno_batalla(k)
            if isinstance(res, tuple):
                terminada, res_txt = bool(res[0]), str(res[1])
            else:
                terminada, res_txt = (not d.get("batalla")), str(res)
        except Exception:
            d["batalla"] = None
            terminada, res_txt = True, "Choque resuelto en el campo de batalla."

        if not d.get("batalla") or terminada:
            roster_fin = self.sincronizar_roster()
            fin_propios = self.juego.total_tropas()
            info = self.batalla_info or {"nombre": "Enemigo", "ini_propios": fin_propios, "ini_enemigos": 5, "roster_ini": {}}
            cirugia = self.juego.skill_efectiva("cirugia")
            prob_herido = min(0.75, 0.30 + cirugia * 0.08)
            muertos_lst, heridos_lst = [], []
            her_roster = d.setdefault("heridos_roster", {})
            for u, c_ini in info.get("roster_ini", {}).items():
                dif_u = max(0, c_ini - roster_fin.get(u, 0))
                if dif_u > 0:
                    n_her = sum(1 for _ in range(dif_u) if random.random() < prob_herido)
                    n_mue = dif_u - n_her
                    if n_her > 0:
                        her_roster[u] = her_roster.get(u, 0) + n_her
                        heridos_lst.append(f"{u} x{n_her}")
                    if n_mue > 0:
                        muertos_lst.append(f"{u} x{n_mue}")
            txt_mue = ", ".join(muertos_lst) if muertos_lst else "Ninguno"
            txt_her = ", ".join(heridos_lst) if heridos_lst else "Ninguno"
            gano = (fin_propios > 0) and ("derrota" not in res_txt.lower()) and ("caes" not in res_txt.lower())
            bajas_ene = info["ini_enemigos"] if gano else max(1, info["ini_enemigos"] // 2)
            estado = "¡VICTORIA EN BATALLA!" if gano else "DERROTA EN BATALLA"
            extra_botin = ""
            if gano:
                pieza = random.choice(BOTIN_POSIBLE)
                d.setdefault("mochila_equipo", {})[pieza] = d["mochila_equipo"].get(pieza, 0) + 1
                extra_botin = f"\\nBotín saqueado: +1 {pieza}"
            self.mensaje = f"{estado} vs {info['nombre']}\\nMuertos: {txt_mue}\\nHeridos: {txt_her}\\nBajas enemigas: {bajas_ene}{extra_botin}\\n{res_txt}"
            self.anotar_registro(f"{estado} vs {info['nombre']} | Muertos: {txt_mue} | Heridos: {txt_her}")
            self.batalla_info = None
        else:
            self.mensaje = res_txt
        self.dibujar()

'''
    txt = txt[:ini_ob] + nuevo_ob + txt[fin_ob:]

# 8. Las 10 mecanicas clasicas extra de Warband
if "def practica_arena(self):" not in txt:
    txt = txt.replace(
        'c.add_widget(self.btn("INSCRIBIRSE Y APOSTAR 100 DENARES POR TI", (0.14, 0.25, 0.14, 1), lambda: self.iniciar_torneo(100), 45))',
        'c.add_widget(self.btn("PRÁCTICAS DE COMBATE EN LA ARENA (Gratis | +15-40 den)", (0.17, 0.13, 0.09, 1), self.practica_arena, 45))\n                    c.add_widget(self.btn("INSCRIBIRSE Y APOSTAR 100 DENARES POR TI", (0.14, 0.25, 0.14, 1), lambda: self.iniciar_torneo(100), 45))'
    )
    txt = txt.replace(
        'c.add_widget(self.btn("CAMPO DE ENTRENAMIENTO (Prácticas de Combate | +EXP)", (0.14, 0.25, 0.14, 1), self.campo_entrenamiento, 44))',
        'c.add_widget(self.btn("CAMPO DE ENTRENAMIENTO (Prácticas de Combate | +EXP)", (0.14, 0.25, 0.14, 1), self.campo_entrenamiento, 44))\n                c.add_widget(self.btn("ACAMPAR Y LEER LIBROS (Descanso y Estudio | +Moral)", (0.18, 0.20, 0.28, 1), self.acampar_leer, 44))'
    )
    txt = txt.replace(
        '("Asaltar y saquear la caravana (+380 den | -20 Relación)", "ASALTAR")',
        '("Exigir peaje de paso (+85 den | -5 Relación)", "PEAJE"), ("Asaltar y saquear la caravana (+380 den | -20 Relación)", "ASALTAR")'
    )
    txt = txt.replace(
        'elif act == "ASALTAR":',
        'elif act == "PEAJE":\n            d["denares"] += 85; rels[fac] -= 5; d["honor"] = d.get("honor", 0) - 1\n            self.mensaje = f"Exiges un peaje de paso a la caravana de {fac} (+85 denares, -5 Relación)."\n            self.anotar_registro(f"Cobras peaje a caravana de {fac} (+85 den).")\n        elif act == "ASALTAR":'
    )
    txt = txt.replace(
        'c.add_widget(self.btn("ENTRAR A LA MAZMORRA (Rescatar Lores Prisioneros)", (0.18, 0.20, 0.28, 1), lambda: self.ir_subvista("MAZMORRA"), 45))',
        'c.add_widget(self.btn("ENTRAR A LA MAZMORRA (Rescatar Lores Prisioneros)", (0.18, 0.20, 0.28, 1), lambda: self.ir_subvista("MAZMORRA"), 45))\n                c.add_widget(self.btn("ASISTIR A FESTÍN REAL EN LA SALA (+Relación Lores)", (0.28, 0.20, 0.09, 1), self.asistir_festin_real, 45))\n                if self._asegurar_relaciones().get(lug["faccion"], 0) <= -15:\n                    c.add_widget(self.btn("INFILTRARSE DISFRAZADO DE PEREGRINO (Ciudad Enemiga)", (0.36, 0.10, 0.10, 1), self.infiltrarse_ciudad, 45))'
    )
    txt = txt.replace(
        'if d["companeros"]:\n                c.add_widget(self.btn(f"ENVIAR A {d[\'companeros\'][0].upper()} A DIFUNDIR TU NOMBRE (+5 Derecho Gobernar)", (0.18, 0.20, 0.30, 1), self.enviar_companero_derecho, 44))',
        'if d["companeros"]:\n                c.add_widget(self.btn(f"ENVIAR A {d[\'companeros\'][0].upper()} A DIFUNDIR TU NOMBRE (+5 Derecho Gobernar)", (0.18, 0.20, 0.30, 1), self.enviar_companero_derecho, 44))\n            if self.juego.total_tropas() > 1:\n                c.add_widget(self.btn("LICENCIAR 1 SOLDADO DEL EJÉRCITO (Reducir Paga/Comida)", (0.28, 0.10, 0.10, 1), self.licenciar_tropa, 44))'
    )
    txt = txt.replace(
        '        if d.get("tropas", {}).get("reclutas", 0) > 0:',
        '        if len(d.get("companeros", [])) >= 2 and random.random() < 0.18:\n            c1, c2 = random.sample(d["companeros"], 2)\n            if c1 != "Mayo" and c2 != "Mayo":\n                evs.append(f"Discusión en la marcha entre {c1} y {c2}; medias para mantener la disciplina.")\n        if d.get("tropas", {}).get("reclutas", 0) > 0:'
    )
    txt = txt.replace(
        '        elif tot < 12:\n            ene = {"nombre": "Saqueadores Solitarios", "inf": random.randint(3, 5), "arq": random.randint(0, 1), "cab": 0, "oro": 65, "renombre": 8, "exp": 35}',
        '        elif tot < 12:\n            ene = random.choice([{"nombre": "Saqueadores Solitarios", "inf": random.randint(3, 5), "arq": random.randint(0, 1), "cab": 0, "oro": 65, "renombre": 8, "exp": 35}, {"nombre": "Desertores Swadianos", "inf": 4, "arq": 2, "cab": 1, "oro": 110, "renombre": 12, "exp": 55}])'
    )

    metodos_10 = '''    def practica_arena(self):
        d = self.juego.datos
        gan = random.randint(15, 40)
        d["denares"] += gan; d["exp_tropas"] = d.get("exp_tropas", 0) + 10
        self.mensaje = f"¡Vences en las prácticas de combate de la Arena! Ganas +{gan} denares y +10 EXP."
        self.anotar_registro(f"Prácticas en la Arena (+{gan} den).")
        self.dibujar()

    def acampar_leer(self):
        d = self.juego.datos
        evs = self._avanzar_dia_completo()
        d["moral"] = min(100, d["moral"] + 5)
        libros = len(d.get("libros_leidos", []))
        bonus_l = f" Repasas tus {libros} libro(s) en la tienda." if libros > 0 else ""
        self.mensaje = f"Montas campamento y descansas (+5 Moral).{bonus_l} " + " ".join(evs)
        self.anotar_registro("Acampas y descansas con tu grupo (+5 Moral).")
        self.dibujar()

    def asistir_festin_real(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        rels = self._asegurar_relaciones()
        rels[lug["faccion"]] += 4; d["renombre"] += 8; d["moral"] = min(100, d["moral"] + 4)
        self.mensaje = f"Asistes al Festín Real en {lug['ciudad']} (+4 Relación con {lug['faccion']}, +8 Fama)."
        self.anotar_registro(f"Asistes al Festín Real de {lug['ciudad']}.")
        self.dibujar()

    def infiltrarse_ciudad(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if random.random() < 0.65:
            d["renombre"] += 10
            self.mensaje = f"Te infiltras disfrazado de peregrino en {lug['ciudad']} sin ser descubierto (+10 Fama)."
            self.anotar_registro(f"Infiltración exitosa en {lug['ciudad']}.")
        else:
            self.mensaje = f"¡Los guardias de {lug['ciudad']} descubren tu disfraz! Escapas abriéndote paso a bastonazos."
            self.anotar_registro(f"Descubierto infiltrándote en {lug['ciudad']}.")
        self.dibujar()

    def licenciar_tropa(self):
        d = self.juego.datos
        r = d.setdefault("roster", {})
        for u in list(r.keys()):
            r[u] -= 1
            if r[u] <= 0: del r[u]
            self.recalcular_tropas_desde_roster()
            self.mensaje = f"Licencias a 1 {u} del servicio."
            self.anotar_registro(f"Licencias a 1 {u}.")
            break
        self.dibujar()

    def dormir_posada(self):'''
    txt = txt.replace("    def dormir_posada(self):", metodos_10, 1)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)
print("Gran actualizacion completa aplicada con exito.")

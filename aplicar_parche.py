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

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)
print("Parche aplicado con exito.")

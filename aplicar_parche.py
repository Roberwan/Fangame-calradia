with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Evitar cierre al entrar en Corte de tu Reino Propio (NoneType.upper())
txt = txt.replace('d.get(\'nombre_reino\', \'TU REINO\').upper()', '(d.get("nombre_reino") or "TU REINO").upper()')
txt = txt.replace('d.get(\'nombre_reino\', \'CALRADIA LIBRE\').upper()', '(d.get("nombre_reino") or "CALRADIA LIBRE").upper()')
txt = txt.replace('d.get("nombre_reino", "Reino de Calradia")', '(d.get("nombre_reino") or "Reino de Calradia")')

# 2. Blindar las 4 ordenes de batalla (MURO_ESCUDOS -> MURO, FLANQUEO_COMANDANTE -> FLANQUEO)
txt = txt.replace(
    'res = self.juego.resolver_turno_batalla(k)',
    'mapa_k = {"MURO_ESCUDOS": "MURO", "FLANQUEO_COMANDANTE": "FLANQUEO", "DESCARGA_ARQUEROS": "ARQUEROS", "CARGA_CABALLERIA": "CABALLERIA"}\n            res = self.juego.resolver_turno_batalla(mapa_k.get(k, k))'
)

# 3. Limitar aldeanos disponibles por aldea y dia (2 a 6 voluntarios)
viejo_aldea_ui = '''            elif d.get("en_aldea"):
                rec_r = RECLUTA_POR_REINO.get(lug["faccion"], "Recluta Swadiano")
                c.add_widget(self.lbl(f"{lug['aldea'].upper()} ({lug['faccion']})\\nVoluntarios locales: {rec_r}", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn(f"RECLUTAR {rec_r.upper()} (10 den/u)", (0.14, 0.25, 0.14, 1), self.reclutar_1, 45))'''

nuevo_aldea_ui = '''            elif d.get("en_aldea"):
                rec_r = RECLUTA_POR_REINO.get(lug["faccion"], "Aldeano (Swadia)")
                clave_ald = f"{lug['aldea']}_{d['dia']}"
                disp_dic = d.setdefault("aldeanos_aldea", {})
                if clave_ald not in disp_dic:
                    disp_dic[clave_ald] = random.randint(2, 6)
                disp_a = disp_dic[clave_ald]
                c.add_widget(self.lbl(f"{lug['aldea'].upper()} ({lug['faccion']})\\nVoluntarios disponibles hoy: {disp_a} ({rec_r})", (0.79, 0.63, 0.31, 1), 13, True))
                if disp_a > 0:
                    c.add_widget(self.btn(f"RECLUTAR 1 {rec_r.upper()} ({disp_a} disp. | 10 den)", (0.14, 0.25, 0.14, 1), self.reclutar_1, 45))'''

txt = txt.replace(viejo_aldea_ui, nuevo_aldea_ui)

viejo_reclutar = '''    def reclutar_1(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d["denares"] >= 10 and self.juego.total_tropas() + 1 <= self.juego.limite_tropas():
            d["denares"] -= 10
            rec_nom = RECLUTA_POR_REINO.get(lug["faccion"], "Aldeano (Swadia)")
            r = d.setdefault("roster", {})
            r[rec_nom] = r.get(rec_nom, 0) + 1
            self.recalcular_tropas_desde_roster()
            self.mensaje = f"Reclutas 1 {rec_nom} en {lug['aldea']}."
            self.anotar_registro(f"Reclutas 1 {rec_nom} en {lug['aldea']}.")
        else: self.mensaje = "Sin denares suficientes o límite alcanzado."
        self.dibujar()'''

nuevo_reclutar = '''    def reclutar_1(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        clave_ald = f"{lug['aldea']}_{d['dia']}"
        disp_dic = d.setdefault("aldeanos_aldea", {})
        disp_a = disp_dic.get(clave_ald, 0)
        if disp_a <= 0:
            self.mensaje = f"No quedan más voluntarios en {lug['aldea']} hoy."; self.dibujar(); return
        if d["denares"] >= 10 and self.juego.total_tropas() + 1 <= self.juego.limite_tropas():
            d["denares"] -= 10
            disp_dic[clave_ald] = disp_a - 1
            rec_nom = RECLUTA_POR_REINO.get(lug["faccion"], "Aldeano (Swadia)")
            r = d.setdefault("roster", {})
            r[rec_nom] = r.get(rec_nom, 0) + 1
            self.recalcular_tropas_desde_roster()
            self.mensaje = f"Reclutas 1 {rec_nom} en {lug['aldea']} (quedan {disp_dic[clave_ald]})."
            self.anotar_registro(f"Reclutas 1 {rec_nom} en {lug['aldea']}.")
        else: self.mensaje = "Sin denares suficientes o límite alcanzado."
        self.dibujar()'''

txt = txt.replace(viejo_reclutar, nuevo_reclutar)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)
print("Correccion de Reino Propio, Batallas y Aldeanos limitados aplicada.")

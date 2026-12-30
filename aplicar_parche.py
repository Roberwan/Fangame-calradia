with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Arreglar vista de la Aldea (2 a 6 voluntarios garantizados al entrar)
ini_ald = txt.find('            elif d.get("en_aldea"):')
fin_ald = txt.find('                c.add_widget(self.btn("ANCIANO DE LA ALDEA:')
if fin_ald == -1:
    fin_ald = txt.find('                c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA"')

if ini_ald != -1 and fin_ald != -1:
    nuevo_ald = '''            elif d.get("en_aldea"):
                rec_r = RECLUTA_POR_REINO.get(lug["faccion"], "Aldeano (Swadia)")
                clave_ald = f"{lug['aldea']}_{d['dia']}"
                disp_dic = d.setdefault("aldeanos_aldea", {})
                if clave_ald not in disp_dic:
                    disp_dic[clave_ald] = random.randint(2, 6)
                disp_a = disp_dic[clave_ald]
                c.add_widget(self.lbl(f"{lug['aldea'].upper()} ({lug['faccion']})\\nVoluntarios disponibles hoy: {disp_a} ({rec_r})", (0.79, 0.63, 0.31, 1), 13, True))
                if disp_a > 0:
                    c.add_widget(self.btn(f"RECLUTAR 1 {rec_r.upper()} ({disp_a} disp. | 10 den)", (0.14, 0.25, 0.14, 1), self.reclutar_1, 45))
                else:
                    c.add_widget(self.lbl("No quedan más voluntarios en esta aldea hoy. Vuelve mañana o duerme en la posada.", (0.75, 0.70, 0.62, 1), 12))
'''
    txt = txt[:ini_ald] + nuevo_ald + txt[fin_ald:]

# 2. Arreglar reclutar_1 para inicializar si no existe clave_ald
ini_rec = txt.find('    def reclutar_1(self):')
fin_rec = txt.find('    def seleccionar_mejora(self, unidad):')
if ini_rec != -1 and fin_rec != -1:
    nuevo_rec = '''    def reclutar_1(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        clave_ald = f"{lug['aldea']}_{d['dia']}"
        disp_dic = d.setdefault("aldeanos_aldea", {})
        if clave_ald not in disp_dic:
            disp_dic[clave_ald] = random.randint(2, 6)
        disp_a = disp_dic[clave_ald]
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
        else:
            self.mensaje = "Sin denares suficientes o límite de tropas alcanzado."
        self.dibujar()

'''
    txt = txt[:ini_rec] + nuevo_rec + txt[fin_rec:]

# 3. Poner el boton de la POSADA directamente visible en el menu principal de la Ciudad
if "POSADA: PASAR LA NOCHE EN LA CIUDAD" not in txt:
    txt = txt.replace(
        'c.add_widget(self.btn("ENTRAR A LA TABERNA',
        'c.add_widget(self.btn("POSADA: PASAR LA NOCHE EN LA CIUDAD (25 den | Renovar todo)", (0.15, 0.22, 0.32, 1), self.dormir_posada, 45))\n                c.add_widget(self.btn("ENTRAR A LA TABERNA'
    )

# 4. Bloquear contratacion infinita de mercenarios en la Taberna (1 sola vez por dia y ciudad)
ini_pm = txt.find('                pool_merc = [')
fin_pm = txt.find('                disponibles = [cp for cp in COMPANEROS_DB')
if ini_pm != -1 and fin_pm != -1:
    nuevo_pm = '''                pool_merc = [("Espadachín Mercenario", 3, 95), ("Ballestero Mercenario", 3, 105), ("Caballería Mercenaria", 2, 140), ("Lancero Rhodok", 3, 90), ("Arquero Sarraní", 3, 95), ("Escudero Swadiano", 2, 150), ("Guerrero Nord", 3, 100), ("Arquero Vaegir", 3, 100), ("Jinete Khergit", 2, 135)]
                contratados_hoy = d.setdefault("merc_contratados", [])
                for nom_m, cant_m, costo_m in (pool_merc[semilla % len(pool_merc)], pool_merc[(semilla + 4) % len(pool_merc)]):
                    clave_m = f"{lug['ciudad']}_{d['dia']}_{nom_m}"
                    if clave_m not in contratados_hoy:
                        c.add_widget(self.btn(f"CONTRATAR {cant_m} {nom_m.upper()} ({costo_m} den)", (0.14, 0.25, 0.14, 1), lambda nm=nom_m, cm=cant_m, pr=costo_m: self.contratar_mercenarios(nm, cm, pr), 44))
'''
    txt = txt[:ini_pm] + nuevo_pm + txt[fin_pm:]

ini_cm = txt.find('    def contratar_mercenarios(self, nom, cant, costo):')
fin_cm = txt.find('    def contratar_comp(self, comp):')
if ini_cm != -1 and fin_cm != -1:
    nuevo_cm = '''    def contratar_mercenarios(self, nom, cant, costo):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        clave_m = f"{lug['ciudad']}_{d['dia']}_{nom}"
        contratados_hoy = d.setdefault("merc_contratados", [])
        if clave_m in contratados_hoy:
            self.mensaje = "Ya has contratado a este grupo de mercenarios hoy."; self.dibujar(); return
        if d["denares"] >= costo and self.juego.total_tropas() + cant <= self.juego.limite_tropas():
            d["denares"] -= costo
            contratados_hoy.append(clave_m)
            r = d.setdefault("roster", {})
            r[nom] = r.get(nom, 0) + cant
            self.recalcular_tropas_desde_roster()
            self.mensaje = f"Contratas {cant} {nom} por {costo} denares."
            self.anotar_registro(f"Contratas {cant} {nom} ({costo} den).")
        else:
            self.mensaje = "Sin denares o sin espacio en el ejército."
        self.dibujar()

'''
    txt = txt[:ini_cm] + nuevo_cm + txt[fin_cm:]

# 5. Cambiar "Pedir informes y seguir marcha" por "Seguir la marcha"
txt = txt.replace("Pedir informes y seguir marcha", "Seguir la marcha")

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)
print("Todo aplicado: Aldeanos (2-6), Posada, Mercenarios limitados y Seguir la marcha.")

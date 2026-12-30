import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 1. Corregir los 2 SyntaxError de comillas dobles dentro de f-string
txt = txt.replace('f"CORTE REAL DE {(d.get("nombre_reino") or "TU REINO").upper()}"', 'f"CORTE REAL DE {(d.get(\'nombre_reino\') or \'TU REINO\').upper()}"')
txt = txt.replace('f"CORTE REAL DE {(d.get("nombre_reino") or "CALRADIA LIBRE").upper()}\\n', 'f"CORTE REAL DE {(d.get(\'nombre_reino\') or \'CALRADIA LIBRE\').upper()}\\n')

# 2. Cortejo cada 5 dias, tope 100 y boda a 80+
txt = txt.replace('if rel_d >= 25 and not d.get("conyuge"):', 'if rel_d >= 80 and not d.get("conyuge"):')
txt = txt.replace(
    'c.add_widget(self.btn(f"VISITAR A {dama.upper()} (Afecto: {rel_d})", (0.28, 0.18, 0.08, 1), self.cortejar_dama, 45))',
    'ult_vis = d.setdefault("ultima_visita_dama", {}).get(dama, -99)\n                if d["dia"] - ult_vis >= 5:\n                    c.add_widget(self.btn(f"VISITAR A {dama.upper()} (Afecto: {rel_d}/100)", (0.28, 0.18, 0.08, 1), self.cortejar_dama, 45))\n                else:\n                    faltan = 5 - (d["dia"] - ult_vis)\n                    c.add_widget(self.lbl(f"{dama} recibirá visitas de nuevo en {faltan} día(s).", (0.75, 0.70, 0.62, 1), 12))'
)
txt = txt.replace(
    'rels_d[dama] = rels_d.get(dama, 0) + 5\n        self.mensaje = f"Conversas con {dama} en la corte (+5 Afecto -> {rels_d[dama]})."',
    'rels_d[dama] = min(100, rels_d.get(dama, 0) + 5)\n        d.setdefault("ultima_visita_dama", {})[dama] = d["dia"]\n        self.mensaje = f"Conversas con {dama} en la corte (+5 Afecto -> {rels_d[dama]}/100)."'
)
txt = txt.replace('rels_d[dama] = rels_d.get(dama, 0) + 10', 'rels_d[dama] = min(100, rels_d.get(dama, 0) + 10)')
txt = txt.replace('rels_d[dama] = rels_d.get(dama, 0) + 15', 'rels_d[dama] = min(100, rels_d.get(dama, 0) + 15)')

# 3. Ascenso masivo de tropas (1 o todos los posibles) en EJERCITO
viejo_menu_asc = '''                for dest in info_u.get("opciones", []):
                    cat_d = ARBOL_TROPAS.get(dest, {}).get("cat", "").upper()
                    c.add_widget(self.btn(f"ASCENDER A {dest.upper()} [{cat_d}]", (0.14, 0.25, 0.14, 1), lambda o=u_sel, dst=dest: self.confirmar_ascenso(o, dst), 45))'''
nuevo_menu_asc = '''                disp_u = roster.get(u_sel, 0)
                c_u = max(1, info_u.get("costo", 20))
                e_u = max(1, info_u.get("exp", 20))
                max_pos = min(disp_u, d["denares"] // c_u, d.get("exp_tropas", 0) // e_u)
                for dest in info_u.get("opciones", []):
                    cat_d = ARBOL_TROPAS.get(dest, {}).get("cat", "").upper()
                    c.add_widget(self.btn(f"ASCENDER 1 -> {dest.upper()} [{cat_d}]", (0.14, 0.25, 0.14, 1), lambda o=u_sel, dst=dest: self.confirmar_ascenso(o, dst, 1), 44))
                    if max_pos > 1:
                        c.add_widget(self.btn(f"ASCENDER TODOS (x{max_pos}) -> {dest.upper()} ({max_pos*c_u}d | {max_pos*e_u}EXP)", (0.20, 0.34, 0.16, 1), lambda o=u_sel, dst=dest, n=max_pos: self.confirmar_ascenso(o, dst, n), 44))'''
txt = txt.replace(viejo_menu_asc, nuevo_menu_asc)

viejo_conf_asc = '''    def confirmar_ascenso(self, origen, destino):
        d = self.juego.datos
        roster = d.setdefault("roster", {})
        info_u = ARBOL_TROPAS.get(origen, {})
        costo, exp_req = info_u.get("costo", 20), info_u.get("exp", 20)
        if roster.get(origen, 0) > 0 and d["denares"] >= costo and d.get("exp_tropas", 0) >= exp_req:
            d["denares"] -= costo
            d["exp_tropas"] -= exp_req
            roster[origen] -= 1
            if roster[origen] <= 0: del roster[origen]
            roster[destino] = roster.get(destino, 0) + 1
            self.unidad_mejorar = None
            self.sincronizar_roster()
            self.mensaje = f"¡{origen} asciende a {destino}!"
            self.anotar_registro(f"Asciendes {origen} -> {destino}.")'''
nuevo_conf_asc = '''    def confirmar_ascenso(self, origen, destino, cantidad=1):
        d = self.juego.datos
        roster = d.setdefault("roster", {})
        info_u = ARBOL_TROPAS.get(origen, {})
        c_u, e_u = info_u.get("costo", 20), info_u.get("exp", 20)
        n = min(cantidad, roster.get(origen, 0))
        costo, exp_req = c_u * n, e_u * n
        if n > 0 and d["denares"] >= costo and d.get("exp_tropas", 0) >= exp_req:
            d["denares"] -= costo
            d["exp_tropas"] -= exp_req
            roster[origen] -= n
            if roster[origen] <= 0: del roster[origen]
            roster[destino] = roster.get(destino, 0) + n
            self.unidad_mejorar = None
            self.recalcular_tropas_desde_roster()
            self.mensaje = f"¡{origen} x{n} asciende a {destino}!"
            self.anotar_registro(f"Asciendes {origen} x{n} -> {destino}.")'''
txt = txt.replace(viejo_conf_asc, nuevo_conf_asc)

# 4. Añadir los 5 metodos que estaban en los botones pero faltaban en la clase
if "def dormir_posada(self):" not in txt:
    metodos_faltantes = '''    def dormir_posada(self):
        d = self.juego.datos
        if d["denares"] < 25:
            self.mensaje = "Necesitas 25 denares para alquilar una habitación."; self.dibujar(); return
        d["denares"] -= 25; d["moral"] = min(100, d["moral"] + 3)
        evs = self._avanzar_dia_completo()
        her = d.setdefault("heridos_roster", {})
        if her:
            for hu in list(her.keys()):
                c_h = min(her[hu], 2)
                her[hu] -= c_h
                if her[hu] <= 0: del her[hu]
                d.setdefault("roster", {})[hu] = d["roster"].get(hu, 0) + c_h
            self.recalcular_tropas_desde_roster()
        self.mensaje = "Pasas la noche en la posada (+3 Moral). Taberna y mercado renovados. " + " ".join(evs)
        self.anotar_registro("Duermes en la posada.")
        self.dibujar()

    def practica_arena(self):
        d = self.juego.datos
        gan = random.randint(15, 40)
        d["denares"] += gan; d["exp_tropas"] = d.get("exp_tropas", 0) + 10
        self.mensaje = f"¡Vences en las prácticas de combate de la Arena! Ganas +{gan} denares y +10 EXP."
        self.anotar_registro(f"Prácticas en la Arena (+{gan} den).")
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

    def ronda_taberna(self):'''
    txt = txt.replace("    def ronda_taberna(self):", metodos_faltantes, 1)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("TODO CORREGIDO Y VERIFICADO SIN ERRORES DE SINTAXIS.")

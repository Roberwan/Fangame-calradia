import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 0. Importar mapa_completo_calradia
if "from mapa_completo_calradia import" not in txt:
    txt = txt.replace(
        "from arbol_tropas import",
        "from mapa_completo_calradia import PUERTOS_CALRADIA, CASTILLOS_Y_ALDEAS, MERCANCIAS_PUERTO\nfrom arbol_tropas import"
    )

# 1. Cambiar texto de licenciar tropa
txt = txt.replace("LICENCIAR 1 SOLDADO DEL EJÉRCITO", "DESPEDIR / PRESCINDIR DE 1 SOLDADO DEL EJÉRCITO")

# 2. Puerto Maritimo en las 8 ciudades costeras y Duelo singular contra Nobles en el Castillo
txt = txt.replace(
    'c.add_widget(self.btn("ENTRAR A LA TABERNA',
    'if lug["ciudad"] in PUERTOS_CALRADIA:\n                    c.add_widget(self.btn("MUELLE Y PUERTO MARÍTIMO (Zarpar / Comercio Ultramar)", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))\n                c.add_widget(self.btn("ENTRAR A LA TABERNA'
)

txt = txt.replace(
    'c.add_widget(self.btn("PEDIR MISIÓN AL SEÑOR DEL CASTILLO"',
    'c.add_widget(self.btn("RETAR AL NOBLE A UN DUELO SINGULAR (1 vs 1 | +Fama / +Honor)", (0.36, 0.12, 0.12, 1), self.duelo_singular_noble, 45))\n                c.add_widget(self.btn("PEDIR MISIÓN AL SEÑOR DEL CASTILLO"'
)

# 3. Ampliar FORTALEZAS con los 48 Castillos y sus 88 Aldeas + subvista PUERTO
viejo_fort = '''            elif self.subvista == "FORTALEZAS":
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
                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))'''

nuevo_fort = '''            elif self.subvista == "FORTALEZAS":
                lista_f = CASTILLOS_Y_ALDEAS.get(self.reino_viaje, [])
                conq_f = d.setdefault("fortalezas_jugador", [])
                ald_conq = d.setdefault("aldeas_conquistadas", [])
                c.add_widget(self.lbl(f"CASTILLOS Y ALDEAS ({self.reino_viaje.upper()}):", (0.79, 0.63, 0.31, 1), 13, True))
                for item_c in lista_f:
                    cf = item_c["castillo"]
                    dueno_txt = "TU CASTILLO" if cf in conq_f else self.reino_viaje
                    c.add_widget(self.btn(f"ASEDIAR {cf.upper()} ({dueno_txt})", (0.36, 0.10, 0.10, 1), lambda nom_f=cf: self.asediar_fortaleza(nom_f), 44))
                    for ald_c in item_c.get("aldeas", []):
                        est_a = " [TU ALDEA]" if ald_c in ald_conq else ""
                        c.add_widget(self.btn(f"   ALDEA DE {ald_c.upper()}{est_a} (Reclutar / Saquear)", (0.17, 0.13, 0.09, 1), lambda na=ald_c, rf=self.reino_viaje: self.visitar_aldea_castillo(na, rf), 40))
                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))
            elif self.subvista == "PUERTO":
                c.add_widget(self.lbl(f"PUERTO MARÍTIMO DE {lug['ciudad'].upper()}\\nZarpa hacia otros puertos costeros o comercia mercancías de ultramar:", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                for pr_m, val_m in MERCANCIAS_PUERTO.items():
                    ten = d["inventario"].get(pr_m, 0)
                    c.add_widget(self.btn(f"COMPRAR {pr_m.upper()} ({val_m} den | Tienes: {ten})", (0.14, 0.25, 0.14, 1), lambda p=pr_m, v=val_m: self.comprar_prod(p, v), 42))
                    if ten > 0:
                        c.add_widget(self.btn(f"VENDER {pr_m.upper()} (+{int(val_m*1.35)} den)", (0.29, 0.22, 0.10, 1), lambda p=pr_m, v=int(val_m*1.35): self.vender_prod(p, v), 42))
                for p_dest in PUERTOS_CALRADIA:
                    if p_dest != lug["ciudad"]:
                        c.add_widget(self.btn(f"ZARPAR A PUERTO DE {p_dest.upper()} (40 den | Viaje rápido)", (0.12, 0.24, 0.34, 1), lambda pd=p_dest: self.zarpar_puerto(pd), 43))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))'''

txt = txt.replace(viejo_fort, nuevo_fort)
# 4. Aldea conquistada tras saquearla: ingresos semanales, guarnicion y contraataque del antiguo dueno
txt = txt.replace(
    '        saq_dic[lug["aldea"]] = d["dia"]',
    '        saq_dic[lug["aldea"]] = d["dia"]\n        if lug["aldea"] not in d.setdefault("aldeas_conquistadas", []):\n            d["aldeas_conquistadas"].append(lug["aldea"])\n            d.setdefault("duenos_anteriores_aldea", {})[lug["aldea"]] = lug["faccion"]'
)

txt = txt.replace(
    '            molinos = len(d.get("molinos_aldeas", []))',
    '            ald_prop = d.get("aldeas_conquistadas", [])\n            if ald_prop:\n                renta_a = len(ald_prop) * 140\n                d["denares"] += renta_a\n                evs.append(f"Tributos de tus aldeas ({len(ald_prop)}): +{renta_a} denares.")\n                guarn_a = d.setdefault("guarnicion_aldeas", {})\n                for ap in list(ald_prop):\n                    if random.random() < 0.22:\n                        ant_f = d.get("duenos_anteriores_aldea", {}).get(ap, "el Reino rival")\n                        g_act = guarn_a.get(ap, 0)\n                        if g_act >= 6:\n                            guarn_a[ap] = g_act - 2\n                            evs.append(f"¡Tu guarnición rechaza un ataque de {ant_f} en {ap} (-2 guardias)!")\n                        else:\n                            ald_prop.remove(ap)\n                            guarn_a[ap] = 0\n                            evs.append(f"¡ALERTA! {ant_f} ha reconquistado {ap} por falta de guarnición.")\n            molinos = len(d.get("molinos_aldeas", []))'
)

txt = txt.replace(
    'c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA (+10 Moral | Inaccesible 12d)", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))',
    'if lug["aldea"] in d.get("aldeas_conquistadas", []):\n                    g_ald = d.setdefault("guarnicion_aldeas", {}).get(lug["aldea"], 0)\n                    c.add_widget(self.lbl(f"ALDEA BAJO TU DOMINIO (Guarnición: {g_ald} | +140 den/sem)", (0.55, 0.90, 0.55, 1), 12, True))\n                    c.add_widget(self.btn("DEJAR +5 SOLDADOS DE GUARNICIÓN EN LA ALDEA", (0.14, 0.25, 0.14, 1), self.guarnicionar_aldea_propia, 44))\n                c.add_widget(self.btn("SAQUEAR Y ADUEÑARSE DE LA ALDEA (+10 Moral | Inaccesible 12d)", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))'
)
# 5. Metodos nuevos: duelo singular, guarnicion de aldea, zarpar en puerto y visitar aldeas de castillos
metodos_finales = '''    def duelo_singular_noble(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        lord = LORES_POR_CIUDAD.get(lug["ciudad"], "el Señor del Castillo")
        ult_d = d.setdefault("ultimo_duelo_noble", {}).get(lord, -99)
        if d["dia"] - ult_d < 7:
            self.mensaje = f"{lord} aún se recupera de vuestro último duelo (espera {7 - (d['dia'] - ult_d)} día(s))."
            self.dibujar()
            return
        d["ultimo_duelo_noble"][lord] = d["dia"]
        poder_j = d.get("stats", {}).get("fuerza", 5) * 2 + d.get("stats", {}).get("agilidad", 5) + self.bono_equipo_heroe()
        poder_n = random.randint(14, 24)
        if poder_j >= poder_n:
            d["renombre"] += 22
            d["honor"] = d.get("honor", 0) + 3
            d["denares"] += 150
            self.mensaje = f"¡VENCES A {lord.upper()} EN DUELO SINGULAR! (+22 Fama, +3 Honor y +150 denares de apuesta)."
            self.anotar_registro(f"Vences a {lord} en duelo singular (+22 Fama).")
        else:
            d["renombre"] = max(0, d.get("renombre", 0) - 5)
            self.mensaje = f"{lord} te desarma en el duelo singular. Ganas experiencia en combate (-5 Fama)."
            self.anotar_registro(f"Derrotado en duelo singular por {lord}.")
        self.dibujar()

    def guarnicionar_aldea_propia(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if self.juego.total_tropas() <= 5:
            self.mensaje = "Necesitas más de 5 soldados en tu ejército para dejar guarnición."
            self.dibujar()
            return
        r = d.setdefault("roster", {})
        faltan = 5
        for k in list(r.keys()):
            if faltan <= 0:
                break
            q = min(r[k], faltan)
            r[k] -= q
            faltan -= q
            if r[k] <= 0:
                del r[k]
        self.recalcular_tropas_desde_roster()
        guarn_a = d.setdefault("guarnicion_aldeas", {})
        guarn_a[lug["aldea"]] = guarn_a.get(lug["aldea"], 0) + 5
        self.mensaje = f"Dejas +5 soldados de guarnición en {lug['aldea']} (Total: {guarn_a[lug['aldea']]})."
        self.anotar_registro(f"Guarnicionas {lug['aldea']} (+5 tropas).")
        self.dibujar()

    def zarpar_puerto(self, ciudad_dest):
        d = self.juego.datos
        if d["denares"] < 40:
            self.mensaje = "Necesitas 40 denares para pagar el pasaje marítimo."
            self.dibujar()
            return
        for idx, ciu in enumerate(d["mundo"]):
            if ciu["ciudad"] == ciudad_dest:
                d["denares"] -= 40
                d["ciudad_id"] = idx
                d["en_aldea"] = False
                self.subvista = "PRINCIPAL"
                self.mensaje = f"Desembarcas en el puerto de {ciudad_dest} tras una rápida travesía marítima (-40 den)."
                self.anotar_registro(f"Zarpas hacia el puerto de {ciudad_dest}.")
                self.dibujar()
                return

    def visitar_aldea_castillo(self, nom_aldea, reino_fac):
        d = self.juego.datos
        saq_dic = d.setdefault("aldeas_saqueadas", {})
        if d["dia"] - saq_dic.get(nom_aldea, -99) < 12:
            self.mensaje = f"La aldea de {nom_aldea} está saqueada e inaccesible."
            self.dibujar()
            return
        d["mundo"].append({
            "ciudad": nom_aldea,
            "aldea": nom_aldea,
            "faccion": reino_fac,
            "barato": "Grano",
            "caro": "Hierro",
            "guarnicion": 8
        })
        d["ciudad_id"] = len(d["mundo"]) - 1
        d["en_aldea"] = True
        self.subvista = "PRINCIPAL"
        self.mensaje = f"Llegas a la aldea rural de {nom_aldea} ({reino_fac})."
        self.dibujar()

    def saquear_aldea(self):'''

txt = txt.replace("    def saquear_aldea(self):", metodos_finales, 1)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: 48 Castillos, 110 Aldeas, 8 Puertos, Duelo Singular y Aldeas conquistables integrados.")

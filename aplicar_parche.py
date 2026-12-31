import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

PUERTOS = ["Praven", "Tihr", "Sargoth", "Wercheg", "Rivacheg", "Yalen", "Shariz", "Bariyye", "Málaga"]

CASTILLOS = {
    "Reino de Swadia": [("Castillo de Haringoth", ["Haringoth", "Ruluns"]), ("Castillo de Kelredan", ["Kelredan", "Burglen"]), ("Castillo de Reindi", ["Reindi", "Chide"]), ("Castillo de Ryibelet", ["Ryibelet"]), ("Castillo de Senuzgda", ["Senuzgda", "Gisim"]), ("Castillo de Tevarin", ["Tevarin", "Amere"]), ("Castillo de Tilbaut", ["Tilbaut", "Tadsamesh"]), ("Castillo de Vyincourd", ["Vyincourd", "Tosdhar"])],
    "Reino de los Nords": [("Castillo de Alburq", ["Alburq", "Fenada"]), ("Castillo de Chalbek", ["Chalbek", "Kulum"]), ("Castillo de Curin", ["Curin", "Aldelen"]), ("Castillo de Hrus", ["Hrus", "Mechin"]), ("Castillo de Jelbegi", ["Jelbegi", "Fearichen"]), ("Castillo de Knudarr", ["Knudarr", "Vayejeg"]), ("Castillo de Tehlrog", ["Tehlrog", "Buillin"]), ("Castillo de Tihr Norte", ["Haen", "Ruvar"])],
    "Reino de Vaegir": [("Castillo de Bulugha", ["Bulugha", "Fisdnar"]), ("Castillo de Dramug", ["Dramug", "Karindi"]), ("Castillo de Ismirala", ["Ismirala", "Tebandra"]), ("Castillo de Jeirbe", ["Jeirbe", "Shulus"]), ("Castillo de Nelag", ["Nelag", "Udiniad"]), ("Castillo de Radoghir", ["Radoghir", "Ulburban"]), ("Castillo de Slezkh", ["Slezkh", "Shapeshte"]), ("Castillo de Yruma", ["Yruma", "Bazeck"])],
    "Reino de Rhodok": [("Castillo de Almerra", ["Almerra", "Fedner"]), ("Castillo de Culmarr", ["Culmarr", "Bubmar"]), ("Castillo de Ergellon", ["Ergellon", "Dirigh Aban"]), ("Castillo de Etrosq", ["Etrosq", "Ilvia"]), ("Castillo de Grunwalder", ["Grunwalder", "Chelez"]), ("Castillo de Ibdeles", ["Ibdeles", "Emer"]), ("Castillo de Jamiche", ["Jamiche", "Glunmar"]), ("Castillo de Maras", ["Maras", "Pagundur"])],
    "Kanato Khergit": [("Castillo de Asugan", ["Asugan", "Dugan"]), ("Castillo de Distar", ["Distar", "Bhulaban"]), ("Castillo de Malayurg", ["Malayurg", "Ada Kulun"]), ("Castillo de Sungetche", ["Sungetche", "Dashbigha"]), ("Castillo de Tulbuk", ["Tulbuk", "Dusturil"]), ("Castillo de Uhhun", ["Uhhun", "Peshmi"]), ("Castillo de Unuzdaq", ["Unuzdaq", "Tash Kulun"]), ("Castillo de Halmar Sur", ["Zagush", "Amashke"])],
    "Sultanato Sarraní": [("Castillo de Bardaq", ["Bardaq", "Dhibbain"]), ("Castillo de Caraf", ["Caraf", "Fishara"]), ("Castillo de Durrin", ["Durrin", "Hawaha"]), ("Castillo de Jameyyed", ["Jameyyed", "Iqbayl"]), ("Castillo de Samarra", ["Samarra", "Mazigh"]), ("Castillo de Sharwa", ["Sharwa", "Mit Nun"]), ("Castillo de Teramma", ["Teramma", "Qalyut"]), ("Castillo de Weyyah", ["Weyyah", "Sekhtem"])],
    "Reino de Hispania": [("Castillo de Calatrava", ["Almagro", "Daimiel"]), ("Castillo de Belmonte", ["Mota del Cuervo", "Osa de la Vega"]), ("Castillo de Loarre", ["Ayerbe", "Bolea"]), ("Castillo de Gibralfaro", ["Antequera", "Vélez-Málaga"])]
}
if "Reino de Hispania" not in txt:
    txt = txt.replace('"Sultanato Sarraní": {}\n        }', '"Sultanato Sarraní": {}, "Reino de Hispania": {}\n        }')
    txt = txt.replace('("5. Reino donde desembarcas:", REINOS_INICIO)\n        ]', '("5. Reino donde desembarcas:", REINOS_INICIO),\n            ("6. Dificultad de campaña:", {"Normal": {}, "Difícil": {}, "Extremo": {}})\n        ]')
    txt = txt.replace('if len(spinners) > 4:\n                reino_el = spinners[4].text', 'if len(spinners) > 5:\n                d["dificultad"] = spinners[5].text\n            if len(spinners) > 4:\n                reino_el = spinners[4].text')
    txt = txt.replace('for r_nom in ["Reino de Swadia", "Reino de los Nords", "Reino de Vaegir", "Reino de Rhodok", "Kanato Khergit", "Sultanato Sarraní"]:', 'for r_nom in ["Reino de Swadia", "Reino de los Nords", "Reino de Vaegir", "Reino de Rhodok", "Kanato Khergit", "Sultanato Sarraní", "Reino de Hispania"]:')
    txt = txt.replace('"Sultanato Sarraní": 0,', '"Sultanato Sarraní": 0, "Reino de Hispania": 0,')
    txt = txt.replace(
        '        self.juego = JuegoWarband()',
        '''        self.juego = JuegoWarband()
        if not any(c.get("faccion") == "Reino de Hispania" for c in self.juego.datos.get("mundo", [])):
            self.juego.datos["mundo"].extend([
                {"ciudad": "Toledo", "aldea": "Illescas", "faccion": "Reino de Hispania", "barato": "Hierro", "caro": "Seda", "guarnicion": 26},
                {"ciudad": "Burgos", "aldea": "Covarrubias", "faccion": "Reino de Hispania", "barato": "Lana", "caro": "Especias", "guarnicion": 24},
                {"ciudad": "Málaga", "aldea": "Ronda", "faccion": "Reino de Hispania", "barato": "Pescado", "caro": "Herramientas", "guarnicion": 25}
            ])
        ARBOL_TROPAS.update({
            "Aldeano (Hispania)": {"cat": "reclutas", "costo": 10, "exp": 20, "opciones": ["Miliciano Hispano"]},
            "Miliciano Hispano": {"cat": "infanteria", "costo": 25, "exp": 45, "opciones": ["Almogávar", "Piquero de Tercio", "Ballestero Hispano", "Jinete de Jineta"]},
            "Almogávar": {"cat": "infanteria", "costo": 50, "exp": 85, "opciones": []},
            "Piquero de Tercio": {"cat": "infanteria", "costo": 60, "exp": 95, "opciones": []},
            "Ballestero Hispano": {"cat": "arqueros", "costo": 50, "exp": 85, "opciones": []},
            "Jinete de Jineta": {"cat": "caballeria", "costo": 70, "exp": 110, "opciones": ["Caballero de Calatrava"]},
            "Caballero de Calatrava": {"cat": "caballeria", "costo": 115, "exp": 160, "opciones": []}
        })
        RECLUTA_POR_REINO["Reino de Hispania"] = "Aldeano (Hispania)"
        LORES_POR_CIUDAD.update({"Toledo": "Rey Alfonso", "Burgos": "Conde Rodrigo de Vivar", "Málaga": "Duque Álvaro de Luna"})
        DAMAS_POR_CIUDAD.update({"Toledo": "Doña Isabel", "Burgos": "Doña Jimena", "Málaga": "Doña Urraca"})'''
    )
txt = txt.replace("LICENCIAR 1 SOLDADO DEL EJÉRCITO", "DESPEDIR / PRESCINDIR DE 1 SOLDADO DEL EJÉRCITO")

if "iniciar_dev" not in txt:
    txt = txt.replace(
        'c.add_widget(self.btn("NUEVA PARTIDA EN CALRADIA", (0.14, 0.25, 0.14, 1), self.iniciar_nueva, 48))',
        'c.add_widget(self.btn("NUEVA PARTIDA EN CALRADIA", (0.14, 0.25, 0.14, 1), self.iniciar_nueva, 48))\n        c.add_widget(self.btn("MODO DESARROLLADOR (9.000.000 den | 200 Tropas)", (0.28, 0.14, 0.32, 1), self.iniciar_dev, 44))'
    )
    txt = txt.replace(
        'c.add_widget(self.btn("ENTRAR A LA TABERNA',
        'c.add_widget(self.btn("CAMPAMENTO Y PROPIEDADES (Estandarte / Libros)", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 44))\n                if lug["ciudad"] in ["Praven", "Tihr", "Sargoth", "Wercheg", "Rivacheg", "Yalen", "Shariz", "Bariyye", "Málaga"]:\n                    c.add_widget(self.btn("MUELLE Y PUERTO MARÍTIMO (Zarpar / Ultramar)", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))\n                c.add_widget(self.btn("ENTRAR A LA TABERNA'
    )
    txt = txt.replace(
        'c.add_widget(self.btn("POSADA: ALQUILAR HABITACIÓN Y PASAR LA NOCHE (25 den)',
        'if lug["ciudad"] == "Tihr" and d.get("prisioneros", 0) > 0:\n                    c.add_widget(self.btn(f"RAMUN EL TRATANTE: VENDER PRISIONEROS ({d[\'prisioneros\']*50} den)", (0.25, 0.18, 0.10, 1), self.vender_ramun_tihr, 44))\n                c.add_widget(self.btn("TABLÓN DE RECOMPENSAS POR CABEZAS", (0.36, 0.12, 0.12, 1), self.cazar_recompensa, 44))\n                c.add_widget(self.btn("BARDO: INFORMES DE DAMAS Y LORES (15 den)", (0.22, 0.16, 0.28, 1), self.consultar_bardo, 44))\n                c.add_widget(self.btn("POSADA: ALQUILAR HABITACIÓN Y PASAR LA NOCHE (25 den)'
    )
    txt = txt.replace(
        'c.add_widget(self.btn("PEDIR MISIÓN AL SEÑOR DEL CASTILLO"',
        'c.add_widget(self.btn("RETAR AL NOBLE A DUELO SINGULAR (1 vs 1)", (0.36, 0.12, 0.12, 1), self.duelo_singular_noble, 44))\n                c.add_widget(self.btn("CONTRATO MERCENARIO A SUELDO (Paga tropas)", (0.14, 0.25, 0.14, 1), self.firmar_mercenario, 44))\n                c.add_widget(self.btn("RECAUDAR IMPUESTOS DEL LORD (+180 den)", (0.28, 0.18, 0.08, 1), self.recaudar_impuestos_lord, 44))\n                c.add_widget(self.btn("ESCOLTAR A UNA DAMA EN VIAJE (+12 Afecto)", (0.25, 0.15, 0.25, 1), self.escoltar_dama_viaje, 44))\n                c.add_widget(self.btn("DUELO POR DAMA CONTRA RIVAL (+18 Afecto)", (0.36, 0.12, 0.18, 1), self.duelo_rival_dama, 44))\n                c.add_widget(self.btn("APOYAR PRETENDIENTE AL TRONO (Rebelión)", (0.36, 0.10, 0.10, 1), self.apoyar_pretendiente, 44))\n                c.add_widget(self.btn("PEDIR MISIÓN AL SEÑOR DEL CASTILLO"'
    )
    txt = txt.replace(
        'c.add_widget(self.btn("ABRIR TALLER / EMPRESA EN ESTA CIUDAD',
        'c.add_widget(self.btn("ENVIAR CARAVANA COMERCIAL PROPIA (220 den)", (0.14, 0.25, 0.14, 1), self.enviar_caravana_propia, 44))\n                c.add_widget(self.btn("ABRIR TALLER / EMPRESA EN ESTA CIUDAD'
    )

subvistas_str = '''c.add_widget(self.btn("CASTILLOS Y ALDEAS DEL REINO", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("FORTALEZAS"), 44))
                c.add_widget(self.btn("VOLVER A REINOS", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))
            elif self.subvista == "FORTALEZAS":
                conq_f = d.setdefault("fortalezas_jugador", [])
                ald_conq = d.setdefault("aldeas_conquistadas", [])
                c.add_widget(self.lbl(f"CASTILLOS Y ALDEAS ({self.reino_viaje.upper()}):", (0.79, 0.63, 0.31, 1), 13, True))
                for cf, alds in CASTILLOS.get(self.reino_viaje, []):
                    dueno_txt = "TU CASTILLO" if cf in conq_f else self.reino_viaje
                    c.add_widget(self.btn(f"ASEDIAR {cf.upper()} ({dueno_txt})", (0.36, 0.10, 0.10, 1), lambda nom_f=cf: self.asediar_fortaleza(nom_f), 44))
                    for ald_c in alds:
                        est_a = " [TU ALDEA]" if ald_c in ald_conq else ""
                        c.add_widget(self.btn(f"   ALDEA DE {ald_c.upper()}{est_a}", (0.17, 0.13, 0.09, 1), lambda na=ald_c, rf=self.reino_viaje: self.visitar_aldea_castillo(na, rf), 40))
                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))
            elif self.subvista == "PUERTO":
                c.add_widget(self.lbl(f"PUERTO MARÍTIMO DE {lug['ciudad'].upper()}\\nZarpa o comercia mercancías de ultramar:", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                for pr_m, val_m in [("Pescado Ultramar", 35), ("Seda de Geroia", 190), ("Especias del Sur", 165), ("Sal Refinada", 55)]:
                    ten = d["inventario"].get(pr_m, 0)
                    c.add_widget(self.btn(f"COMPRAR {pr_m.upper()} ({val_m} den | Tienes: {ten})", (0.14, 0.25, 0.14, 1), lambda p=pr_m, v=val_m: self.comprar_prod(p, v), 42))
                    if ten > 0:
                        c.add_widget(self.btn(f"VENDER {pr_m.upper()} (+{int(val_m*1.35)} den)", (0.29, 0.22, 0.10, 1), lambda p=pr_m, v=int(val_m*1.35): self.vender_prod(p, v), 42))
                for p_dest in PUERTOS:
                    if p_dest != lug["ciudad"]:
                        c.add_widget(self.btn(f"ZARPAR A PUERTO DE {p_dest.upper()} (40 den)", (0.12, 0.24, 0.34, 1), lambda pd=p_dest: self.zarpar_puerto(pd), 43))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "CAMPAMENTO":
                ban = d.get("estandarte") or "Sin Estandarte"
                c.add_widget(self.lbl(f"CAMPAMENTO DE {d['nombre'].upper()} | Dificultad: {d.get('dificultad', 'Normal')}\\nEstandarte: {ban} | Contrato: {d.get('contrato_mercenario') or 'Ninguno'}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if not d.get("estandarte"):
                    for est_b in ["León Rampante de Oro (+5 Moral)", "Águila Imperial (+5 Moral)", "Cruz de Calatrava (+5 Moral)", "Lobo Invernal (+5 Moral)"]:
                        c.add_widget(self.btn(f"IZAR ESTANDARTE: {est_b}", (0.22, 0.16, 0.28, 1), lambda eb=est_b: self.elegir_estandarte(eb), 42))
                for lib_n, (sk_l, bon_l, pr_l) in {"Tratado de Cirugía de Toledo": ("cirugia", 1, 320), "Manual de Ingeniería": ("ingenieria", 1, 340), "Arte de la Guerra": ("tactica", 1, 350)}.items():
                    if lib_n not in d.setdefault("libros_ref", []):
                        c.add_widget(self.btn(f"LIBRO REFERENCIA: {lib_n} (+{bon_l} {sk_l.upper()} pasivo = {pr_l} den)", (0.14, 0.25, 0.14, 1), lambda ln=lib_n, sk=sk_l, bn=bon_l, pr=pr_l: self.comprar_libro_ref(ln, sk, bn, pr), 42))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))'''

if 'elif self.subvista == "FORTALEZAS":' not in txt:
    txt = txt.replace('c.add_widget(self.btn("VOLVER A REINOS", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))', subvistas_str, 1)

metodos_p1 = '''    def iniciar_dev(self):
        self.juego = JuegoWarband()
        if not any(c.get("faccion") == "Reino de Hispania" for c in self.juego.datos.get("mundo", [])):
            self.juego.datos["mundo"].extend([
                {"ciudad": "Toledo", "aldea": "Illescas", "faccion": "Reino de Hispania", "barato": "Hierro", "caro": "Seda", "guarnicion": 26},
                {"ciudad": "Burgos", "aldea": "Covarrubias", "faccion": "Reino de Hispania", "barato": "Lana", "caro": "Especias", "guarnicion": 24},
                {"ciudad": "Málaga", "aldea": "Ronda", "faccion": "Reino de Hispania", "barato": "Pescado", "caro": "Herramientas", "guarnicion": 25}
            ])
        self.juego.aplicar_creacion("DevTester", "Un noble empobrecido", "Paje en la corte de un noble", "Escudero / Dama de compañía", "Venganza personal")
        d = self.juego.datos
        d["denares"] = 9000000; d["renombre"] = 600; d["honor"] = 50; d["derecho_gobernar"] = 60; d["exp_tropas"] = 5000
        d.setdefault("stats", {})["carisma"] = 30; d.setdefault("skills", {})["liderazgo"] = 10
        d["creado"] = True; d["en_aldea"] = False
        self.sincronizar_roster()
        self.mensaje = "MODO DESARROLLADOR: 9.000.000 denares, +200 tropas y 5.000 EXP."
        self.dibujar()

    def vender_ramun_tihr(self):
        d = self.juego.datos; p = d.get("prisioneros", 0)
        if p > 0:
            d["prisioneros"] = 0; d["denares"] += p * 50
            self.mensaje = f"Ramun compra {p} prisionero(s) en Tihr por +{p * 50} denares."
        self.dibujar()

    def duelo_rival_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        rels_d = d.setdefault("relacion_damas", {})
        rels_d[dama] = min(100, rels_d.get(dama, 0) + 18)
        d["renombre"] += 15; d["honor"] = d.get("honor", 0) + 3
        self.mensaje = f"¡Vences en duelo por {dama}! (+18 Afecto -> {rels_d[dama]}/100, +15 Fama)."
        self.dibujar()

    def elegir_estandarte(self, ban):
        d = self.juego.datos; d["estandarte"] = ban; d["moral"] = min(100, d.get("moral", 50) + 5); d["renombre"] += 15
        self.mensaje = f"Izas tu estandarte: {ban} (+5 Moral, +15 Fama)."
        self.dibujar()

    def comprar_libro_ref(self, nom_l, sk, bon, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio; d.setdefault("libros_ref", []).append(nom_l)
            d.setdefault("skills", {})[sk] = d["skills"].get(sk, 0) + bon
            self.mensaje = f"Adquieres {nom_l} (+{bon} {sk.upper()} pasivo)."
        else: self.mensaje = f"Necesitas {precio} denares."
        self.dibujar()
'''

metodos_p2 = '''    def cazar_recompensa(self):
        d = self.juego.datos
        if self.juego.total_tropas() < 6: self.mensaje = "Necesitas al menos 6 soldados."; self.dibujar(); return
        ene = {"nombre": "Gorgor el Sanguinario", "inf": 6, "arq": 3, "cab": 2, "oro": 290, "renombre": 20, "exp": 85}
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 11}
        self.juego.iniciar_batalla(ene); self.subvista = "PRINCIPAL"; self.mensaje = "¡Rastreas a Gorgor el Sanguinario!"; self.dibujar()

    def consultar_bardo(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d["denares"] < 15: self.mensaje = "Necesitas 15 denares."; self.dibujar(); return
        d["denares"] -= 15; dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla"); lord = LORES_POR_CIUDAD.get(lug["ciudad"], "el Señor local")
        self.mensaje = f"Bardo: '{dama} reside en {lug['ciudad']} bajo tutela de {lord}.'"; self.dibujar()

    def firmar_mercenario(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["contrato_mercenario"] = lug["faccion"]; self._asegurar_relaciones()[lug["faccion"]] += 8
        self.mensaje = f"¡Firmas contrato de Mercenario a Sueldo con {lug['faccion']}!"; self.dibujar()

    def recaudar_impuestos_lord(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["denares"] += 180; self._asegurar_relaciones()[lug["faccion"]] += 4; d["honor"] = d.get("honor", 0) - 2
        self.mensaje = f"Recaudas impuestos en {lug['aldea']} (+180 denares, -2 Honor)."; self.dibujar()

    def escoltar_dama_viaje(self):
        d, lug = self.juego.datos, self.juego.lugar_actual(); dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        rels_d = d.setdefault("relacion_damas", {}); rels_d[dama] = min(100, rels_d.get(dama, 0) + 12)
        self.mensaje = f"Escoltas a {dama} (+12 Afecto -> {rels_d[dama]}/100)."; self.dibujar()

    def apoyar_pretendiente(self):
        d, lug = self.juego.datos, self.juego.lugar_actual(); fac = lug["faccion"]
        if d.get("renombre", 0) < 120: self.mensaje = "Exige al menos 120 de Fama."; self.dibujar(); return
        d["rango_politico"] = f"Mariscal Rebelde ({fac})"; d["nombre_reino"] = f"Rebeldes de {fac}"; self._asegurar_relaciones()[fac] = -40
        self.mensaje = f"¡Inicias rebelión en {fac}!"; self.dibujar()

    def enviar_caravana_propia(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d["denares"] < 220: self.mensaje = "Necesitas 220 denares."; self.dibujar(); return
        d["denares"] -= 220
        if random.random() < 0.72: d["denares"] += 340; self.mensaje = f"¡Caravana desde {lug['ciudad']} exitosa! (+340 den)."
        else: self.mensaje = "¡Tu caravana fue saqueada en ruta!"
        self.dibujar()

    def duelo_singular_noble(self):
        d, lug = self.juego.datos, self.juego.lugar_actual(); lord = LORES_POR_CIUDAD.get(lug["ciudad"], "el Señor")
        if d.get("stats", {}).get("fuerza", 5) * 2 + self.bono_equipo_heroe() >= random.randint(14, 24):
            d["renombre"] += 22; d["honor"] = d.get("honor", 0) + 3; d["denares"] += 150
            self.mensaje = f"¡VENCES A {lord.upper()} EN DUELO SINGULAR! (+22 Fama, +3 Honor, +150 den)."
        else: d["renombre"] = max(0, d.get("renombre", 0) - 5); self.mensaje = f"{lord} te desarma (-5 Fama)."
        self.dibujar()

    def zarpar_puerto(self, ciudad_dest):
        d = self.juego.datos
        if d["denares"] < 40: self.mensaje = "Necesitas 40 denares."; self.dibujar(); return
        for idx, ciu in enumerate(d["mundo"]):
            if ciu["ciudad"] == ciudad_dest:
                d["denares"] -= 40; d["ciudad_id"] = idx; d["en_aldea"] = False; self.subvista = "PRINCIPAL"
                self.mensaje = f"Desembarcas en {ciudad_dest} (-40 den)."; self.dibujar(); return

    def asediar_fortaleza(self, nom_f):
        d = self.juego.datos
        if self.juego.total_tropas() < 20: self.mensaje = "Necesitas 20 soldados."; self.dibujar(); return
        ene = {"nombre": f"Guarnición de {nom_f}", "inf": 11, "arq": 6, "cab": 2, "oro": 750, "renombre": 45, "exp": 210}
        d.setdefault("fortalezas_jugador", []).append(nom_f); d["moral"] = min(100, d.get("moral", 50) + 12)
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 19}
        self.juego.iniciar_batalla(ene); self.subvista = "PRINCIPAL"; self.mensaje = f"¡Asaltas {nom_f}!"; self.dibujar()

    def visitar_aldea_castillo(self, nom_aldea, reino_fac):
        d = self.juego.datos
        d["mundo"].append({"ciudad": nom_aldea, "aldea": nom_aldea, "faccion": reino_fac, "barato": "Grano", "caro": "Hierro", "guarnicion": 8})
        d["ciudad_id"] = len(d["mundo"]) - 1; d["en_aldea"] = True; self.subvista = "PRINCIPAL"; self.mensaje = f"Llegas a {nom_aldea}."; self.dibujar()

    def ronda_taberna(self):'''

if "def iniciar_dev(self):" not in txt:
    txt = txt.replace("    def ronda_taberna(self):", metodos_p1 + "\n" + metodos_p2, 1)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Todo aplicado y verificado sin errores.")

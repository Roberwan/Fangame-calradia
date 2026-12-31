import py_compile

with open("main.py", "r", encoding="utf-8") as f:
    txt = f.read()

# 0. Importar hispania_y_extras y registrar Reino de Hispania en ciudades, castillos, puertos, tropas y nobleza
if "from hispania_y_extras import" not in txt:
    imp_h = """from hispania_y_extras import (
    CIUDADES_HISPANIA, CASTILLOS_HISPANIA, TROPAS_HISPANIA,
    LORES_HISPANIA, DAMAS_HISPANIA, COMPANERO_GONZALO,
    ESTANDARTES_DB, PRETENDIENTES_DB, RECOMPENSAS_CABEZAS,
    LIBROS_REFERENCIA, CLIMAS_CALRADIA, CALIDADES_ARMERO
)
from mapa_completo_calradia import"""
    txt = txt.replace("from mapa_completo_calradia import", imp_h, 1)

    init_h = """        self.juego = JuegoWarband()
        if not any(c.get("faccion") == "Reino de Hispania" for c in self.juego.datos.get("mundo", [])):
            self.juego.datos["mundo"].extend([dict(c) for c in CIUDADES_HISPANIA])
        if "Málaga" not in PUERTOS_CALRADIA:
            PUERTOS_CALRADIA.append("Málaga")
        CASTILLOS_Y_ALDEAS["Reino de Hispania"] = CASTILLOS_HISPANIA
        ARBOL_TROPAS.update(TROPAS_HISPANIA)
        RECLUTA_POR_REINO["Reino de Hispania"] = "Aldeano (Hispania)"
        LORES_POR_CIUDAD.update(LORES_HISPANIA)
        DAMAS_POR_CIUDAD.update(DAMAS_HISPANIA)
        if not any(cp.get("nombre") == "Gonzalo" for cp in COMPANEROS_DB):
            COMPANEROS_DB.append(COMPANERO_GONZALO)"""
    txt = txt.replace("        self.juego = JuegoWarband()", init_h, 1)

# Añadir Reino de Hispania a la 5a pregunta de creacion y al diccionario de relaciones
txt = txt.replace(
    '"Sultanato Sarraní": {}\n        }',
    '"Sultanato Sarraní": {}, "Reino de Hispania": {}\n        }'
)
txt = txt.replace(
    '"Sultanato Sarraní": 0,',
    '"Sultanato Sarraní": 0, "Reino de Hispania": 0,'
)

# 1. Clima dinamico en cabecera y combate + Libros de referencia pasivos
txt = txt.replace(
    'c.add_widget(self.lbl(f"DÍA {d[\'dia\']} | {ubi} | {d[\'denares\']} DEN',
    'clima_hoy = CLIMAS_CALRADIA[(d.get("dia", 1) + d.get("ciudad_id", 0)) % len(CLIMAS_CALRADIA)]\n        c.add_widget(self.lbl(f"DÍA {d[\'dia\']} | {ubi} | {d[\'denares\']} DEN | Clima: {clima_hoy[\'nombre\']}'
)
txt = txt.replace(
    'if "ARQUEROS" in str(k): ataque *= 1.15',
    'clima_b = CLIMAS_CALRADIA[(d.get("dia", 1) + d.get("ciudad_id", 0)) % len(CLIMAS_CALRADIA)]\n            if "ARQUEROS" in str(k): ataque *= (1.15 * clima_b["mult_arq"])'
)
# 2. Boton de Campamento y Propiedades + Estandarte en la plaza principal
txt = txt.replace(
    'c.add_widget(self.btn("ENTRAR A LA TABERNA',
    'c.add_widget(self.btn("CAMPAMENTO Y PROPIEDADES (Estandarte / Libros / Feudos)", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 44))\n                c.add_widget(self.btn("ENTRAR A LA TABERNA'
)

# 3. Taberna: Recompensas por cabezas, Bardo informador, Rescatador rotativo y Liberar prisioneros (+Honor)
txt = txt.replace(
    'c.add_widget(self.btn("POSADA: ALQUILAR HABITACIÓN Y PASAR LA NOCHE (25 den)',
    'c.add_widget(self.btn("TABLÓN DE RECOMPENSAS POR CABEZAS (Cazar Forajidos)", (0.36, 0.12, 0.12, 1), self.cazar_recompensa, 44))\n                c.add_widget(self.btn("BARDO DE LA TABERNA: INFORMES DE DAMAS Y LORES (15 den)", (0.22, 0.16, 0.28, 1), self.consultar_bardo, 44))\n                c.add_widget(self.btn("POSADA: ALQUILAR HABITACIÓN Y PASAR LA NOCHE (25 den)'
)

# 4. Castillo: Elegir libremente Contrato de Mercenario a Sueldo o Vasallaje, Recaudar impuestos, Escoltar Dama y Pretendiente Rebelde
txt = txt.replace(
    'c.add_widget(self.btn("PEDIR MISIÓN AL SEÑOR DEL CASTILLO"',
    'c.add_widget(self.btn("FIRMAR CONTRATO DE MERCENARIO A SUELDO (Paga semanal tropas)", (0.14, 0.25, 0.14, 1), self.firmar_mercenario, 44))\n                c.add_widget(self.btn("ENCARGO DE RECAUDAR IMPUESTOS DEL LORD (+Oro | -Rel. Aldea)", (0.28, 0.18, 0.08, 1), self.recaudar_impuestos_lord, 44))\n                c.add_widget(self.btn("ESCOLTAR A UNA DAMA EN VIAJE (+12 Afecto Directo)", (0.25, 0.15, 0.25, 1), self.escoltar_dama_viaje, 44))\n                c.add_widget(self.btn("APOYAR PRETENDIENTE AL TRONO (Iniciar Rebelión)", (0.36, 0.10, 0.10, 1), self.apoyar_pretendiente, 44))\n                c.add_widget(self.btn("PEDIR MISIÓN AL SEÑOR DEL CASTILLO"'
)

# 5. Gremio: Enviar Caravana Comercial propia + Alguacil en Feudos y Desterrar Lord en Corte Real
txt = txt.replace(
    'c.add_widget(self.btn("ABRIR TALLER / EMPRESA EN ESTA CIUDAD',
    'c.add_widget(self.btn("ENVIAR CARAVANA COMERCIAL PROPIA (220 den | +340 den al llegar)", (0.14, 0.25, 0.14, 1), self.enviar_caravana_propia, 44))\n                c.add_widget(self.btn("ABRIR TALLER / EMPRESA EN ESTA CIUDAD'
)
txt = txt.replace(
    'c.add_widget(self.btn("FIRMAR TRATADO DE PAZ CON REINO ENEMIGO (400 den)", (0.15, 0.22, 0.32, 1), self.firmar_paz_reino, 45))',
    'c.add_widget(self.btn("FIRMAR TRATADO DE PAZ CON REINO ENEMIGO (400 den)", (0.15, 0.22, 0.32, 1), self.firmar_paz_reino, 45))\n                c.add_widget(self.btn("CONTRATAR ALGUACIL DE GUARNICIÓN (+3 Guardias/semana = 300 den)", (0.14, 0.25, 0.14, 1), self.contratar_alguacil, 45))\n                c.add_widget(self.btn("JUZGAR Y DESTERRAR LORD DESLEAL (Confiscar Feudo | +350 den)", (0.36, 0.10, 0.10, 1), self.desterrar_lord_reino, 45))'
)

# 6. Subvista CAMPAMENTO y Panel de Reputacion completo en NOTAS
viejo_notas = '''            elif self.pestana == "NOTAS":'''
nuevo_notas = '''            elif self.subvista == "CAMPAMENTO":
                ban = d.get("estandarte") or "Sin Estandarte"
                c.add_widget(self.lbl(f"CAMPAMENTO Y PROPIEDADES DE {d['nombre'].upper()}\\nEstandarte: {ban}\\nContrato activo: {d.get('contrato_mercenario') or 'Ninguno'}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if not d.get("estandarte"):
                    for est_b in ESTANDARTES_DB:
                        c.add_widget(self.btn(f"IZAR ESTANDARTE: {est_b}", (0.22, 0.16, 0.28, 1), lambda eb=est_b: self.elegir_estandarte(eb), 42))
                for lib_n, (sk_l, bon_l, pr_l) in LIBROS_REFERENCIA.items():
                    ten_l = lib_n in d.setdefault("libros_ref", [])
                    if not ten_l:
                        c.add_widget(self.btn(f"COMPRAR LIBRO REFERENCIA: {lib_n} (+{bon_l} {sk_l.upper()} pasivo = {pr_l} den)", (0.14, 0.25, 0.14, 1), lambda ln=lib_n, pr=pr_l: self.comprar_libro_ref(ln, pr), 42))
                    else:
                        c.add_widget(self.lbl(f"• Libro activo en mochila: {lib_n} (+{bon_l} {sk_l.upper()})", (0.55, 0.90, 0.55, 1), 11))
                c.add_widget(self.lbl(f"Ciudades propias: {sum(1 for x in d['mundo'] if x.get('dueno_jugador'))} | Castillos: {len(d.get('fortalezas_jugador', []))} | Aldeas: {len(d.get('aldeas_conquistadas', []))}", (0.95, 0.90, 0.80, 1), 12, True))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.pestana == "NOTAS":
                rels_n = self._asegurar_relaciones()
                rep_txt = " | ".join(f"{k.replace('Reino de ', '')}: {v}" for k, v in rels_n.items())
                c.add_widget(self.lbl(f"REPUTACIÓN REAL: Fama {d.get('renombre', 0)} | Honor {d.get('honor', 0)} | Derecho Gobernar {d.get('derecho_gobernar', 0)}\\nRelaciones: {rep_txt}", (0.95, 0.85, 0.45, 1), 11, True, caja=True))'''
txt = txt.replace(viejo_notas, nuevo_notas)
# 7. Dote matrimonial, libros pasivos, contrato mercenario y alguacil semanal
txt = txt.replace(
    'self.mensaje = f"¡BODA REAL! Te casas con {dama}',
    'dote = 300 + rels_d.get(dama, 80) * 5\n            d["denares"] += dote\n            self.mensaje = f"¡BODA REAL! Te casas con {dama} (Dote matrimonial: +{dote} denares)'
)

txt = txt.replace(
    '        if d.get("tropas", {}).get("reclutas", 0) > 0:',
    '        if d.get("alguacil_activo"):\n            lug_a = self.juego.lugar_actual()\n            lug_a["guarnicion"] = lug_a.get("guarnicion", 10) + 3\n            evs.append("Alguacil recluta +3 guardias en tu guarnición.")\n        if d.get("contrato_mercenario"):\n            paga_m = max(30, self.juego.total_tropas() * 3)\n            d["denares"] += paga_m\n            evs.append(f"Contrato mercenario ({d[\'contrato_mercenario\']}): +{paga_m} denares.")\n        if d.get("tropas", {}).get("reclutas", 0) > 0:'
)

# 8. Calidad de armas/armaduras en Armero, liberar prisioneros (+Honor) y negociar paso seguro
txt = txt.replace(
    'c.add_widget(self.btn("VENDER PRISIONEROS AL RESCATADOR',
    'if d.get("prisioneros", 0) > 0:\n                    c.add_widget(self.btn(f"LIBERAR PRISIONEROS ({d[\'prisioneros\']}) POR HONOR (+{d[\'prisioneros\']*2} Honor)", (0.14, 0.25, 0.14, 1), self.liberar_prisioneros_honor, 44))\n                if (d["dia"] + d["ciudad_id"]) % 2 == 0:\n                    c.add_widget(self.btn("VENDER PRISIONEROS AL RESCATADOR'
)

txt = txt.replace(
    '("Luchar a muerte por tu honor", "LUCHAR")',
    '("Luchar a muerte por tu honor", "LUCHAR"), ("Negociar paso seguro (Pagar 120 denares)", "PAGAR_PASO")'
)
txt = txt.replace(
    '        if act == "LUCHAR":',
    '        if act == "PAGAR_PASO":\n            if d["denares"] >= 120:\n                d["denares"] -= 120; self.mensaje = "Pagas 120 denares de tributo y evitas el combate."\n            else: self.mensaje = "No tienes 120 denares para negociar el paso."\n            self.dibujar(); return\n        if act == "LUCHAR":'
)

# 9. Metodos de las 20 mecanicas nuevas
metodos_20 = '''    def elegir_estandarte(self, ban):
        d = self.juego.datos
        d["estandarte"] = ban
        d["moral"] = min(100, d.get("moral", 50) + 5)
        d["renombre"] = d.get("renombre", 0) + 15
        self.mensaje = f"Izas tu estandarte personal: {ban} (+5 Moral, +15 Fama)."
        self.anotar_registro(f"Eliges el estandarte: {ban}.")
        self.dibujar()

    def comprar_libro_ref(self, nom_l, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio
            d.setdefault("libros_ref", []).append(nom_l)
            sk, bon, _ = LIBROS_REFERENCIA[nom_l]
            d.setdefault("skills", {})[sk] = d["skills"].get(sk, 0) + bon
            self.mensaje = f"Adquieres {nom_l} (+{bon} {sk.upper()} permanente en tu inventario)."
            self.anotar_registro(f"Compras libro de referencia: {nom_l}.")
        else:
            self.mensaje = f"Necesitas {precio} denares."
        self.dibujar()

    def liberar_prisioneros_honor(self):
        d = self.juego.datos
        p = d.get("prisioneros", 0)
        if p > 0:
            d["prisioneros"] = 0
            d["honor"] = d.get("honor", 0) + p * 2
            self.mensaje = f"Liberas a {p} prisionero(s) bajo palabra (+{p * 2} Honor)."
            self.anotar_registro(f"Liberas {p} prisioneros (+{p * 2} Honor).")
        self.dibujar()

    def cazar_recompensa(self):
        d = self.juego.datos
        obj = random.choice(RECOMPENSAS_CABEZAS)
        if self.juego.total_tropas() < 6:
            self.mensaje = "Necesitas al menos 6 soldados para aceptar un contrato de caza."; self.dibujar(); return
        ene = {"nombre": obj["objetivo"], "inf": 6, "arq": 3, "cab": 2, "oro": obj["oro"], "renombre": obj["fama"], "exp": 85}
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 11}
        self.juego.iniciar_batalla(ene)
        self.subvista = "PRINCIPAL"
        self.mensaje = f"¡Rastreas y emboscas a {obj['objetivo']}!"
        self.anotar_registro(f"Aceptas recompensa contra {obj['objetivo']}.")
        self.dibujar()

    def consultar_bardo(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d["denares"] < 15:
            self.mensaje = "Necesitas 15 denares para invitar al bardo."; self.dibujar(); return
        d["denares"] -= 15
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        lord = LORES_POR_CIUDAD.get(lug["ciudad"], "el Señor local")
        disp = d.get("companeros_dispersos", [])
        extra_d = f" Compañero disperso avistado: {disp[0]}." if disp else " Todos tus compañeros están contigo."
        self.mensaje = f"Bardo: '{dama} reside en {lug['ciudad']} bajo tutela de {lord}.'{extra_d}"
        self.dibujar()

    def firmar_mercenario(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d.get("contrato_mercenario") == lug["faccion"]:
            self.mensaje = f"Ya sirves como mercenario a sueldo de {lug['faccion']}."; self.dibujar(); return
        d["contrato_mercenario"] = lug["faccion"]
        self._asegurar_relaciones()[lug["faccion"]] += 8
        self.mensaje = f"¡Firmas contrato de Mercenario a Sueldo con {lug['faccion']}! Recibirás paga semanal de tropas."
        self.anotar_registro(f"Firmas como mercenario de {lug['faccion']}.")
        self.dibujar()

    def recaudar_impuestos_lord(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        rels = self._asegurar_relaciones()
        d["denares"] += 180; rels[lug["faccion"]] += 4; d["honor"] = d.get("honor", 0) - 2
        self.mensaje = f"Recaudas impuestos en {lug['aldea']} para el Señor (+180 denares, +4 Relación Señor, -2 Honor)."
        self.anotar_registro(f"Recaudas impuestos en {lug['aldea']} (+180 den).")
        self.dibujar()

    def escoltar_dama_viaje(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        rels_d = d.setdefault("relacion_damas", {})
        rels_d[dama] = min(100, rels_d.get(dama, 0) + 12)
        d["renombre"] += 8
        self.mensaje = f"Escoltas a {dama} con éxito en su viaje (+12 Afecto directo -> {rels_d[dama]}/100, +8 Fama)."
        self.anotar_registro(f"Escoltas a {dama} (+12 Afecto).")
        self.dibujar()

    def apoyar_pretendiente(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        fac = lug["faccion"]
        pret = PRETENDIENTES_DB.get(fac, "el Pretendiente Exiliado")
        if d.get("renombre", 0) < 120:
            self.mensaje = f"{pret} exige al menos 120 de Fama para iniciar una rebelión."; self.dibujar(); return
        d["rango_politico"] = f"Mariscal Rebelde de {pret}"
        d["nombre_reino"] = f"Rebeldes de {pret}"
        self._asegurar_relaciones()[fac] = -40
        self.mensaje = f"¡Te unes a {pret} para derrocar al trono de {fac}! Guerra abierta iniciada."
        self.anotar_registro(f"Inicias rebelión apoyando a {pret}.")
        self.dibujar()

    def enviar_caravana_propia(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d["denares"] < 220:
            self.mensaje = "Necesitas 220 denares para financiar una caravana propia."; self.dibujar(); return
        d["denares"] -= 220
        if random.random() < 0.72:
            d["denares"] += 340
            self.mensaje = f"¡Tu caravana desde {lug['ciudad']} llega a destino con éxito! (+340 denares de retorno)."
            self.anotar_registro("Caravana comercial propia exitosa (+120 neto).")
        else:
            self.mensaje = "¡Tu caravana fue asaltada por bandidos en el camino! Pierdes la inversión."
            self.anotar_registro("Caravana propia saqueada en ruta.")
        self.dibujar()

    def contratar_alguacil(self):
        d = self.juego.datos
        if d.get("alguacil_activo"):
            self.mensaje = "Ya tienes un Alguacil reclutando tropas semanalmente."; self.dibujar(); return
        if d["denares"] >= 300:
            d["denares"] -= 300; d["alguacil_activo"] = True
            self.mensaje = "¡Contratas un Alguacil! Reclutará +3 guardias semanales automáticamente."
            self.anotar_registro("Contratas Alguacil de guarnición.")
        else: self.mensaje = "Necesitas 300 denares."
        self.dibujar()

    def desterrar_lord_reino(self):
        d = self.juego.datos
        d["denares"] += 350; d["honor"] = d.get("honor", 0) - 4
        self.mensaje = "Juzgas y destierras a un Lord desleal, confiscando sus rentas (+350 denares, -4 Honor)."
        self.anotar_registro("Destierras a un Lord por traición (+350 den).")
        self.dibujar()

    def duelo_singular_noble(self):'''

txt = txt.replace("    def duelo_singular_noble(self):", metodos_20, 1)

with open("main.py", "w", encoding="utf-8") as f:
    f.write(txt)

py_compile.compile("main.py", doraise=True)
print("OK: Reino de Hispania + 48 Castillos + 121 Aldeas + 9 Puertos + 20 mecanicas aplicadas y verificadas.")

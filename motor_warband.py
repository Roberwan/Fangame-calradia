# motor_warband.py
import json
import os
import random
from datos_calradia import (
    CREACION_PADRE, CREACION_INFANCIA, CREACION_JUVENTUD, CREACION_MOTIVO,
    FACCIONES, LUGARES_INICIALES, PRECIOS_BASE, COMPANEROS_DB
)

RUTA_SAVE = "/storage/emulated/0/warband_calradia/partida_guardada.json"

TERRENOS = [
    {"nombre": "Llanura Abierta", "mod_cab": 1.45, "mod_inf": 1.0, "mod_arq": 1.15, "desc": "Terreno llano ideal para cargas de caballería."},
    {"nombre": "Bosque Denso", "mod_cab": 0.55, "mod_inf": 1.25, "mod_arq": 0.75, "desc": "Los árboles frenan a los caballos y tapan las flechas."},
    {"nombre": "Colinas Escarpadas", "mod_cab": 0.65, "mod_inf": 1.15, "mod_arq": 1.35, "desc": "Altura ideal para arqueros; difícil para jinetes."},
    {"nombre": "Campo Embarrado (Lluvia)", "mod_cab": 0.70, "mod_inf": 1.10, "mod_arq": 0.70, "desc": "El barro frena los caballos y la lluvia moja los arcos."}
]

ENEMIGOS_BASE = [
    {"nombre": "Saqueadores del Camino", "inf": 7, "arq": 2, "cab": 0, "oro": 65, "renombre": 8, "exp": 35, "faccion": None},
    {"nombre": "Bandidos del Bosque", "inf": 5, "arq": 9, "cab": 0, "oro": 95, "renombre": 14, "exp": 55, "faccion": None},
    {"nombre": "Incursores del Mar (Nords)", "inf": 14, "arq": 3, "cab": 0, "oro": 180, "renombre": 24, "exp": 95, "faccion": None},
    {"nombre": "Bandidos de la Estepa", "inf": 2, "arq": 5, "cab": 9, "oro": 165, "renombre": 22, "exp": 85, "faccion": None},
    {"nombre": "Patrulla de Guerra Enemiga", "inf": 16, "arq": 10, "cab": 8, "oro": 320, "renombre": 45, "exp": 160, "faccion": "HOSTIL"},
    {"nombre": "Ejército de un Lord Vasallo", "inf": 28, "arq": 18, "cab": 14, "oro": 650, "renombre": 85, "exp": 300, "faccion": "HOSTIL"},
]

class MundoWarband:
    def __init__(self):
        self.datos = {}
        self.nueva_partida_base()

    def nueva_partida_base(self):
        mundo = []
        for idx, lug in enumerate(LUGARES_INICIALES):
            mundo.append({
                "id": idx,
                "ciudad": lug["nombre"],
                "aldea": lug["aldea"],
                "faccion": lug["faccion"],
                "barato": lug["barato"],
                "caro": lug["caro"],
                "es_feudo_jugador": False,
                "es_feudo_aldea": False,
                "aldea_saqueada_dias": 0,
                "rel_ciudad": 0,
                "rel_aldea": 0,
                "empresa": None,
                "guarnicion": random.randint(45, 75)
            })

        rel_facciones = {fac: 0 for fac in FACCIONES}

        self.datos = {
            "creado": False,
            "nombre": "Aventurero",
            "dia": 1,
            "ciudad_id": 0,
            "en_aldea": False,
            "denares": 100,
            "comida": 15,
            "moral": 80,
            "renombre": 10,
            "honor": 0,
            "noble": False,
            "rango_politico": "Aventurero Libre",
            "faccion_jugador": None,
            "stats": {"fuerza": 5, "agilidad": 5, "inteligencia": 5, "carisma": 5},
            "skills": {
                "liderazgo": 1, "tactica": 1, "cirugia": 0, "ingenieria": 0,
                "saqueo": 0, "comercio": 0, "persuasion": 0, "rastreo": 0,
                "orientacion": 0, "golpe_contundente": 1
            },
            "tropas": {"reclutas": 4, "infanteria": 1, "arqueros": 1, "caballeria": 0},
            "heridos": {"reclutas": 0, "infanteria": 0, "arqueros": 0, "caballeria": 0},
            "exp_tropas": 0,
            "prisioneros": 0,
            "companeros": [],
            "inventario": {},
            "mundo": mundo,
            "rel_facciones": rel_facciones,
            "batalla": None
        }

    def aplicar_creacion(self, nombre, padre, infancia, juventud, motivo):
        self.nueva_partida_base()
        self.datos["nombre"] = nombre.strip() or "Aventurero"
        p = CREACION_PADRE[padre]
        i = CREACION_INFANCIA[infancia]
        j = CREACION_JUVENTUD[juventud]
        m = CREACION_MOTIVO[motivo]

        self.datos["denares"] = p["denares"]
        self.datos["renombre"] = p["renombre"]
        self.datos["honor"] = p["honor"]
        self.datos["noble"] = p["noble"]

        for origen in [p, i, j, m]:
            for st, val in origen.get("stats", {}).items():
                self.datos["stats"][st] += val
            for sk, val in origen.get("skills", {}).items():
                self.datos["skills"][sk] += val

        self.datos["creado"] = True
        self.guardar()

    def skill_efectiva(self, nombre_skill):
        base = self.datos["skills"].get(nombre_skill, 0)
        bonus_comp = 0
        for c_nom in self.datos["companeros"]:
            for c_db in COMPANEROS_DB:
                if c_db["nombre"] == c_nom and c_db["skill"] == nombre_skill:
                    bonus_comp = max(bonus_comp, c_db["bonus"])
        return base + bonus_comp

    def total_tropas(self):
        return sum(self.datos["tropas"].values())

    def total_heridos(self):
        return sum(self.datos["heridos"].values())

    def limite_tropas(self):
        lid = self.skill_efectiva("liderazgo")
        car = self.datos["stats"]["carisma"]
        ren = self.datos["renombre"]
        return 15 + (lid * 8) + car + (ren // 20)

    def lugar_actual(self):
        return self.datos["mundo"][self.datos["ciudad_id"]]

    def guardar(self):
        try:
            with open(RUTA_SAVE, "w", encoding="utf-8") as f:
                json.dump(self.datos, f, ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False

    def cargar(self):
        if os.path.exists(RUTA_SAVE):
            try:
                with open(RUTA_SAVE, "r", encoding="utf-8") as f:
                    self.datos = json.load(f)
                return True
            except Exception:
                return False
        return False

    def avanzar_dia(self):
        eventos = []
        self.data_dia = self.datos["dia"] + 1
        self.datos["dia"] = self.data_dia

        for lug in self.datos["mundo"]:
            if lug["aldea_saqueada_dias"] > 0:
                lug["aldea_saqueada_dias"] -= 1

        for tipo in self.datos["heridos"]:
            if self.datos["heridos"][tipo] > 0:
                curados = min(self.datos["heridos"][tipo], 1 + self.skill_efectiva("cirugia") // 2)
                self.datos["heridos"][tipo] -= curados
                self.datos["tropas"][tipo] += curados
                eventos.append(f"Se recuperan {curados} heridos ({tipo}).")

        consumo = max(1, (self.total_tropas() + len(self.datos["companeros"])) // 4)
        if self.datos["comida"] >= consumo:
            self.datos["comida"] -= consumo
            self.datos["moral"] = min(100, self.datos["moral"] + 1)
        else:
            self.datos["comida"] = 0
            self.datos["moral"] = max(5, self.datos["moral"] - 12)
            eventos.append("¡HAMBRE! Sin comida la moral cae.")

        if self.datos["dia"] % 7 == 0:
            ingresos = 0
            for lug in self.datos["mundo"]:
                if lug["empresa"]:
                    ingresos += 180
                if lug["es_feudo_jugador"]:
                    ingresos += 450
                if lug["es_feudo_aldea"] and lug["aldea_saqueada_dias"] == 0:
                    ingresos += 220

            t = self.datos["tropas"]
            salarios = t["reclutas"]*2 + t["infanteria"]*5 + t["arqueros"]*6 + t["caballeria"]*11 + len(self.datos["companeros"])*15
            lid_desc = max(0.5, 1.0 - self.skill_efectiva("liderazgo") * 0.05)
            salarios = int(salarios * lid_desc)

            balance = ingresos - salarios
            self.datos["denares"] += balance
            eventos.append(f"Semana (Día {self.datos['dia']}): +{ingresos} rentas / -{salarios} salarios.")
            if self.datos["denares"] < 0:
                self.datos["denares"] = 0
                self.datos["moral"] = max(5, self.datos["moral"] - 20)
                eventos.append("¡IMPAGO! Riesgo de deserción.")

        self.guardar()
        return eventos

    def iniciar_batalla(self, enemigo_dict, es_saqueo=False, es_asedio=False):
        terreno = random.choice(TERRENOS)
        ene = enemigo_dict.copy()
        self.datos["batalla"] = {
            "enemigo": ene,
            "terreno": terreno,
            "municion_arq": 100,
            "moral_ene": 85,
            "es_saqueo": es_saqueo,
            "es_asedio": es_asedio,
            "postura_ene": random.choice(["MURO CERRADO", "LLUVIA DE FLECHAS", "CARGA DE FLANCO", "AVANCE ABIERTO"])
        }

    def resolver_turno_batalla(self, orden):
        b = self.datos["batalla"]
        ene = b["enemigo"]
        ter = b["terreno"]
        t = self.datos["tropas"]

        tac = self.skill_efectiva("tactica")
        cir = self.skill_efectiva("cirugia")
        fuerza_cmd = self.datos["stats"]["fuerza"] + self.datos["skills"].get("golpe_contundente", 1)

        bonus_tac = 1.0 + (tac * 0.10)
        bonus_moral = 1.15 if self.datos["moral"] >= 75 else (0.80 if self.datos["moral"] < 40 else 1.0)

        p_inf = t["reclutas"]*1.5 + t["infanteria"]*4.5 * ter["mod_inf"]
        p_arq = t["arqueros"]*5.0 * ter["mod_arq"] * (1.0 if b["municion_arq"] > 0 else 0.25)
        p_cab = t["caballeria"]*7.5 * ter["mod_cab"] * (0.3 if b["es_asedio"] else 1.0)

        poder_jug = (p_inf + p_arq + p_cab + fuerza_cmd*2) * bonus_tac * bonus_moral
        poder_ene = (ene["inf"]*4.5*ter["mod_inf"] + ene["arq"]*5.0*ter["mod_arq"] + ene["cab"]*7.5*ter["mod_cab"])

        postura = b["postura_ene"]
        m_jug, m_ene = 1.0, 1.0
        relato = ""

        if orden == "MURO_ESCUDOS":
            if postura == "CARGA DE FLANCO":
                m_jug, m_ene = 1.85, 0.35
                b["moral_ene"] -= 25
                relato = "¡MURO INFRANQUEABLE! Tus escudos detienen la carga de caballería."
            elif postura == "LLUVIA DE FLECHAS":
                m_jug, m_ene = 1.05, 0.40
                relato = "Alzas los escudos en tortuga; apenas sufres bajas por flechas."
            else:
                m_jug, m_ene = 1.10, 0.90
                relato = "Mantienes una línea sólida de infantería en el frente."

        elif orden == "DESCARGA_ARQUEROS":
            if t["arqueros"] == 0 or b["municion_arq"] <= 0:
                m_jug = 0.45
                relato = "¡Sin flechas o sin arqueros! Apenas hostigas al enemigo."
            else:
                b["municion_arq"] = max(0, b["municion_arq"] - 35)
                if postura == "AVANCE ABIERTO":
                    m_jug, m_ene = 1.95, 0.45
                    b["moral_ene"] -= 22
                    relato = "¡LLUVIA MORTAL! Tus arqueros acribillan su avance abierto."
                elif postura == "MURO CERRADO":
                    m_jug, m_ene = 0.65, 1.05
                    relato = "Mal ángulo: tus flechas rebotan en sus escudos cerrados."
                else:
                    m_jug, m_ene = 1.30, 0.85
                    relato = "Tus tiradores castigan al enemigo desde la distancia."

        elif orden == "CARGA_CABALLERIA":
            if t["caballeria"] == 0 or b["es_asedio"]:
                m_jug = 0.65
                relato = "Cargas a pie sin monturas; el enemigo aprovecha tu desorden."
            elif postura == "LLUVIA DE FLECHAS":
                m_jug, m_ene = 2.10, 0.30
                b["moral_ene"] -= 30
                relato = "¡CARGA ARROLLADORA! Tus jinetes aplastan a sus arqueros."
            elif postura == "MURO CERRADO":
                m_jug, m_ene = 0.50, 1.75
                relato = "¡DESASTRE! Tus caballos chocan contra un muro de picas y escudos."
            else:
                m_jug, m_ene = 1.45, 0.80
                b["moral_ene"] -= 15
                relato = "Tu caballería rompe el centro enemigo."

        elif orden == "FLANQUEO_COMANDANTE":
            if random.random() < (0.40 + tac * 0.09):
                m_jug, m_ene = 1.80, 0.45
                b["moral_ene"] -= 28
                relato = "¡GENIALIDAD TÁCTICA! Lideras un flanqueo sorpresa por su retaguardia."
            else:
                m_jug, m_ene = 0.60, 1.45
                relato = "El enemigo detecta tu maniobra y golpea tu flanco."

        bajas_ene = max(1, int((poder_jug * m_jug) / 6.5))
        bajas_jug_tot = max(0, int((poder_ene * m_ene) / 9.5))

        for k in ["inf", "arq", "cab"]:
            q = min(ene[k], bajas_ene)
            ene[k] -= q
            bajas_ene -= q

        muertos_txt, heridos_txt = [], []
        prob_herido = min(0.75, 0.25 + cir * 0.08)
        for k, nom in [("reclutas", "Reclutas"), ("infanteria", "Infantería"), ("arqueros", "Arqueros"), ("caballeria", "Caballería")]:
            q = min(t[k], bajas_jug_tot)
            if q > 0:
                t[k] -= q
                bajas_jug_tot -= q
                heridos_k = sum(1 for _ in range(q) if random.random() < prob_herido)
                muertos_k = q - heridos_k
                self.datos["heridos"][k] += heridos_k
                if muertos_k > 0:
                    muertos_txt.append(f"{muertos_k} {nom}")
                if heridos_k > 0:
                    heridos_txt.append(f"{heridos_k} {nom}")

        ene_vivos = ene["inf"] + ene["arq"] + ene["cab"]
        huye_enemigo = (ene_vivos > 0 and b["moral_ene"] <= 20)

        if ene_vivos <= 0 or huye_enemigo:
            saq_bonus = 1.0 + (self.skill_efectiva("saqueo") * 0.15)
            botin = int(ene["oro"] * saq_bonus)
            pris = max(0, ene_vivos + random.randint(1, 4))
            self.datos["denares"] += botin
            self.datos["renombre"] += ene["renombre"]
            self.datos["exp_tropas"] += ene["exp"]
            self.datos["prisioneros"] += pris
            self.datos["moral"] = min(100, self.datos["moral"] + 10)
            self.datos["batalla"] = None

            motivo_fin = "¡EL ENEMIGO ENTRA EN PÁNICO Y HUYE!" if huye_enemigo else "¡EJÉRCITO ENEMIGO ANIQUILADO!"
            if b["es_saqueo"]:
                lug = self.lugar_actual()
                lug["aldea_saqueada_dias"] = 8
                lug["rel_aldea"] = -50
                self.datos["honor"] -= 4
                self.datos["rel_facciones"][lug["faccion"]] -= 25
                motivo_fin += f"\nHas saqueado y quemado {lug['aldea']} (+{botin} denares, -4 Honor)."
            elif b["es_asedio"]:
                lug = self.lugar_actual()
                lug["es_feudo_jugador"] = True
                lug["faccion"] = self.datos["faccion_jugador"] or f"Reino de {self.datos['nombre']}"
                self.datos["rango_politico"] = "Rey Independiente"
                motivo_fin += f"\n¡HAS CONQUISTADO {lug['ciudad'].upper()}! Ahora es tu feudo."

            self.guardar()
            return True, f"{relato}\n\n{motivo_fin}\nBotín: +{botin} denares | Renombre: +{ene['renombre']} | Prisioneros: +{pris}"

        if self.total_tropas() <= 0:
            self.datos["batalla"] = None
            self.datos["denares"] = max(0, self.datos["denares"] // 2)
            self.datos["prisioneros"] = 0
            self.datos["moral"] = 35
            self.guardar()
            return True, f"{relato}\n\n¡DERROTA TOTAL! Toda tu compañía ha caído y te roban la mitad del oro."

        b["postura_ene"] = random.choice(["MURO CERRADO", "LLUVIA DE FLECHAS", "CARGA DE FLANCO", "AVANCE ABIERTO"])
        resumen = f"{relato}\n"
        resumen += f"Bajas -> Muertos: {', '.join(muertos_txt) or '0'} | Heridos (Cirugía): {', '.join(heridos_txt) or '0'}\n"
        resumen += f"Enemigos: {ene_vivos} (Inf:{ene['inf']} Arq:{ene['arq']} Cab:{ene['cab']}) | Moral Ene: {max(0, b['moral_ene'])}%\n"
        resumen += f"Munición Arqueros: {b['municion_arq']}%\n\n"
        resumen += f"SIGUIENTE MOVIMIENTO ENEMIGO: {b['postura_ene']}"
        return False, resumen

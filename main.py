import os, sys, random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.core.window import Window
from kivy.animation import Animation

Window.clearcolor = (0.07, 0.055, 0.04, 1)

from datos_calradia import CREACION_PADRE, CREACION_INFANCIA, CREACION_JUVENTUD, CREACION_MOTIVO, FACCIONES, PRECIOS_BASE, COMPANEROS_DB
from motor_warband import MundoWarband, ENEMIGOS_BASE
from notificaciones import programar_notificacion_diaria_19h
from escenas_kivy import EscudoPortada, EscenaJuego

EMPRESAS_TIPOS = {"Molino de grano": 150, "Herrería de armas": 220, "Cervecería": 180, "Telar de seda": 260, "Curtiduría": 190}
try:
    from expansion_politica import LORES_POR_CIUDAD, DAMAS_POR_CIUDAD, generar_mision_lord
except Exception:
    LORES_POR_CIUDAD, DAMAS_POR_CIUDAD = {}, {}
    def generar_mision_lord(ciudad, lord): return {"desc": f"Patrullar caminos cerca de {ciudad}", "recompensa": 300, "completada": False}

try:
    from companeros_interaccion import HISTORIAS_COMPANEROS, NIVELES_EQUIPO
except Exception:
    HISTORIAS_COMPANEROS = {}
    NIVELES_EQUIPO = ["Equipo Básico", "Equipo Reforzado", "Armadura de Placas", "Equipo Maestro"]

MANUAL_TEXTO = """MANUAL DEL COMANDANTE DE CALRADIA

I. SUPERVIVENCIA Y PRIMEROS PASOS
- Recluta voluntarios en las aldeas (40 denares = 4 reclutas) y mantén comida suficiente.
- Patrulla los caminos para ganar experiencia y prisioneros. Véndelos en la taberna (35 denares/u).

II. COMERCIO Y EMPRESAS PRODUCTIVAS
- Compra barato en el Mercado local y vende caro en otras regiones.
- Con 1.500 denares abre una empresa productiva para cobrar rentas cada semana.

III. TÁCTICA Y DIPLOMACIA
- Muro de Escudos frena caballería; Arqueros diezman infantería; Caballería arrolla arqueros.
- En la Sala del Castillo cumple misiones de Lores, corteja Damas o jura vasallaje con 150 de fama."""

class WarbandApp(App):
    def build(self):
        self.title = "Calradia"
        self.juego = MundoWarband()
        os.makedirs(self.user_data_dir, exist_ok=True)
        self.juego.archivo_guardado = os.path.join(self.user_data_dir, "partida_calradia.json")
        self.pestana = "MUNDO"
        self.subvista = "PRINCIPAL"
        self.escena_actual = "CIUDAD"
        self.mensaje = "Bienvenido a Calradia. Elige tu destino."
        self.raiz = BoxLayout(orientation="vertical")
        self.mostrar_inicio()
        return self.raiz

    def lbl(self, texto, color=(0.91, 0.86, 0.77, 1), sp=14, bold=False, halign="left"):
        l = Label(text=texto, color=color, font_size=f"{sp}sp", bold=bold, halign=halign, valign="middle", size_hint_y=None)
        l.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 22, None)))
        l.bind(texture_size=lambda inst, ts: setattr(inst, "height", ts[1] + 16))
        return l

    def btn(self, texto, bg, cmd, alto=48):
        b = Button(text=f">  {texto}", background_normal="", background_color=bg, color=(0.95, 0.90, 0.67, 1),
                   font_size="13sp", bold=True, halign="left", valign="middle", size_hint_y=None, height=f"{alto}dp")
        b.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 24, None)))
        b.bind(on_release=lambda *a: cmd())
        return b

    def mostrar_inicio(self):
        self.raiz.clear_widgets()
        cont = FloatLayout()
        box = BoxLayout(orientation="vertical", padding=20, spacing=10, size_hint=(1, 1))
        box.add_widget(EscudoPortada(size_hint_y=0.38))
        box.add_widget(self.lbl("MOUNT & BLADE\nWARBAND: CALRADIA", (0.79, 0.63, 0.31, 1), 23, True, "center"))
        box.add_widget(self.lbl("Creado por Roberwan", (0.91, 0.86, 0.77, 1), 15, True, "center"))
        box.add_widget(self.lbl("Obra creada por un aficionado sin ánimo de lucro.\nAdaptación de rol en texto inspirada en el universo original.", (0.62, 0.57, 0.49, 1), 11, False, "center"))
        box.add_widget(self.btn("PUERTAS DE CALRADIA", (0.14, 0.24, 0.14, 1), lambda: self.animar_puertas(cont), 56))
        box.add_widget(self.btn("MANUAL DEL COMANDANTE", (0.24, 0.18, 0.11, 1), self.mostrar_manual_inicio, 52))
        cont.add_widget(box)
        self.raiz.add_widget(cont)

    def animar_puertas(self, cont):
        izq = Button(text="CAL", background_normal="", background_color=(0.16, 0.11, 0.07, 1), color=(0.79, 0.63, 0.31, 1), font_size="22sp", bold=True, size_hint=(0.5, 1), pos_hint={"x": 0, "y": 0})
        der = Button(text="RADIA", background_normal="", background_color=(0.16, 0.11, 0.07, 1), color=(0.79, 0.63, 0.31, 1), font_size="22sp", bold=True, size_hint=(0.5, 1), pos_hint={"x": 0.5, "y": 0})
        cont.add_widget(izq); cont.add_widget(der)
        Animation(pos_hint={"x": -0.52, "y": 0}, duration=0.65, t="in_out_quad").start(izq)
        anim_d = Animation(pos_hint={"x": 1.02, "y": 0}, duration=0.65, t="in_out_quad")
        anim_d.bind(on_complete=lambda *a: self.entrar_juego())
        anim_d.start(der)

    def mostrar_manual_inicio(self):
        self.raiz.clear_widgets()
        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=16, spacing=10, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(MANUAL_TEXTO, (0.91, 0.86, 0.77, 1), 13))
        c.add_widget(self.btn("VOLVER A LA PORTADA", (0.14, 0.24, 0.14, 1), self.mostrar_inicio, 54))
        sc.add_widget(c)
        self.raiz.add_widget(sc)

    def entrar_juego(self):
        programar_notificacion_diaria_19h()
        if not self.juego.cargar() or not self.juego.datos.get("creado"):
            self.mostrar_creacion()
        else:
            self.escena_actual = "ALDEA" if self.juego.datos.get("en_aldea") else "CIUDAD"
            self.mensaje = f"Partida cargada en {self.juego.lugar_actual()['ciudad']}."
            self.dibujar()
    def mostrar_creacion(self):
        self.raiz.clear_widgets()
        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=14, spacing=10, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl("CREACIÓN DE PERSONAJE", (0.79, 0.63, 0.31, 1), 18, True))
        ent = TextInput(text="Roberwan", multiline=False, size_hint_y=None, height="44dp")
        c.add_widget(ent)
        sp1 = Spinner(text=list(CREACION_PADRE.keys())[0], values=list(CREACION_PADRE.keys()), size_hint_y=None, height="46dp")
        sp2 = Spinner(text=list(CREACION_INFANCIA.keys())[0], values=list(CREACION_INFANCIA.keys()), size_hint_y=None, height="46dp")
        sp3 = Spinner(text=list(CREACION_JUVENTUD.keys())[0], values=list(CREACION_JUVENTUD.keys()), size_hint_y=None, height="46dp")
        sp4 = Spinner(text=list(CREACION_MOTIVO.keys())[0], values=list(CREACION_MOTIVO.keys()), size_hint_y=None, height="46dp")
        for s in (sp1, sp2, sp3, sp4): c.add_widget(s)
        def ok():
            self.juego.aplicar_creacion(ent.text, sp1.text, sp2.text, sp3.text, sp4.text)
            self.dibujar()
        c.add_widget(self.btn("COMENZAR AVENTURA", (0.14, 0.24, 0.14, 1), ok, 56))
        sc.add_widget(c)
        self.raiz.add_widget(sc)

    def dibujar(self):
        self.raiz.clear_widgets()
        d, lug = self.juego.datos, self.juego.lugar_actual()
        sitio = lug["aldea"] if d["en_aldea"] else lug["ciudad"]
        top = self.lbl(f"DÍA {d['dia']} | {sitio} ({lug['faccion']}) | {d['denares']} DEN\nTropas: {self.juego.total_tropas()}/{self.juego.limite_tropas()} | Comida: {d['comida']} | Moral: {d['moral']}% | Fama: {d['renombre']}", (0.79, 0.63, 0.31, 1), 12, True)
        self.raiz.add_widget(top)

        esc = EscenaJuego(size_hint_y=None, height="120dp")
        tipo_esc = ("ASEDIO" if d["batalla"].get("es_asedio") else "BATALLA") if d.get("batalla") else ("ALDEA" if d["en_aldea"] else self.escena_actual)
        esc.actualizar(tipo_esc, lug["faccion"])
        self.raiz.add_widget(esc)

        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=10, spacing=6, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(self.mensaje, sp=13))

        if d.get("batalla"):
            b = d["batalla"]; ene = b["enemigo"]
            c.add_widget(self.lbl(f"BATALLA vs {ene['nombre']} ({b['terreno']['nombre']})\nEnemigos -> Inf:{ene['inf']} Arq:{ene['arq']} Cab:{ene['cab']}", (0.92, 0.38, 0.38, 1), 13, True))
            for o_txt, o_cl in [("MURO DE ESCUDOS", "MURO_ESCUDOS"), ("DESCARGA DE ARQUEROS", "DESCARGA_ARQUEROS"), ("CARGA DE CABALLERÍA", "CARGA_CABALLERIA"), ("FLANQUEO COMANDANTE", "FLANQUEO_COMANDANTE")]:
                c.add_widget(self.btn(o_txt, (0.36, 0.10, 0.10, 1), lambda k=o_cl: self.orden_batalla(k), 46))
        elif self.pestana == "MUNDO":
            if self.subvista == "VIAJAR":
                c.add_widget(self.lbl("ELIGE TU DESTINO EN CALRADIA:", (0.79, 0.63, 0.31, 1), 13, True))
                for idx, ciu in enumerate(d["mundo"]):
                    if idx != d["ciudad_id"]:
                        c.add_widget(self.btn(f"Viajar a {ciu['ciudad']} ({ciu['faccion']})", (0.17, 0.13, 0.09, 1), lambda i=idx: self.viajar_a(i), 44))
                c.add_widget(self.btn("CANCELAR VIAJE", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL", "CIUDAD"), 44))
            elif self.subvista == "MERCADO":
                c.add_widget(self.lbl(f"MERCADO DE {lug['ciudad'].upper()} (Barato: {lug['barato']} | Caro: {lug['caro']})", (0.79, 0.63, 0.31, 1), 13, True))
                for prod, base in PRECIOS_BASE.items():
                    mult = 0.7 if prod == lug["barato"] else (1.45 if prod == lug["caro"] else 1.0)
                    precio = int(base * mult)
                    tiene = d["inventario"].get(prod, 0)
                    c.add_widget(self.btn(f"Comprar {prod} ({precio} den) [Tienes: {tiene}]", (0.14, 0.24, 0.14, 1), lambda p=prod, pr=precio: self.comprar_prod(p, pr), 42))
                    if tiene > 0:
                        c.add_widget(self.btn(f"Vender 1 de {prod} (+{precio} den)", (0.29, 0.22, 0.10, 1), lambda p=prod, pr=precio: self.vender_prod(p, pr), 42))
                c.add_widget(self.btn("SALIR DEL MERCADO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL", "CIUDAD"), 44))
            elif self.subvista == "TABERNA":
                c.add_widget(self.lbl(f"TABERNA DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True))
                if d["prisioneros"] > 0:
                    c.add_widget(self.btn(f"Vender {d['prisioneros']} prisioneros (+{d['prisioneros']*35} den)", (0.29, 0.22, 0.10, 1), self.vender_prisioneros, 44))
                c.add_widget(self.btn("Invitar a una ronda (15 den = +5 moral)", (0.16, 0.22, 0.14, 1), self.ronda_taberna, 44))
                for comp in COMPANEROS_DB:
                    if comp["nombre"] not in d["companeros"]:
                        c.add_widget(self.btn(f"Contratar a {comp['nombre']} ({comp['rol']} - {comp['costo']} den)", (0.20, 0.16, 0.12, 1), lambda cp=comp: self.contratar_comp(cp), 44))
                c.add_widget(self.btn("SALIR DE LA TABERNA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL", "CIUDAD"), 44))
            elif self.subvista == "CASTILLO":
                lord = LORES_POR_CIUDAD.get(lug["ciudad"], "El Gobernador")
                dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Una Dama noble")
                c.add_widget(self.lbl(f"SALA DEL TRONO DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn(f"Hablar con {lord} (Misiones)", (0.20, 0.16, 0.28, 1), self.hablar_lord, 44))
                c.add_widget(self.btn(f"Cortejar a {dama}", (0.32, 0.14, 0.22, 1), self.cortejar_dama, 44))
                if d["renombre"] >= 150 and d["rango_politico"] == "Aventurero Libre":
                    c.add_widget(self.btn(f"Jurar Vasallaje a {lug['faccion']} (150+ Fama)", (0.28, 0.22, 0.10, 1), self.jurar_vasallaje, 44))
                c.add_widget(self.btn("SALIR DEL CASTILLO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL", "CIUDAD"), 44))
            else:
                c.add_widget(self.btn("PATRULLAR ALREDEDORES", (0.36, 0.10, 0.10, 1), self.patrullar, 45))
                c.add_widget(self.btn("VIAJAR A OTRA CIUDAD", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("VIAJAR", "CIUDAD"), 45))
                if d["en_aldea"]:
                    c.add_widget(self.btn(f"VOLVER A {lug['ciudad'].upper()}", (0.20, 0.16, 0.11, 1), self.alternar_aldea, 45))
                    c.add_widget(self.btn("RECLUTAR VOLUNTARIOS (40 den = 4 reclutas)", (0.14, 0.24, 0.14, 1), self.reclutar, 45))
                else:
                    c.add_widget(self.btn(f"IR A ALDEA DE {lug['aldea'].upper()}", (0.16, 0.24, 0.14, 1), self.alternar_aldea, 45))
                    c.add_widget(self.btn("COMPRAR PROVISIONES (20 den = +15 comida)", (0.14, 0.24, 0.14, 1), self.comida, 45))
                    c.add_widget(self.btn("ENTRAR AL MERCADO", (0.29, 0.22, 0.10, 1), lambda: self.ir_subvista("MERCADO", "CIUDAD"), 45))
                    c.add_widget(self.btn("ENTRAR A LA TABERNA", (0.18, 0.15, 0.13, 1), lambda: self.ir_subvista("TABERNA", "TABERNA"), 45))
                    c.add_widget(self.btn("ENTRAR A LA SALA DEL CASTILLO", (0.22, 0.16, 0.28, 1), lambda: self.ir_subvista("CASTILLO", "CASTILLO"), 45))
                    c.add_widget(self.btn("PARTICIPAR EN TORNEO REAL (100 den)", (0.28, 0.20, 0.09, 1), self.torneo, 45))
                    c.add_widget(self.btn("ABRIR EMPRESA PRODUCTIVA (1.500 den)", (0.14, 0.22, 0.24, 1), self.empresa, 45))
                    c.add_widget(self.btn(f"ASEDIAR {lug['ciudad'].upper()} (Guarnición: {lug['guarnicion']})", (0.29, 0.07, 0.07, 1), self.asediar, 45))
        elif self.pestana == "EJERCITO":
            t = d["tropas"]
            c.add_widget(self.lbl(f"TROPAS: Rec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}\nEXP:{d['exp_tropas']}/25 | Prisioneros:{d['prisioneros']}", sp=13))
            c.add_widget(self.btn("ASCENDER RECLUTA (25 den + 25 EXP)", (0.14, 0.24, 0.14, 1), self.ascender, 45))
            c.add_widget(self.btn("RECLUTAR PRISIONERO A TU EJÉRCITO", (0.22, 0.17, 0.11, 1), self.reclutar_prisionero, 45))
            c.add_widget(self.lbl("COMPAÑEROS EN TU COMPAÑÍA:", (0.79, 0.63, 0.31, 1), 13, True))
            for comp in d["companeros"]:
                nv = d.setdefault("equipo_companeros", {}).get(comp, 0)
                c.add_widget(self.btn(f"{comp} (Equipo Nv.{nv}) - Hablar / Mejorar", (0.18, 0.14, 0.10, 1), lambda x=comp: self.interaccion_companero(x), 45))
        elif self.pestana == "HEROE":
            st = d["stats"]
            c.add_widget(self.lbl(f"{d['nombre'].upper()} | {d['rango_politico']} | Puntos libres: {d['puntos_stat']}\nFuerza:{st['fuerza']} Agilidad:{st['agilidad']} Inteligencia:{st['inteligencia']} Carisma:{st['carisma']}\nLiderazgo:{self.juego.skill_efectiva('liderazgo')} Táctica:{self.juego.skill_efectiva('tactica')} Cirugía:{self.juego.skill_efectiva('cirugia')} Ingeniería:{self.juego.skill_efectiva('ingenieria')}", sp=13))
            if d["puntos_stat"] > 0:
                for atr in ("fuerza", "agilidad", "inteligencia", "carisma"):
                    c.add_widget(self.btn(f"+1 {atr.upper()}", (0.14, 0.24, 0.14, 1), lambda a=atr: self.subir_atr(a), 44))
            feudos = [ciu["ciudad"] for ciu in d["mundo"] if ciu.get("dueno_jugador")]
            c.add_widget(self.lbl("TUS FEUDOS: " + (", ".join(feudos) if feudos else "Ninguno aún"), (0.79, 0.63, 0.31, 1), 13, True))
            if feudos:
                c.add_widget(self.btn("COBRAR IMPUESTOS DE TUS FEUDOS", (0.28, 0.22, 0.10, 1), self.cobrar_feudos, 44))
        elif self.pestana == "MANUAL":
            c.add_widget(self.lbl(MANUAL_TEXTO, (0.91, 0.86, 0.77, 1), 13))

        sc.add_widget(c)
        self.raiz.add_widget(sc)

        nav = BoxLayout(size_hint_y=None, height="48dp", spacing=2)
        for et, cl in [("MUNDO","MUNDO"), ("EJÉRCITO","EJERCITO"), ("HÉROE","HEROE"), ("MANUAL","MANUAL"), ("GUARDAR","GUARDAR")]:
            b = Button(text=et, background_normal="", background_color=(0.14, 0.24, 0.14, 1) if self.pestana==cl else (0.15, 0.11, 0.08, 1), color=(0.95, 0.90, 0.67, 1), font_size="11sp", bold=True)
            b.bind(on_release=lambda inst, k=cl: self.nav_click(k))
            nav.add_widget(b)
        self.raiz.add_widget(nav)
    def ir_subvista(self, sub, esc):
        self.subvista = sub; self.escena_actual = esc; self.dibujar()

    def nav_click(self, k):
        if k == "GUARDAR": self.juego.guardar(); self.mensaje = "Partida guardada correctamente."
        else: self.pestana = k; self.subvista = "PRINCIPAL"
        self.dibujar()

    def alternar_aldea(self):
        self.juego.datos["en_aldea"] = not self.juego.datos["en_aldea"]
        self.escena_actual = "ALDEA" if self.juego.datos["en_aldea"] else "CIUDAD"
        self.mensaje = f"Entras en {'la aldea de ' + self.juego.lugar_actual()['aldea'] if self.juego.datos['en_aldea'] else self.juego.lugar_actual()['ciudad']}."
        self.dibujar()

    def orden_batalla(self, k):
        _, self.mensaje = self.juego.resolver_turno_batalla(k); self.dibujar()

    def patrullar(self):
        self.juego.avanzar_dia()
        tot = self.juego.total_tropas()
        pool = ENEMIGOS_BASE[:2] if tot < 12 else (ENEMIGOS_BASE[:4] if tot < 24 else ENEMIGOS_BASE)
        self.juego.iniciar_batalla(random.choice(pool))
        self.mensaje = "¡Patrulla enemiga avistada!"
        self.dibujar()

    def viajar_a(self, idx):
        d = self.juego.datos; d["en_aldea"] = False; d["ciudad_id"] = idx
        self.subvista = "PRINCIPAL"; self.escena_actual = "CIUDAD"
        evs = self.juego.avanzar_dia()
        self.mensaje = f"Viajas hasta {self.juego.lugar_actual()['ciudad']}. " + " ".join(evs)
        self.dibujar()

    def reclutar(self):
        d = self.juego.datos
        if d["denares"] >= 40 and self.juego.total_tropas() + 4 <= self.juego.limite_tropas():
            d["denares"] -= 40; d["tropas"]["reclutas"] += 4; self.mensaje = "Reclutas 4 voluntarios de la aldea."
        else: self.mensaje = "Sin denares suficientes o límite alcanzado."
        self.dibujar()

    def comida(self):
        d = self.juego.datos
        if d["denares"] >= 20: d["denares"] -= 20; d["comida"] += 15; self.mensaje = "+15 Provisiones añadidas."
        else: self.mensaje = "Necesitas 20 denares."
        self.dibujar()

    def comprar_prod(self, prod, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio; d["inventario"][prod] = d["inventario"].get(prod, 0) + 1
            self.mensaje = f"Compras 1 de {prod} por {precio} denares."
        else: self.mensaje = "No tienes suficientes denares."
        self.dibujar()

    def vender_prod(self, prod, precio):
        d = self.juego.datos
        if d["inventario"].get(prod, 0) > 0:
            d["inventario"][prod] -= 1
            if d["inventario"][prod] <= 0: del d["inventario"][prod]
            d["denares"] += precio; self.mensaje = f"Vendes 1 de {prod} por +{precio} denares."
        self.dibujar()

    def vender_prisioneros(self):
        d = self.juego.datos; pago = d["prisioneros"] * 35
        d["denares"] += pago; d["prisioneros"] = 0; self.mensaje = f"Vendes tus prisioneros por {pago} denares."
        self.dibujar()

    def ronda_taberna(self):
        d = self.juego.datos
        if d["denares"] >= 15:
            d["denares"] -= 15; d["moral"] = min(100, d["moral"] + 5)
            self.mensaje = "Invitas a una ronda en la taberna (+5 moral de la compañía)."
        else: self.mensaje = "Necesitas 15 denares."
        self.dibujar()

    def contratar_comp(self, comp):
        d = self.juego.datos
        if d["denares"] >= comp["costo"]:
            d["denares"] -= comp["costo"]; d["companeros"].append(comp["nombre"])
            self.mensaje = f"¡{comp['nombre']} ({comp['rol']}) se une a tu compañía!"
        else: self.mensaje = f"Necesitas {comp['costo']} denares para contratar a {comp['nombre']}."
        self.dibujar()

    def hablar_lord(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        lord = LORES_POR_CIUDAD.get(lug["ciudad"], "El Gobernador")
        if d.get("mision_activa"):
            m = d["mision_activa"]
            if m.get("completada"):
                d["denares"] += m["recompensa"]; d["renombre"] += 20; d["mision_activa"] = None
                self.mensaje = f"¡Misión completada! {lord} te entrega {m['recompensa']} denares y +20 de fama."
            else:
                self.mensaje = f"{lord}: «Aún espero que completes tu encargo: {m['desc']}»."
        else:
            d["mision_activa"] = generar_mision_lord(lug["ciudad"], lord)
            self.mensaje = f"{lord}: «Demuestra tu valía: {d['mision_activa']['desc']}»."
        self.dibujar()

    def cortejar_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Una Dama de la corte")
        rel = d.setdefault("relaciones_damas", {})
        rel[dama] = rel.get(dama, 0) + 5
        d["renombre"] += 5
        self.mensaje = f"Conversas con {dama}. Vuestra afinidad sube a {rel[dama]} (+5 fama)."
        self.dibujar()

    def jurar_vasallaje(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["rango_politico"] = f"Vasallo de {lug['faccion']}"
        lug["dueno_jugador"] = True
        self.mensaje = f"¡Juras lealtad a {lug['faccion']} y recibes {lug['ciudad']} como tu primer feudo!"
        self.dibujar()

    def cobrar_feudos(self):
        d = self.juego.datos
        feudos = [ciu for ciu in d["mundo"] if ciu.get("dueno_jugador")]
        oro = len(feudos) * 450
        d["denares"] += oro
        self.mensaje = f"Recaudas {oro} denares en impuestos de tus {len(feudos)} feudos."
        self.dibujar()

    def torneo(self):
        d = self.juego.datos
        if d["denares"] < 100: self.mensaje = "Necesitas 100 denares para apostar en el torneo."
        else:
            d["denares"] -= 100
            prob = min(0.85, 0.35 + d["stats"]["fuerza"] * 0.03 + d["stats"]["agilidad"] * 0.03)
            if random.random() < prob:
                d["denares"] += 350; d["renombre"] += 25; d["moral"] = min(100, d["moral"] + 8)
                self.mensaje = "¡CAMPEÓN DEL TORNEO! Ganas 350 denares y +25 de renombre."
            else: self.mensaje = "Caes en la ronda final del torneo y pierdes tu apuesta."
        self.dibujar()

    def empresa(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if lug["ciudad"] in d.get("empresas", {}):
            self.mensaje = f"Ya posees una empresa en {lug['ciudad']} ({d['empresas'][lug['ciudad']]})."
        elif d["denares"] >= 1500:
            d["denares"] -= 1500; tipo = random.choice(list(EMPRESAS_TIPOS.keys()))
            d.setdefault("empresas", {})[lug["ciudad"]] = tipo
            self.mensaje = f"Abres un taller de {tipo} en {lug['ciudad']} (genera renta semanal)."
        else: self.mensaje = "Necesitas 1.500 denares para abrir una empresa productiva."
        self.dibujar()

    def ascender(self):
        d = self.juego.datos; esp = FACCIONES[self.juego.lugar_actual()["faccion"]]["tropa_esp"]
        if d["tropas"]["reclutas"] > 0 and d["exp_tropas"] >= 25 and d["denares"] >= 25:
            d["denares"] -= 25; d["exp_tropas"] -= 25; d["tropas"]["reclutas"] -= 1; d["tropas"][esp] += 1; self.mensaje = f"¡Recluta ascendido a {esp}!"
        else: self.mensaje = "Necesitas 1 recluta, 25 EXP y 25 denares."
        self.dibujar()

    def reclutar_prisionero(self):
        d = self.juego.datos
        if d["prisioneros"] > 0 and self.juego.total_tropas() < self.juego.limite_tropas():
            d["prisioneros"] -= 1; d["tropas"]["infanteria"] += 1; d["moral"] = max(20, d["moral"] - 5)
            self.mensaje = "Convences a un prisionero para unirse a tu infantería (-5 moral)."
        else: self.mensaje = "No tienes prisioneros o tu compañía está llena."
        self.dibujar()

    def interaccion_companero(self, comp):
        d = self.juego.datos; eq = d.setdefault("equipo_companeros", {}); nv = eq.get(comp, 0)
        hist = HISTORIAS_COMPANEROS.get(comp, "Un leal compañero de armas."); costo = 150 * (nv + 1)
        if nv < len(NIVELES_EQUIPO) - 1 and d["denares"] >= costo:
            d["denares"] -= costo; eq[comp] = nv + 1
            self.mensaje = f"{comp}: «{hist}»\n¡Equipo mejorado a {NIVELES_EQUIPO[nv+1]} por {costo} denares!"
        else: self.mensaje = f"{comp} ({NIVELES_EQUIPO[nv]}): «{hist}» (Siguiente mejora: {costo} denares)."
        self.dibujar()

    def subir_atr(self, atr):
        d = self.juego.datos
        if d["puntos_stat"] > 0:
            d["puntos_stat"] -= 1; d["stats"][atr] += 1; self.mensaje = f"+1 a {atr.upper()}."
        self.dibujar()

    def asediar(self):
        lug = self.juego.lugar_actual()
        if self.juego.total_tropas() >= 25:
            g = lug["guarnicion"]
            self.juego.iniciar_batalla({"nombre": f"Guarnición {lug['ciudad']}", "inf": int(g*0.6), "arq": int(g*0.4), "cab": 0, "oro": 900, "renombre": 100, "exp": 350}, es_asedio=True)
            self.mensaje = f"¡Asedio a {lug['ciudad']}!"
        else: self.mensaje = "Necesitas al menos 25 soldados para asediar una ciudad."
        self.dibujar()

if __name__ == "__main__":
    WarbandApp().run()

import os, sys, random, json
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner, SpinnerOption
from kivy.graphics import Color, Rectangle, Line
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.clock import Clock

Window.clearcolor = (0.07, 0.055, 0.04, 1)

from datos_calradia import CREACION_PADRE, CREACION_INFANCIA, CREACION_JUVENTUD, CREACION_MOTIVO, FACCIONES, PRECIOS_BASE, COMPANEROS_DB
from motor_warband import MundoWarband, ENEMIGOS_BASE
from notificaciones import programar_notificacion_diaria_19h
from escenas_kivy import EscudoPortada, EscenaJuego, HojaPorton

try:
    from expansion_politica import LORES_POR_CIUDAD, DAMAS_POR_CIUDAD, PRETENDIENTES, generar_mision_lord
except Exception:
    LORES_POR_CIUDAD, DAMAS_POR_CIUDAD, PRETENDIENTES = {}, {}, {}
    def generar_mision_lord(ciudad, lord): return {"desc": f"Patrullar caminos cerca de {ciudad}", "recompensa": 300, "completada": False}

try:
    from companeros_interaccion import HISTORIAS_COMPANEROS, NIVELES_EQUIPO
except Exception:
    HISTORIAS_COMPANEROS = {}
    NIVELES_EQUIPO = ["Equipo Básico", "Equipo Reforzado", "Armadura de Placas", "Equipo Maestro"]
PAGINAS_MANUAL = [
    ("1. VIAJES Y LOGÍSTICA EN CALRADIA", "CIUDAD", "Calradia está dividida en 6 Reinos rivales y 22 Ciudades, cada una con su propia aldea asociada.\n\n• VIAJAR: Pulsa 'VIAJAR' en cualquier ciudad para elegir primero el Reino y luego la Ciudad exacta.\n• LOGÍSTICA: Cada día de marcha consume comida y entrena por la noche a tus reclutas.\n• SALARIOS: Cada 7 días pagarás el sueldo semanal y cobrarás los beneficios de tus empresas."),
    ("2. MERCADO Y RUTAS COMERCIALES", "MERCADO_ESC", "• En cada ciudad hay un producto barato y otro caro.\n• Compra mercancías donde abundan y véndelas en reinos lejanos para multiplicar tus denares."),
    ("3. EMPRESAS PRODUCTIVAS Y GREMIO", "GREMIO", "• Entra en el Gremio de cualquier ciudad y paga 1.500 denares para abrir una Tintorería, Herrería o Cervecería.\n• Cada empresa te generará +180 denares limpios cada 7 días automáticamente."),
    ("4. ARENA Y TORNEOS REALES", "TORNEO", "• Entra en la Arena de una ciudad para disputar el Torneo Real apostando por ti mismo.\n• Ganar el torneo te otorga mucho oro, +25 de Fama y te permite dedicar la victoria a una Dama en el Castillo."),
    ("5. TABERNA Y RECLUTAMIENTO VETERANO", "TABERNA", "• TABERNERO: Invita a rondas de cerveza (+Moral) o pregunta por rumores comerciales.\n• MERCENARIOS: Contrata escuadras veteranas listas para el combate.\n• VISITANTES: Habla con los 16 Compañeros rotativos, el Mercader de Libros (+1 permanente), el Viajero, el Trovador y el Intermediario de Rescates."),
    ("6. SALA DEL TRONO Y DIPLOMACIA", "CASTILLO", "• Pide misiones a los Lores para mejorar tu relación con los 6 Reinos.\n• Los Reinos declaran guerras y firman tratados de paz de forma dinámica; revisa tus relaciones reales en NOTAS."),
    ("7. CORTEJO, BODA REAL Y BANQUETES", "BODA", "• Visita a las Damas en el Castillo y recítales los poemas aprendidos del Trovador.\n• Al alcanzar 25+ de afecto podrás celebrar una Boda Real (+15 Derecho a Gobernar) y organizar banquetes."),
    ("8. ALDEAS, VOLUNTARIOS Y SAQUEOS", "ALDEA", "• Recluta voluntarios básicos a 10 denares por unidad en cualquier aldea.\n• También puedes saquear aldeas enemigas para conseguir botín rápido a cambio de perder Honor."),
    ("9. ASEDIOS Y CONQUISTA DE CIUDADES", "ASEDIO", "• Reúne al menos 25 soldados y asedia cualquier ciudad de Calradia.\n• Usa las 4 órdenes tácticas en combate para tomar sus murallas."),
    ("10. TU PROPIO REINO INDEPENDIENTE", "REINO_PROPIO", "• Si conquistas una ciudad siendo Aventurero Libre, puedes fundar tu propio Reino independiente.\n• Envía emisarios para ganar Derecho a Gobernar y reclama el trono de toda Calradia."),
    ("~ ¡BUENA SUERTE EN CALRADIA! ~", "MANUAL_FINAL", "Gracias por jugar a mi proyecto.\n\nEstá creado por una sola persona. No quiero que me invites a un café; simplemente disfrútalo.")
]
class CajaPergamino(Label):
    def __init__(self, bg=(0.11, 0.085, 0.06, 1), borde=(0.79, 0.63, 0.31, 0.72), **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*bg)
            self._r = Rectangle(pos=self.pos, size=self.size)
            Color(*borde)
            self._l = Line(rectangle=(self.x + 1, self.y + 1, max(1, self.width - 2), max(1, self.height - 2)), width=1.15)
        self.bind(pos=self._upd, size=self._upd)

    def _upd(self, *a):
        self._r.pos, self._r.size = self.pos, self.size
        self._l.rectangle = (self.x + 1, self.y + 1, max(1, self.width - 2), max(1, self.height - 2))

class BotonMedieval(Button):
    def __init__(self, bg=(0.17, 0.13, 0.09, 1), borde=(0.79, 0.63, 0.31, 0.58), **kwargs):
        kwargs.setdefault("background_normal", "")
        kwargs.setdefault("background_color", (0, 0, 0, 0))
        kwargs.setdefault("color", (0.95, 0.90, 0.67, 1))
        kwargs.setdefault("bold", True)
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*bg)
            self._r = Rectangle(pos=self.pos, size=self.size)
            Color(*borde)
            self._l = Line(rectangle=(self.x + 1, self.y + 1, max(1, self.width - 2), max(1, self.height - 2)), width=1.1)
        self.bind(pos=self._upd, size=self._upd)

    def _upd(self, *a):
        self._r.pos, self._r.size = self.pos, self.size
        self._l.rectangle = (self.x + 1, self.y + 1, max(1, self.width - 2), max(1, self.height - 2))

class OpcionSpinner(SpinnerOption):
    def __init__(self, **kwargs):
        kwargs.setdefault("background_normal", "")
        kwargs.setdefault("background_color", (0.14, 0.10, 0.07, 1))
        kwargs.setdefault("color", (0.95, 0.90, 0.67, 1))
        kwargs.setdefault("font_size", "13sp")
        kwargs.setdefault("height", "44dp")
        super().__init__(**kwargs)

class WarbandApp(App):
    def build(self):
        self.title = "Calradia"
        self.juego = MundoWarband()
        os.makedirs(self.user_data_dir, exist_ok=True)
        self.ruta_guardado = os.path.join(self.user_data_dir, "partida_calradia.json")
        self.pestana = "MUNDO"
        self.subvista = "PRINCIPAL"
        self.reino_viaje = None
        self.escena_actual = "CIUDAD"
        self.pagina_manual = 0
        self.torneo_ronda = 0
        self.torneo_apuesta = 0
        self.batalla_info = None
        self.mensaje = "Bienvenido a Calradia."
        self.raiz = BoxLayout(orientation="vertical")
        self.mostrar_inicio()
        return self.raiz

    def anotar_registro(self, texto):
        d = self.juego.datos
        reg = d.setdefault("registro_acciones", [])
        entrada = f"Día {d.get('dia', 1)}: {texto.replace(chr(10), ' ')}"
        reg.append(entrada)
        if len(reg) > 25:
            del reg[:-25]

    def guardar_partida_real(self):
        try:
            os.makedirs(self.user_data_dir, exist_ok=True)
            with open(self.ruta_guardado, "w", encoding="utf-8") as f:
                json.dump(self.juego.datos, f, ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False

    def cargar_partida_real(self):
        try:
            if not os.path.exists(self.ruta_guardado):
                return False
            with open(self.ruta_guardado, "r", encoding="utf-8") as f:
                datos_leidos = json.load(f)
            if isinstance(datos_leidos, dict) and datos_leidos.get("creado"):
                self.juego.datos.update(datos_leidos)
                return True
            return False
        except Exception:
            return False

    def lbl(self, texto, color=(0.91, 0.86, 0.77, 1), sp=14, bold=False, halign="left", caja=False):
        cls = CajaPergamino if caja else Label
        l = cls(text=texto, color=color, font_size=f"{sp}sp", bold=bold, halign=halign, valign="middle", size_hint_y=None)
        l.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 22, None)))
        l.bind(texture_size=lambda inst, ts: setattr(inst, "height", ts[1] + 18))
        return l

    def btn(self, texto, bg, cmd, alto=46):
        b = BotonMedieval(text=f">  {texto}", bg=bg, font_size="13sp", halign="left", valign="middle", size_hint_y=None, height=f"{alto}dp")
        b.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 24, None)))
        b.bind(on_release=lambda *a: cmd())
        return b

    def mostrar_inicio(self):
        self.raiz.clear_widgets()
        cont = FloatLayout()
        box = BoxLayout(orientation="vertical", padding=20, spacing=8, size_hint=(1, 1))
        box.add_widget(EscudoPortada(size_hint_y=0.28))
        box.add_widget(self.lbl("MOUNT & BLADE", (0.79, 0.63, 0.31, 1), 26, True, "center"))
        box.add_widget(self.lbl("WARBAND: CALRADIA", (0.91, 0.86, 0.77, 1), 17, True, "center"))
        lbl_estado = self.lbl("Cargando mapa de Calradia...", (0.75, 0.70, 0.62, 1), 13, False, "center")
        box.add_widget(lbl_estado)
        zona_botones = BoxLayout(orientation="vertical", spacing=8, size_hint_y=None, height="114dp")
        box.add_widget(zona_botones)
        box.add_widget(self.lbl("Creado por Roberwan", (0.91, 0.86, 0.77, 1), 15, True, "center"))
        box.add_widget(self.lbl("Obra creada por un aficionado sin ánimo de lucro.\nEsta es una adaptación de rol en texto inspirada en el universo original, por lo que sus mecánicas y eventos pueden diferir de la entrega oficial.", (0.58, 0.53, 0.46, 1), 10, False, "center"))
        cont.add_widget(box)
        self.raiz.add_widget(cont)

        def listo(*a):
            lbl_estado.text = "¡Calradia está lista!"
            b1 = BotonMedieval(text="ADELANTE", bg=(0.14, 0.25, 0.14, 1), font_size="15sp")
            b1.bind(on_release=lambda *x: self.animar_puertas(cont))
            b2 = BotonMedieval(text="CÓMO JUGAR", bg=(0.10, 0.20, 0.32, 1), font_size="15sp")
            b2.bind(on_release=lambda *x: self.abrir_manual(0))
            zona_botones.add_widget(b1); zona_botones.add_widget(b2)
        Clock.schedule_once(listo, 0.7)

    def animar_puertas(self, cont):
        izq = HojaPorton(lado="IZQ", size_hint=(0.5, 1), pos_hint={"x": -0.5, "y": 0})
        der = HojaPorton(lado="DER", size_hint=(0.5, 1), pos_hint={"x": 1.0, "y": 0})
        cont.add_widget(izq); cont.add_widget(der)
        Animation(pos_hint={"x": 0, "y": 0}, duration=0.45, t="out_quad").start(izq)
        c_der = Animation(pos_hint={"x": 0.5, "y": 0}, duration=0.45, t="out_quad")
        def abrir(*a):
            Animation(pos_hint={"x": -0.52, "y": 0}, duration=0.75, t="in_out_quad").start(izq)
            a_der = Animation(pos_hint={"x": 1.02, "y": 0}, duration=0.75, t="in_out_quad")
            a_der.bind(on_complete=lambda *x: self.entrar_juego())
            a_der.start(der)
        c_der.bind(on_complete=lambda *a: Clock.schedule_once(abrir, 0.25))
        c_der.start(der)


    def abrir_manual(self, pag):
        self.pagina_manual = max(0, min(len(PAGINAS_MANUAL) - 1, pag))
        self.raiz.clear_widgets()
        tit_esc, tipo_esc, cuerpo = PAGINAS_MANUAL[self.pagina_manual]
        self.raiz.add_widget(self.lbl(f"~ GUÍA DE CALRADIA ({self.pagina_manual + 1}/{len(PAGINAS_MANUAL)}) ~", (0.79, 0.63, 0.31, 1), 14, True, "center"))
        self.raiz.add_widget(self.lbl(tit_esc, (0.79, 0.63, 0.31, 1), 16, True, "center"))

        esc = EscenaJuego(size_hint_y=None, height="125dp")
        esc.actualizar(tipo_esc, tit_esc)
        self.raiz.add_widget(esc)

        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=14, spacing=8, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(cuerpo, (0.91, 0.86, 0.77, 1), 14, caja=True))
        sc.add_widget(c)
        self.raiz.add_widget(sc)

        barra = BoxLayout(size_hint_y=None, height="48dp", spacing=6, padding=(6, 4))
        b_atr = BotonMedieval(text="ATRÁS", bg=(0.18, 0.16, 0.14, 1))
        b_atr.bind(on_release=lambda *a: self.abrir_manual(self.pagina_manual - 1))
        es_ultima = (self.pagina_manual == len(PAGINAS_MANUAL) - 1)
        b_sig = BotonMedieval(text="CONTINUAR" if es_ultima else "SIGUIENTE", bg=(0.14, 0.25, 0.14, 1) if es_ultima else (0.10, 0.20, 0.32, 1))
        b_sig.bind(on_release=lambda *a: self.mostrar_inicio() if es_ultima else self.abrir_manual(self.pagina_manual + 1))
        b_sal = BotonMedieval(text="SALIR", bg=(0.36, 0.10, 0.10, 1))
        b_sal.bind(on_release=lambda *a: self.mostrar_inicio())
        barra.add_widget(b_atr); barra.add_widget(b_sig); barra.add_widget(b_sal)
        self.raiz.add_widget(barra)

    def entrar_juego(self):
        programar_notificacion_diaria_19h()
        hay_partida = self.cargar_partida_real()
        self.mostrar_selector_partida(hay_partida)
    def mostrar_selector_partida(self, hay_partida=True):
        self.raiz.clear_widgets()
        d = self.juego.datos
        ciu = self.juego.lugar_actual()["ciudad"]
        box = BoxLayout(orientation="vertical", padding=22, spacing=12)
        box.add_widget(EscudoPortada(size_hint_y=0.32))
        box.add_widget(self.lbl("PUERTAS DE CALRADIA", (0.79, 0.63, 0.31, 1), 22, True, "center"))
        if hay_partida:
            info = f"Partida guardada encontrada:\n{d.get('nombre', 'Héroe')} | Día {d.get('dia', 1)} | {ciu} | {d.get('denares', 0)} denares"
        else:
            info = "Aún no tienes ninguna partida guardada en este dispositivo."
        box.add_widget(self.lbl(info, (0.91, 0.86, 0.77, 1), 14, False, "center", caja=True))
        def continuar():
            if not hay_partida:
                self.mostrar_creacion()
                return
            self.escena_actual = "ALDEA" if d.get("en_aldea") else "CIUDAD"
            self.mensaje = f"Partida cargada en {ciu}."
            self.anotar_registro(f"Partida cargada en {ciu}.")
            self.dibujar()
        def nueva():
            self.juego = MundoWarband()
            self.mostrar_creacion()
        if hay_partida:
            box.add_widget(self.btn("CONTINUAR ÚLTIMA PARTIDA", (0.14, 0.25, 0.14, 1), continuar, 54))
        box.add_widget(self.btn("COMENZAR NUEVA AVENTURA", (0.28, 0.14, 0.10, 1), nueva, 54))
        self.raiz.add_widget(box)

    def mostrar_creacion(self):
        self.raiz.clear_widgets()
        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=16, spacing=6, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl("CREACIÓN DE PERSONAJE", (0.79, 0.63, 0.31, 1), 19, True, "center"))
        c.add_widget(self.lbl("Forja tu historia antes de pisar las tierras de Calradia", (0.75, 0.70, 0.62, 1), 12, False, "center"))
        c.add_widget(self.lbl("Nombre de tu personaje:", (0.79, 0.63, 0.31, 1), 13, True))
        ent = TextInput(text="Roberwan", multiline=False, write_tab=False, input_type="text",
                        background_normal="", background_color=(0.15, 0.11, 0.08, 1),
                        foreground_color=(0.95, 0.90, 0.67, 1), cursor_color=(0.79, 0.63, 0.31, 1),
                        font_size="15sp", padding=(12, 10), size_hint_y=None, height="44dp")
        c.add_widget(ent)
        preguntas = [
            ("1. Tu padre fue:", CREACION_PADRE),
            ("2. Tu infancia transcurrió como:", CREACION_INFANCIA),
            ("3. De joven trabajaste como:", CREACION_JUVENTUD),
            ("4. Tu motivo para venir a Calradia:", CREACION_MOTIVO)
        ]
        spinners = []
        for tit, dic in preguntas:
            c.add_widget(self.lbl(tit, (0.79, 0.63, 0.31, 1), 13, True))
            sp = Spinner(text=list(dic.keys())[0], values=list(dic.keys()), option_cls=OpcionSpinner,
                         background_normal="", background_color=(0.17, 0.13, 0.09, 1),
                         color=(0.95, 0.90, 0.67, 1), font_size="13sp", size_hint_y=None, height="46dp")
            c.add_widget(sp); spinners.append(sp)
        def ok():
            self.juego.aplicar_creacion(ent.text, spinners[0].text, spinners[1].text, spinners[2].text, spinners[3].text)
            self.juego.datos["creado"] = True
            self.anotar_registro(f"Comienzas tu aventura como {ent.text.strip() or 'Héroe'} en {self.juego.lugar_actual()['ciudad']}.")
            self.guardar_partida_real()
            self.dibujar()
        c.add_widget(self.btn("COMENZAR AVENTURA EN CALRADIA", (0.14, 0.25, 0.14, 1), ok, 52))
        sc.add_widget(c)
        self.raiz.add_widget(sc)
    def dibujar(self):
        self.raiz.clear_widgets()
        d, lug = self.juego.datos, self.juego.lugar_actual()
        sitio = lug["aldea"] if d.get("en_aldea") else lug["ciudad"]
        top = self.lbl(f"DÍA {d['dia']} | {sitio} | {d['denares']} DEN\nTropas:{self.juego.total_tropas()}/{self.juego.limite_tropas()} Comida:{d['comida']} Moral:{d['moral']}% Fama:{d['renombre']}", (0.79, 0.63, 0.31, 1), 12, True, caja=True)
        self.raiz.add_widget(top)

        if d.get("batalla"):
            t_esc, tit_esc = ("ASEDIO" if d["batalla"].get("es_asedio") else "BATALLA"), f"BATALLA: {d['batalla']['terreno']['nombre'].upper()}"
        elif self.subvista == "CASTILLO":
            t_esc, tit_esc = "CASTILLO", f"SALA DEL TRONO - {lug['ciudad'].upper()}"
        elif self.subvista == "BODA":
            t_esc, tit_esc = "BODA", f"BODA REAL EN {lug['ciudad'].upper()}"
        elif self.subvista == "TABERNA":
            t_esc, tit_esc = "TABERNA", f"TABERNA DE {lug['ciudad'].upper()}"
        elif self.subvista == "MERCADO":
            t_esc, tit_esc = "MERCADO_ESC", f"MERCADO DE {lug['ciudad'].upper()}"
        elif self.subvista == "TORNEO":
            t_esc, tit_esc = "TORNEO", f"ARENA DE TORNEOS - {lug['ciudad'].upper()}"
        elif self.subvista == "GREMIO":
            t_esc, tit_esc = "GREMIO", f"GREMIO Y TALLERES - {lug['ciudad'].upper()}"
        elif self.subvista == "REINO_PROPIO":
            t_esc, tit_esc = "REINO_PROPIO", f"CORTE REAL DE {d.get('nombre_reino', 'TU REINO').upper()}"
        elif d.get("en_aldea"):
            t_esc, tit_esc = "ALDEA", f"{lug['aldea'].upper()}"
        else:
            t_esc, tit_esc = "CIUDAD", f"CIUDAD DE {lug['ciudad'].upper()}"

        self.raiz.add_widget(self.lbl(tit_esc, (0.79, 0.63, 0.31, 1), 14, True, "center"))
        esc = EscenaJuego(size_hint_y=None, height="118dp")
        esc.actualizar(t_esc, tit_esc)
        self.raiz.add_widget(esc)

        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=10, spacing=5, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(self.mensaje, sp=13, caja=True))

        if d.get("batalla"):
            b = d["batalla"]; ene = b["enemigo"]; t = d["tropas"]
            c.add_widget(self.lbl(f"¡BATALLA vs {ene['nombre']}!\nTerreno: {b['terreno']['nombre']}\nEnemigos: Inf:{ene['inf']} Arq:{ene['arq']} Cab:{ene['cab']}\nTus Tropas: Rec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}", (0.92, 0.38, 0.38, 1), 13, True, caja=True))
            for o_txt, o_cl in [("ORDEN: MURO DE ESCUDOS", "MURO_ESCUDOS"), ("ORDEN: DESCARGA DE ARQUEROS", "DESCARGA_ARQUEROS"), ("ORDEN: CARGA DE CABALLERÍA", "CARGA_CABALLERIA"), ("ORDEN: FLANQUEO DEL COMANDANTE", "FLANQUEO_COMANDANTE")]:
                c.add_widget(self.btn(o_txt, (0.36, 0.10, 0.10, 1) if "MURO" in o_txt or "FLANQUEO" in o_txt else (0.14, 0.25, 0.14, 1), lambda k=o_cl: self.orden_batalla(k), 45))
        elif self.pestana == "MUNDO":
            if self.subvista == "VIAJAR_REINO":
                c.add_widget(self.lbl("MAPA DE CALRADIA - PASO 1\nElige a qué Reino quieres viajar:", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("CANCELAR Y VOLVER", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
                reinos = list(dict.fromkeys(ciu["faccion"] for ciu in d["mundo"]))
                for r in reinos:
                    suf = " (ESTÁS AQUÍ)" if r == lug["faccion"] else ""
                    c.add_widget(self.btn(f"{r}{suf}", (0.17, 0.13, 0.09, 1), lambda rk=r: self.elegir_reino_viaje(rk), 44))
            elif self.subvista == "VIAJAR_CIUDAD":
                c.add_widget(self.lbl(f"MAPA DE CALRADIA - PASO 2 ({self.reino_viaje})", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("VOLVER A ELEGIR REINO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))
                for idx, ciu in enumerate(d["mundo"]):
                    if ciu["faccion"] == self.reino_viaje:
                        c.add_widget(self.btn(f"Marcha a {ciu['ciudad']} ({ciu['aldea']})", (0.14, 0.25, 0.14, 1), lambda i=idx: self.viajar_a(i), 44))
            elif self.subvista == "CASTILLO":
                lord = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Gobernador"))
                dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
                rel_d = d.setdefault("relaciones_damas", {}).get(dama, 0)
                c.add_widget(self.lbl(f"CASTILLO DE {lug['ciudad'].upper()}\nSeñor: {lord} ({lug['faccion']})", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn(f"PEDIR MISIÓN A {lord.upper()}", (0.17, 0.13, 0.09, 1), self.hablar_lord, 45))
                c.add_widget(self.btn(f"VISITAR A {dama.upper()} (Afecto: {rel_d})", (0.28, 0.18, 0.08, 1), self.cortejar_dama, 45))
                if d.get("poemas", 0) > 0:
                    c.add_widget(self.btn(f"RECITAR POEMA DE TROVADOR ({d['poemas']} disp. | +10 Afecto)", (0.22, 0.14, 0.28, 1), self.recitar_poema_dama, 45))
                if d.get("torneo_ganado"):
                    c.add_widget(self.btn(f"DEDICAR VICTORIA DE TORNEO A {dama.upper()} (+15 Afecto)", (0.14, 0.25, 0.14, 1), self.dedicar_torneo_dama, 45))
                if rel_d >= 25 and not d.get("conyuge"):
                    c.add_widget(self.btn(f"CELEBRAR BODA REAL CON {dama.upper()} (+15 Derecho Gobernar)", (0.36, 0.12, 0.20, 1), lambda dm=dama: self.celebrar_boda(dm), 45))
                elif d.get("conyuge"):
                    c.add_widget(self.btn("ORGANIZAR BANQUETE REAL (300 den | +Relación Reinos)", (0.28, 0.20, 0.09, 1), self.organizar_banquete, 45))
                c.add_widget(self.btn("SALIR A LA CIUDAD", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 45))
            elif self.subvista == "BODA":
                c.add_widget(self.lbl(f"¡BODA REAL CELEBRADA!\nTu unión con {d.get('conyuge', 'tu Dama')} resuena en toda Calradia (+15 Derecho a Gobernar y +30 Fama).", (0.95, 0.85, 0.45, 1), 13, True, caja=True))
                c.add_widget(self.btn("VOLVER AL CASTILLO", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("CASTILLO"), 46))
            elif self.subvista == "TORNEO":
                c.add_widget(self.lbl(f"ARENA DE {lug['ciudad'].upper()} - Ronda {self.torneo_ronda}/3\nApuesta acumulada: {self.torneo_apuesta} denares", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if self.torneo_ronda == 0:
                    c.add_widget(self.btn("INSCRIBIRSE Y APOSTAR 100 DENARES POR TI", (0.14, 0.25, 0.14, 1), lambda: self.iniciar_torneo(100), 45))
                    c.add_widget(self.btn("INSCRIBIRSE Y APOSTAR 300 DENARES POR TI", (0.28, 0.20, 0.09, 1), lambda: self.iniciar_torneo(300), 45))
                else:
                    c.add_widget(self.btn("COMBATIR EN LA ARENA (ESTILO ESCUDO Y ESPADA)", (0.36, 0.10, 0.10, 1), lambda: self.luchar_ronda_torneo("OFENSIVO"), 45))
                    c.add_widget(self.btn("COMBATIR EN LA ARENA (ESTILO TÁCTICO DEFENSIVO)", (0.14, 0.25, 0.14, 1), lambda: self.luchar_ronda_torneo("DEFENSIVO"), 45))
                c.add_widget(self.btn("ABANDONAR LA ARENA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "GREMIO":
                emp = d.setdefault("empresas", {})
                actual_emp = emp.get(lug["ciudad"])
                c.add_widget(self.lbl(f"MAESTRO GREMIAL DE {lug['ciudad'].upper()}\nEmpresa actual aquí: {actual_emp if actual_emp else 'Ninguna'}\nTotal empresas en Calradia: {len(emp)} (+{len(emp)*180} denares/semana)", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if not actual_emp:
                    for nom_e in ("Tintorería de Terciopelo", "Herrería de Armas", "Cervecería Real"):
                        c.add_widget(self.btn(f"ABRIR {nom_e.upper()} (1.500 den | +180/sem)", (0.14, 0.25, 0.14, 1), lambda ne=nom_e: self.abrir_empresa(ne), 45))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "REINO_PROPIO":
                dg = d.get("derecho_gobernar", 0)
                ministro = d.get("ministro", "Ninguno nombrado")
                c.add_widget(self.lbl(f"CORTE REAL DE {d.get('nombre_reino', 'CALRADIA LIBRE').upper()}\nDerecho a Gobernar: {dg}/100 | Ministro: {ministro}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if d["companeros"]:
                    c.add_widget(self.btn(f"NOMBRAR A {d['companeros'][0].upper()} COMO MINISTRO REAL", (0.17, 0.13, 0.09, 1), self.nombrar_ministro, 45))
                c.add_widget(self.btn("ENVIAR EMISARIO DIPLOMÁTICO (250 den | +10 Derecho Gobernar)", (0.14, 0.25, 0.14, 1), self.enviar_emisario, 45))
                c.add_widget(self.btn("VOLVER A LA CIUDAD", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))

            elif self.subvista == "TABERNA":
                semilla = sum(ord(ch) for ch in lug["ciudad"]) + d.get("dia", 1)
                c.add_widget(self.lbl(f"TABERNA DE {lug['ciudad'].upper()}\nHumo de pipa, jarras de cerveza, bardos y mercenarios buscando contrato.", (0.79, 0.63, 0.31, 1), 13, caja=True))
                c.add_widget(self.btn("TABERNERO: INVITAR A RONDA (+12 Moral = 25 den)", (0.14, 0.25, 0.14, 1), self.ronda_taberna, 44))
                c.add_widget(self.btn("TABERNERO: PREGUNTAR POR RUMORES Y TRABAJOS", (0.17, 0.13, 0.09, 1), self.rumores_tabernero, 44))
                c.add_widget(self.btn(f"INTERMEDIARIO DE RESCATES (Vender {d.get('prisioneros', 0)} prisioneros)", (0.28, 0.20, 0.09, 1), self.vender_prisioneros, 44))
                pool_merc = [("Espadachines Mercenarios", "infanteria", 3, 95), ("Ballesteros Mercenarios", "arqueros", 3, 105), ("Caballería Mercenaria", "caballeria", 2, 140), ("Lanceros Veteranos Rhodok", "infanteria", 3, 90), ("Arqueros Veteranos Sarraníes", "arqueros", 3, 95), ("Hombres de Armas Swadianos", "caballeria", 2, 150), ("Guerreros Veteranos Nord", "infanteria", 3, 100), ("Tiradores Veteranos Vaegir", "arqueros", 3, 100), ("Jinetes Arqueros Khergit", "caballeria", 2, 135)]
                for nom_m, tipo_m, cant_m, costo_m in (pool_merc[semilla % len(pool_merc)], pool_merc[(semilla + 4) % len(pool_merc)]):
                    c.add_widget(self.btn(f"CONTRATAR {cant_m} {nom_m.upper()} ({costo_m} den)", (0.14, 0.25, 0.14, 1), lambda nm=nom_m, tm=tipo_m, cm=cant_m, pr=costo_m: self.contratar_mercenarios(nm, tm, cm, pr), 44))
                disponibles = [cp for cp in COMPANEROS_DB if cp["nombre"] not in d["companeros"]]
                if disponibles and (semilla % 4 != 0):
                    presentes = []
                    for off in ((0,) if (semilla % 2 == 0) else (0, 5)):
                        cand = disponibles[(semilla + off) % len(disponibles)]
                        if cand not in presentes: presentes.append(cand)
                    for comp in presentes:
                        txt_c = "Gratis" if comp["costo"] == 0 else f"{comp['costo']} den"
                        c.add_widget(self.btn(f"COMPAÑERO: {comp['nombre'].upper()} ({comp['rol']} | {txt_c})", (0.17, 0.13, 0.09, 1), lambda cp=comp: self.contratar_comp(cp), 44))
                visitante = semilla % 3
                if visitante == 0:
                    libros = [("De Re Militari (+1 Táctica)", "tactica", 450), ("Vida de Alixenus (+1 Liderazgo)", "liderazgo", 500), ("Tratado de Cirugía (+1 Cirugía)", "cirugia", 450), ("Manual de Comercio (+1 Comercio)", "comercio", 400)]
                    nom_l, sk_l, pr_l = libros[(semilla // 3) % len(libros)]
                    if nom_l not in d.setdefault("libros_leidos", []):
                        c.add_widget(self.btn(f"MERCADER DE LIBROS: {nom_l} ({pr_l} den)", (0.15, 0.20, 0.30, 1), lambda nl=nom_l, sl=sk_l, pl=pr_l: self.comprar_libro(nl, sl, pl), 44))
                elif visitante == 1:
                    c.add_widget(self.btn("VIAJERO: RASTREAR COMPAÑEROS Y PRETENDIENTES (30 den)", (0.15, 0.20, 0.30, 1), self.hablar_viajero, 44))
                else:
                    c.add_widget(self.btn("TROVADOR: APRENDER POEMA DE CORTEJO (60 den)", (0.28, 0.18, 0.08, 1), self.hablar_trovador, 44))
                if semilla % 5 == 0:
                    c.add_widget(self.btn("ALDEANO DESESPERADO: LIBERAR ALDEA DE BANDIDOS (+Honor)", (0.36, 0.10, 0.10, 1), self.mision_aldeano_taberna, 44))
                pret = PRETENDIENTES.get(lug["faccion"]) if isinstance(PRETENDIENTES, dict) else None
                if pret and (semilla % 3 == 0):
                    c.add_widget(self.btn(f"PRETENDIENTE: {pret.upper()} (Iniciar Rebelión)", (0.36, 0.10, 0.10, 1), lambda p=pret: self.iniciar_rebelion(p), 44))
                c.add_widget(self.btn(f"SALIR A LA PLAZA DE {lug['ciudad'].upper()}", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))

            elif self.subvista == "MERCADO":
                c.add_widget(self.lbl(f"MERCADO DE {lug['ciudad'].upper()} (Barato: {lug['barato']} | Caro: {lug['caro']})", (0.79, 0.63, 0.31, 1), 13, True))
                for prod, base in PRECIOS_BASE.items():
                    mult = 0.7 if prod == lug["barato"] else (1.45 if prod == lug["caro"] else 1.0)
                    precio = int(base * mult); tiene = d["inventario"].get(prod, 0)
                    c.add_widget(self.btn(f"Comprar {prod} ({precio} den) [Tienes: {tiene}]", (0.14, 0.25, 0.14, 1), lambda p=prod, pr=precio: self.comprar_prod(p, pr), 42))
                    if tiene > 0:
                        c.add_widget(self.btn(f"Vender 1 de {prod} (+{precio} den)", (0.29, 0.22, 0.10, 1), lambda p=prod, pr=precio: self.vender_prod(p, pr), 42))
                c.add_widget(self.btn("SALIR DEL MERCADO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif d.get("en_aldea"):
                c.add_widget(self.lbl(f"{lug['aldea'].upper()} ({lug['faccion']})\nEstado: Próspera", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("RECLUTAR VOLUNTARIOS (10 den/u)", (0.14, 0.25, 0.14, 1), self.reclutar_1, 45))
                c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))
                c.add_widget(self.btn(f"VOLVER A {lug['ciudad'].upper()}", (0.17, 0.13, 0.09, 1), self.alternar_aldea, 45))
            else:
                lord_c = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Señor"))
                c.add_widget(self.lbl(f"CIUDAD DE {lug['ciudad'].upper()} ({lug['faccion']})\nSeñor: {lord_c} | Barato: {lug['barato']} | Caro: {lug['caro']}", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("PATRULLAR ALREDEDORES", (0.36, 0.10, 0.10, 1), self.patrullar, 45))
                c.add_widget(self.btn("VIAJAR (ELEGIR REINO / CIUDAD / ALDEA)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 45))
                c.add_widget(self.btn("ENTRAR AL CASTILLO (Lores / Misiones / Cortejo)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("CASTILLO"), 45))
                c.add_widget(self.btn("ARENA Y TORNEOS REALES (Apostar y Competir)", (0.28, 0.18, 0.08, 1), lambda: self.ir_subvista("TORNEO"), 45))
                c.add_widget(self.btn("GREMIO DE ARTESANOS (Empresas Productivas)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("GREMIO"), 45))
                c.add_widget(self.btn(f"IR A {lug['aldea'].upper()} (Reclutar / Saquear)", (0.14, 0.25, 0.14, 1), self.alternar_aldea, 45))
                c.add_widget(self.btn("ENTRAR A LA TABERNA (Mercenarios / Héroes / Viajero)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("TABERNA"), 45))
                c.add_widget(self.btn(f"MERCADO ({lug['barato']} / {lug['caro']})", (0.28, 0.20, 0.09, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMPRAR COMIDA (+15 = 20 denares)", (0.14, 0.25, 0.14, 1), self.comida, 45))
                if any(ciu.get("dueno_jugador") for ciu in d["mundo"]):
                    c.add_widget(self.btn("CORTE DE TU REINO PROPIO (Derecho a Gobernar)", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("REINO_PROPIO"), 45))
                c.add_widget(self.btn(f"ASEDIAR {lug['ciudad'].upper()} (Guarnición: {lug['guarnicion']})", (0.36, 0.10, 0.10, 1), self.asediar, 45))
        elif self.pestana == "EJERCITO":
            t = d["tropas"]
            c.add_widget(self.lbl(f"TROPA ({self.juego.total_tropas()}/{self.juego.limite_tropas()}) | EXP: {d.get('exp_tropas', 0)}/25\nRec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}\nPrisioneros: {d.get('prisioneros', 0)}", sp=13, caja=True))
            c.add_widget(self.btn("ASCENDER RECLUTA (25 den + 25 EXP)", (0.14, 0.25, 0.14, 1), self.ascender, 45))
            c.add_widget(self.lbl(f"COMPAÑEROS EN TU COMPAÑÍA ({len(d['companeros'])}/16) - Toca para hablar:", (0.79, 0.63, 0.31, 1), 13, True))
            for comp in d["companeros"]:
                nv = d.setdefault("equipo_companeros", {}).get(comp, 0)
                c.add_widget(self.btn(f"HABLAR CON {comp.upper()} (Equipo Nv.{nv})", (0.17, 0.13, 0.09, 1), lambda x=comp: self.interaccion_companero(x), 45))
        elif self.pestana == "HEROE":
            st = d["stats"]; pts = d.get("puntos_stat", 0); hon = d.get("honor", 0); dg = d.get("derecho_gobernar", 0)
            c.add_widget(self.lbl(f"{d['nombre'].upper()}\nRango: {d.get('rango_politico', 'Aventurero Libre')}\nCónyuge: {d.get('conyuge', 'Soltero/a')}\nRenombre: {d.get('renombre', 0)} | Honor: {hon} | Derecho Gobernar: {dg}\n\nATRIBUTOS (Puntos libres: {pts}):\n• Fuerza: {st['fuerza']} | Agilidad: {st['agilidad']}\n• Inteligencia: {st['inteligencia']} | Carisma: {st['carisma']}\n\nHABILIDADES:\n• Liderazgo: {self.juego.skill_efectiva('liderazgo')} | Táctica: {self.juego.skill_efectiva('tactica')}\n• Cirugía: {self.juego.skill_efectiva('cirugia')} | Ingeniería: {self.juego.skill_efectiva('ingenieria')}\n• Saqueo: {self.juego.skill_efectiva('saqueo')} | Comercio: {self.juego.skill_efectiva('comercio')}", sp=13, caja=True))
            if pts > 0:
                for atr in ("fuerza", "agilidad", "inteligencia", "carisma"):
                    c.add_widget(self.btn(f"+1 {atr.upper()}", (0.14, 0.25, 0.14, 1), lambda a=atr: self.subir_atr(a), 44))
            if d.get("renombre", 0) >= 150 and d.get("rango_politico") == "Aventurero Libre":
                c.add_widget(self.btn(f"JURAR VASALLAJE ({lug['faccion']})", (0.14, 0.25, 0.14, 1), self.jurar_vasallaje, 45))
            if any(ciu.get("dueno_jugador") for ciu in d["mundo"]) and "Rey" not in d.get("rango_politico", ""):
                c.add_widget(self.btn("FUNDAR TU PROPIO REINO INDEPENDIENTE", (0.22, 0.14, 0.28, 1), self.fundar_reino_propio, 45))
        elif self.pestana == "NOTAS":
            rels = self._asegurar_relaciones()
            txt_rel = "\n".join([f"• {rk}: {val:+d} ({'Aliado' if val>=20 else ('En Guerra' if val<=-15 else 'Neutral')})" for rk, val in rels.items()])
            feudos = [ciu["ciudad"] for ciu in d["mundo"] if ciu.get("dueno_jugador")]
            emps = [f"{k} ({v})" for k, v in d.get("empresas", {}).items()]
            guerras = d.get("guerras_activas", ["Reino de Swadia vs Reino de Rhodok"])
            c.add_widget(self.lbl(f"DIPLOMACIA Y RELACIONES:\n{txt_rel}\n\nGUERRAS EN CALRADIA:\n• " + "\n• ".join(guerras) + f"\n\nTUS FEUDOS: {', '.join(feudos) if feudos else 'Ninguno'}\nTUS EMPRESAS: {', '.join(emps) if emps else 'Ninguna'}", sp=13, caja=True))
        elif self.pestana == "REGISTRO":
            reg = d.get("registro_acciones", [])
            cuerpo_reg = "\n".join(f"• {linea}" for linea in reversed(reg)) if reg else "Aún no hay movimientos registrados."
            c.add_widget(self.lbl(f"REGISTRO DE MOVIMIENTOS (Últimas {len(reg)}/25 acciones):\n\n{cuerpo_reg}", sp=12, caja=True))

        sc.add_widget(c)
        self.raiz.add_widget(sc)

        nav = BoxLayout(size_hint_y=None, height="46dp", spacing=2, padding=(2, 2))
        for et, cl in [("MUNDO","MUNDO"), ("EJÉRCITO","EJERCITO"), ("HÉROE","HEROE"), ("NOTAS","NOTAS"), ("REGISTRO","REGISTRO"), ("GUARDAR","GUARDAR"), ("SALIR","SALIR")]:
            bg_b = (0.36, 0.10, 0.10, 1) if cl == "SALIR" else ((0.14, 0.25, 0.14, 1) if self.pestana == cl else (0.15, 0.11, 0.08, 1))
            b = BotonMedieval(text=et, bg=bg_b, font_size="9sp")
            b.bind(on_release=lambda inst, k=cl: self.nav_click(k))
            nav.add_widget(b)
        self.raiz.add_widget(nav)
    def _asegurar_relaciones(self):
        d = self.juego.datos
        rels = d.setdefault("relaciones_facciones", {})
        for r in ("Reino de Swadia", "Reino de los Nords", "Reino de Vaegir", "Reino de Rhodok", "Kanato Khergit", "Sultanato Sarraní"):
            rels.setdefault(r, 0)
        return rels

    def _avanzar_dia_completo(self):
        d = self.juego.datos
        dia_antes = d.get("dia", 1)
        evs = self.juego.avanzar_dia()
        inst = d.get("stats", {}).get("inteligencia", 5) + self.juego.skill_efectiva("liderazgo") * 2
        if d.get("tropas", {}).get("reclutas", 0) > 0:
            d["exp_tropas"] = d.get("exp_tropas", 0) + inst
            evs.append(f"Instrucción nocturna: +{inst} EXP de tropa.")
        if d.get("dia", 1) // 7 > dia_antes // 7 and d.get("empresas"):
            renta = len(d["empresas"]) * 180
            d["denares"] += renta
            evs.append(f"Rentas de tus {len(d['empresas'])} empresas: +{renta} denares.")
        if d.get("dia", 1) % 5 == 0:
            reinos = list(self._asegurar_relaciones().keys())
            r1, r2 = random.sample(reinos, 2)
            guerras = d.setdefault("guerras_activas", ["Reino de Swadia vs Reino de Rhodok"])
            par = f"{r1} vs {r2}"
            if par not in guerras and len(guerras) < 3:
                guerras.append(par)
                evs.append(f"¡Diplomacia: {r1} declara la guerra a {r2}!")
            elif guerras:
                paz = guerras.pop(0)
                evs.append(f"Tratado de paz firmado ({paz}).")
        return evs

    def ir_subvista(self, sub):
        if sub == "TORNEO":
            self.torneo_ronda = 0; self.torneo_apuesta = 0
        self.subvista = sub; self.dibujar()

    def elegir_reino_viaje(self, rk):
        self.reino_viaje = rk; self.subvista = "VIAJAR_CIUDAD"; self.dibujar()
    def nav_click(self, k):
        if k == "GUARDAR":
            ok = self.guardar_partida_real()
            self.mensaje = "Partida guardada correctamente." if ok else "Error al guardar la partida."
            self.anotar_registro("Partida guardada manualmente.")
            self.dibujar()
        elif k == "SALIR":
            self.anotar_registro("Sales al menú principal.")
            self.guardar_partida_real()
            self.pestana = "MUNDO"; self.subvista = "PRINCIPAL"; self.mostrar_inicio()
        else:
            self.pestana = k; self.subvista = "PRINCIPAL"; self.dibujar()

    def alternar_aldea(self):
        self.juego.datos["en_aldea"] = not self.juego.datos.get("en_aldea", False)
        destino = self.juego.lugar_actual()["aldea"] if self.juego.datos["en_aldea"] else self.juego.lugar_actual()["ciudad"]
        self.mensaje = f"Entras en {destino}."
        self.anotar_registro(self.mensaje)
        self.dibujar()

    def orden_batalla(self, k):
        b = self.juego.datos.get("batalla")
        if b and not self.batalla_info:
            ene = b["enemigo"]
            self.batalla_info = {
                "nombre": ene["nombre"],
                "ini_propios": self.juego.total_tropas(),
                "ini_enemigos": ene["inf"] + ene["arq"] + ene["cab"]
            }
        terminada, res_txt = self.juego.resolver_turno_batalla(k)
        if terminada and self.batalla_info:
            fin_propios = self.juego.total_tropas()
            bajas_tuyas = max(0, self.batalla_info["ini_propios"] - fin_propios)
            bajas_ene = self.batalla_info["ini_enemigos"] if fin_propios > 0 else max(0, self.batalla_info["ini_enemigos"] // 2)
            gano = (fin_propios > 0) and ("derrota" not in res_txt.lower()) and ("caes" not in res_txt.lower())
            estado = "¡VICTORIA EN BATALLA!" if gano else "DERROTA EN BATALLA"
            parte = f"{estado} vs {self.batalla_info['nombre']}\nBajas tuyas: {bajas_tuyas} | Bajas enemigas: {bajas_ene}\n{res_txt}"
            self.mensaje = parte
            self.anotar_registro(f"{estado} vs {self.batalla_info['nombre']} (Bajas: {bajas_tuyas} tuyas / {bajas_ene} enemigas).")
            self.batalla_info = None
        else:
            self.mensaje = res_txt
        self.dibujar()

    def patrullar(self):
        evs = self._avanzar_dia_completo()
        tot = self.juego.total_tropas()
        if tot < 12:
            ene = {"nombre": "Saqueadores Solitarios", "inf": random.randint(3, 5), "arq": random.randint(0, 1), "cab": 0, "oro": 65, "renombre": 8, "exp": 35}
        else:
            pool = ENEMIGOS_BASE[:3] if tot < 24 else ENEMIGOS_BASE
            ene = random.choice(pool)
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": tot, "ini_enemigos": ene["inf"] + ene["arq"] + ene["cab"]}
        self.juego.iniciar_batalla(ene)
        self.mensaje = f"¡Avistas a {ene['nombre']}! " + " ".join(evs)
        self.anotar_registro(f"Patrullas y encuentras a {ene['nombre']}.")
        self.dibujar()
    def viajar_a(self, idx):
        d = self.juego.datos; d["en_aldea"] = False; d["ciudad_id"] = idx
        self.subvista = "PRINCIPAL"
        evs = self._avanzar_dia_completo()
        ciu = self.juego.lugar_actual()["ciudad"]
        self.mensaje = f"Llegas a {ciu}. " + " ".join(evs)
        self.anotar_registro(f"Viajas hasta {ciu}.")
        self.dibujar()

    def reclutar_1(self):
        d = self.juego.datos
        if d["denares"] >= 10 and self.juego.total_tropas() + 1 <= self.juego.limite_tropas():
            d["denares"] -= 10; d["tropas"]["reclutas"] += 1
            self.mensaje = "Reclutas 1 voluntario de la aldea."
            self.anotar_registro(f"Reclutas 1 voluntario en {self.juego.lugar_actual()['aldea']}.")
        else: self.mensaje = "Sin denares suficientes o límite alcanzado."
        self.dibujar()

    def saquear_aldea(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        botin = random.randint(250, 550)
        d["denares"] += botin; d["honor"] = d.get("honor", 0) - 5
        rels = self._asegurar_relaciones(); rels[lug["faccion"]] -= 15
        d.setdefault("aldeas_saqueadas", [])
        if lug["aldea"] not in d["aldeas_saqueadas"]: d["aldeas_saqueadas"].append(lug["aldea"])
        self.mensaje = f"¡Saqueas {lug['aldea']}! +{botin} denares (-5 Honor, -15 relación con {lug['faccion']})."
        self.anotar_registro(f"Saqueas {lug['aldea']} (+{botin} denares).")
        self.dibujar()

    def comida(self):
        d = self.juego.datos
        if d["denares"] >= 20:
            d["denares"] -= 20; d["comida"] += 15; self.mensaje = "+15 Provisiones añadidas."
            self.anotar_registro("Compras +15 provisiones.")
        else: self.mensaje = "Necesitas 20 denares."
        self.dibujar()

    def comprar_prod(self, prod, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio; d["inventario"][prod] = d["inventario"].get(prod, 0) + 1
            self.mensaje = f"Compras 1 de {prod} por {precio} denares."
            self.anotar_registro(f"Compras {prod} ({precio} den) en {self.juego.lugar_actual()['ciudad']}.")
        else: self.mensaje = "No tienes suficientes denares."
        self.dibujar()

    def vender_prod(self, prod, precio):
        d = self.juego.datos
        if d["inventario"].get(prod, 0) > 0:
            d["inventario"][prod] -= 1
            if d["inventario"][prod] <= 0: del d["inventario"][prod]
            d["denares"] += precio; self.mensaje = f"Vendes 1 de {prod} por +{precio} denares."
            self.anotar_registro(f"Vendes {prod} (+{precio} den) en {self.juego.lugar_actual()['ciudad']}.")
        self.dibujar()

    def vender_prisioneros(self):
        d = self.juego.datos; cant = d.get("prisioneros", 0); pago = cant * 12
        d["denares"] += pago; d["prisioneros"] = 0; self.mensaje = f"Vendes tus prisioneros al rescatador por {pago} denares."
        if cant > 0: self.anotar_registro(f"Vendes {cant} prisioneros (+{pago} den).")
        self.dibujar()

    def ronda_taberna(self):
        d = self.juego.datos
        if d["denares"] >= 25:
            d["denares"] -= 25; d["moral"] = min(100, d["moral"] + 12)
            self.mensaje = "Invitas a una ronda de cerveza (+12 Moral de la compañía)."
            self.anotar_registro("Invitas a ronda en la taberna (+12 Moral).")
        else: self.mensaje = "Necesitas 25 denares."
        self.dibujar()

    def rumores_tabernero(self):
        ciu_azar = random.choice(self.juego.datos["mundo"])
        self.mensaje = f"Tabernero: «En {ciu_azar['ciudad']} ({ciu_azar['faccion']}) pagan oro por {ciu_azar['caro']}, y el Señor busca mercenarios»."
        self.dibujar()

    def contratar_mercenarios(self, nombre, tipo_tropa, cantidad, costo):
        d = self.juego.datos
        if self.juego.total_tropas() + cantidad > self.juego.limite_tropas():
            self.mensaje = "No tienes espacio suficiente en tu grupo."
        elif d["denares"] >= costo:
            d["denares"] -= costo; d["tropas"][tipo_tropa] += cantidad
            self.mensaje = f"¡Contratas {cantidad} {nombre} por {costo} denares!"
            self.anotar_registro(f"Contratas {cantidad} {nombre}.")
        else: self.mensaje = f"Necesitas {costo} denares."
        self.dibujar()

    def comprar_libro(self, nombre_libro, skill, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio; d.setdefault("libros_leidos", []).append(nombre_libro)
            d.setdefault("skills", {})[skill] = d.get("skills", {}).get(skill, 0) + 1
            self.mensaje = f"Lees «{nombre_libro}». ¡{skill.upper()} sube +1 permanentemente!"
            self.anotar_registro(f"Lees «{nombre_libro}» (+1 {skill}).")
        else: self.mensaje = f"Necesitas {precio} denares."
        self.dibujar()

    def hablar_viajero(self):
        d = self.juego.datos
        if d["denares"] >= 30:
            d["denares"] -= 30
            libres = [cp["nombre"] for cp in COMPANEROS_DB if cp["nombre"] not in d["companeros"]]
            ciu_pista = random.choice(d["mundo"])["ciudad"]
            quien = random.choice(libres) if libres else "un Pretendiente al trono"
            self.mensaje = f"Viajero: «Vi a {quien} en la taberna de {ciu_pista} hace unos días»."
            self.anotar_registro(f"Viajero ubica a {quien} en {ciu_pista}.")
        else: self.mensaje = "El Viajero pide 30 denares."
        self.dibujar()

    def hablar_trovador(self):
        d = self.juego.datos
        if d["denares"] >= 60:
            d["denares"] -= 60; d["poemas"] = d.get("poemas", 0) + 1; d["renombre"] += 8
            self.mensaje = "Aprendes un poema caballeresco (+8 Fama). ¡Úsalo en el Castillo!"
            self.anotar_registro("Aprendes un poema del Trovador.")
        else: self.mensaje = "Necesitas 60 denares."
        self.dibujar()

    def mision_aldeano_taberna(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["honor"] = d.get("honor", 0) + 4; d["renombre"] += 12
        ene = {"nombre": f"Bandidos de {lug['aldea']}", "inf": 6, "arq": 3, "cab": 1, "oro": 180, "renombre": 15, "exp": 75}
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 10}
        self.juego.iniciar_batalla(ene)
        self.mensaje = f"¡Acudes en auxilio de {lug['aldea']}! (+4 Honor)."
        self.anotar_registro(f"Defiendes {lug['aldea']} contra bandidos.")
        self.dibujar()

    def contratar_comp(self, comp):
        d = self.juego.datos
        if d["denares"] >= comp["costo"]:
            d["denares"] -= comp["costo"]; d["companeros"].append(comp["nombre"])
            self.mensaje = f"¡{comp['nombre']} ({comp['rol']}) se une a tu compañía!"
            self.anotar_registro(f"Reclutas al compañero {comp['nombre']}.")
        else: self.mensaje = f"Necesitas {comp['costo']} denares."
        self.dibujar()

    def iniciar_rebelion(self, pret):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["rango_politico"] = f"Mariscal Rebelde de {pret}"
        self._asegurar_relaciones()[lug["faccion"]] -= 30
        self.mensaje = f"¡Inicias una rebelión junto a {pret} contra {lug['faccion']}!"
        self.anotar_registro(f"Inicias rebelión con {pret} en {lug['faccion']}.")
        self.dibujar()

    def iniciar_torneo(self, apuesta):
        d = self.juego.datos
        if d["denares"] >= apuesta:
            d["denares"] -= apuesta; self.torneo_apuesta = apuesta; self.torneo_ronda = 1
            self.mensaje = f"Apuestas {apuesta} denares. ¡Comienza la Ronda 1 en la Arena!"
        else: self.mensaje = f"Necesitas {apuesta} denares para apostar."
        self.dibujar()

    def luchar_ronda_torneo(self, estilo):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        bono = d["stats"]["fuerza"] + d["stats"]["agilidad"] + (5 if estilo == "OFENSIVO" else 3)
        if random.randint(1, 20) + bono >= 14:
            if self.torneo_ronda < 3:
                self.torneo_ronda += 1
                self.mensaje = f"¡Vences la ronda con estilo {estilo}! Pasas a la Ronda {self.torneo_ronda}/3."
            else:
                premio = self.torneo_apuesta * 3 + 200
                d["denares"] += premio; d["renombre"] += 25; d["torneo_ganado"] = True
                self._asegurar_relaciones()[lug["faccion"]] += 5
                self.torneo_ronda = 0; self.subvista = "PRINCIPAL"
                self.mensaje = f"¡CAMPEÓN DEL TORNEO DE {lug['ciudad'].upper()}! Ganas {premio} denares y +25 Fama."
                self.anotar_registro(f"Ganas el Torneo de {lug['ciudad']} (+{premio} den).")
        else:
            self.torneo_ronda = 0; self.subvista = "PRINCIPAL"
            self.mensaje = "Caes derribado en la Arena y pierdes tu apuesta."
            self.anotar_registro(f"Pierdes en el Torneo de {lug['ciudad']}.")
        self.dibujar()

    def abrir_empresa(self, nombre_emp):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if d["denares"] >= 1500:
            d["denares"] -= 1500
            d.setdefault("empresas", {})[lug["ciudad"]] = nombre_emp
            self.mensaje = f"¡Abres una {nombre_emp} en {lug['ciudad']}! Cobrarás +180 denares cada semana."
            self.anotar_registro(f"Abres {nombre_emp} en {lug['ciudad']}.")
        else: self.mensaje = "Necesitas 1.500 denares para abrir una empresa productiva."
        self.dibujar()

    def hablar_lord(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        lord = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Señor"))
        rels = self._asegurar_relaciones()
        if d.get("mision_activa"):
            m = d["mision_activa"]
            if m.get("completada"):
                d["denares"] += m["recompensa"]; d["renombre"] += 20; d["mision_activa"] = None
                rels[lug["faccion"]] += 8
                self.mensaje = f"¡Misión completada! {lord} te entrega {m['recompensa']} denares (+8 relación con {lug['faccion']})."
                self.anotar_registro(f"Completas misión para {lord} (+{m['recompensa']} den).")
            else:
                self.mensaje = f"{lord}: «Completa tu encargo: {m['desc']}»."
        else:
            d["mision_activa"] = generar_mision_lord(lug["ciudad"], lord)
            self.mensaje = f"{lord}: «Demuestra tu valía: {d['mision_activa']['desc']}»."
            self.anotar_registro(f"Aceptas misión de {lord} en {lug['ciudad']}.")
        self.dibujar()

    def cortejar_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        rel = d.setdefault("relaciones_damas", {})
        rel[dama] = rel.get(dama, 0) + 5; d["renombre"] += 5
        self.mensaje = f"Conversas con {dama}. Afecto: {rel[dama]} (+5 Fama)."
        self.anotar_registro(f"Cortejas a {dama} en {lug['ciudad']}.")
        self.dibujar()

    def recitar_poema_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        d["poemas"] = max(0, d.get("poemas", 0) - 1)
        rel = d.setdefault("relaciones_damas", {})
        rel[dama] = rel.get(dama, 0) + 10
        self.mensaje = f"Recitas un poema a {dama}. ¡Queda cautivada! (+10 Afecto -> {rel[dama]})."
        self.anotar_registro(f"Recitas poema a {dama} (+10 afecto).")
        self.dibujar()

    def dedicar_torneo_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        d["torneo_ganado"] = False
        rel = d.setdefault("relaciones_damas", {})
        rel[dama] = rel.get(dama, 0) + 15
        self.mensaje = f"Dedicas tu corona de Torneo a {dama}. (+15 Afecto -> {rel[dama]})."
        self.anotar_registro(f"Dedicas victoria de torneo a {dama}.")
        self.dibujar()

    def celebrar_boda(self, dama):
        d = self.juego.datos
        d["conyuge"] = dama
        d["derecho_gobernar"] = d.get("derecho_gobernar", 0) + 15
        d["renombre"] += 30
        self.subvista = "BODA"
        self.mensaje = f"¡Te casas con {dama} ante toda la corte!"
        self.anotar_registro(f"Celebras Boda Real con {dama}.")
        self.dibujar()

    def organizar_banquete(self):
        d = self.juego.datos
        if d["denares"] >= 300:
            d["denares"] -= 300; d["renombre"] += 15
            rels = self._asegurar_relaciones()
            for r in rels: rels[r] += 4
            self.mensaje = "¡Organizas un gran Banquete Real! (+4 relación con todos los Reinos y +15 Fama)."
            self.anotar_registro("Organizas un Banquete Real.")
        else: self.mensaje = "Necesitas 300 denares para celebrar un banquete."
        self.dibujar()

    def jurar_vasallaje(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["rango_politico"] = f"Vasallo de {lug['faccion']}"
        lug["dueno_jugador"] = True
        self._asegurar_relaciones()[lug["faccion"]] += 20
        self.mensaje = f"¡Juras lealtad a {lug['faccion']} y recibes {lug['ciudad']} como feudo!"
        self.anotar_registro(f"Juras vasallaje a {lug['faccion']} (Feudo: {lug['ciudad']}).")
        self.dibujar()

    def fundar_reino_propio(self):
        d = self.juego.datos
        d["nombre_reino"] = f"Reino de {d.get('nombre', 'Calradia')}"
        d["rango_politico"] = f"Rey de {d['nombre_reino']}"
        d["derecho_gobernar"] = d.get("derecho_gobernar", 0) + 10
        self.subvista = "REINO_PROPIO"
        self.mensaje = f"¡Proclamas el {d['nombre_reino']} como reino independiente!"
        self.anotar_registro(f"Fundas el {d['nombre_reino']}.")
        self.dibujar()

    def nombrar_ministro(self):
        d = self.juego.datos
        if d["companeros"]:
            d["ministro"] = d["companeros"][0]
            self.mensaje = f"Nombras a {d['ministro']} como Ministro de tu corte."
            self.anotar_registro(f"Nombras Ministro a {d['ministro']}.")
        self.dibujar()

    def enviar_emisario(self):
        d = self.juego.datos
        if d["denares"] >= 250:
            d["denares"] -= 250
            d["derecho_gobernar"] = min(100, d.get("derecho_gobernar", 0) + 10)
            self.mensaje = f"Tu emisario regresa con reconocimiento real (+10 Derecho a Gobernar -> {d['derecho_gobernar']}/100)."
            self.anotar_registro("Envías emisario (+10 Derecho a Gobernar).")
        else: self.mensaje = "Necesitas 250 denares para enviar un emisario."
        self.dibujar()

    def ascender(self):
        d = self.juego.datos; esp = FACCIONES[self.juego.lugar_actual()["faccion"]]["tropa_esp"]
        if d["tropas"]["reclutas"] > 0 and d["exp_tropas"] >= 25 and d["denares"] >= 25:
            d["denares"] -= 25; d["exp_tropas"] -= 25; d["tropas"]["reclutas"] -= 1; d["tropas"][esp] += 1; self.mensaje = f"¡Recluta ascendido a {esp}!"
            self.anotar_registro(f"Asciendes 1 recluta a {esp}.")
        else: self.mensaje = "Necesitas 1 recluta, 25 EXP y 25 denares."
        self.dibujar()

    def interaccion_companero(self, comp):
        d = self.juego.datos; eq = d.setdefault("equipo_companeros", {}); nv = eq.get(comp, 0)
        hist = HISTORIAS_COMPANEROS.get(comp, "Un leal compañero de armas."); costo = 150 * (nv + 1)
        if nv < len(NIVELES_EQUIPO) - 1 and d["denares"] >= costo:
            d["denares"] -= costo; eq[comp] = nv + 1
            self.mensaje = f"{comp}: «{hist}»\n¡Equipo mejorado a {NIVELES_EQUIPO[nv+1]} por {costo} denares!"
            self.anotar_registro(f"Mejoras equipo de {comp} a Nv.{nv+1}.")
        else: self.mensaje = f"{comp} ({NIVELES_EQUIPO[nv]}): «{hist}» (Siguiente mejora: {costo} denares)."
        self.dibujar()

    def subir_atr(self, atr):
        d = self.juego.datos
        if d.get("puntos_stat", 0) > 0:
            d["puntos_stat"] -= 1; d["stats"][atr] += 1; self.mensaje = f"+1 a {atr.upper()}."
            self.anotar_registro(f"Subes +1 a {atr.upper()}.")
        self.dibujar()

    def asediar(self):
        lug = self.juego.lugar_actual()
        if self.juego.total_tropas() >= 25:
            g = lug["guarnicion"]
            ene = {"nombre": f"Guarnición {lug['ciudad']}", "inf": int(g*0.6), "arq": int(g*0.4), "cab": 0, "oro": 900, "renombre": 100, "exp": 350}
            self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": ene["inf"] + ene["arq"]}
            self.juego.iniciar_batalla(ene, es_asedio=True)
            self.mensaje = f"¡Asedio a {lug['ciudad']}!"
            self.anotar_registro(f"Inicias el asedio a {lug['ciudad']}.")
        else: self.mensaje = "Necesitas al menos 25 soldados para asediar una ciudad."
        self.dibujar()

if __name__ == "__main__":
    WarbandApp().run()

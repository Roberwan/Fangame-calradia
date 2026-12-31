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
from hispania_y_extras import (
    CIUDADES_HISPANIA, CASTILLOS_HISPANIA, TROPAS_HISPANIA,
    LORES_HISPANIA, DAMAS_HISPANIA, COMPANERO_GONZALO,
    ESTANDARTES_DB, PRETENDIENTES_DB, RECOMPENSAS_CABEZAS,
    LIBROS_REFERENCIA, CLIMAS_CALRADIA, CALIDADES_ARMERO
)
from mapa_completo_calradia import PUERTOS_CALRADIA, CASTILLOS_Y_ALDEAS, MERCANCIAS_PUERTO
from arbol_tropas import ARBOL_TROPAS, RECLUTA_POR_REINO, EQUIPO_CATALOGO, BOTIN_POSIBLE, COMPANERO_MAYO, FICHAS_COMPANEROS
RUTA_GUARDADO = "partida_calradia.json"

def ruta_archivo_guardado():
    try:
        app = App.get_running_app()
        base = app.user_data_dir if app and getattr(app, "user_data_dir", None) else os.path.dirname(os.path.abspath(__file__))
        os.makedirs(base, exist_ok=True)
        return os.path.join(base, RUTA_GUARDADO)
    except Exception:
        return RUTA_GUARDADO

def cargar_partida_disco():
    for ruta in (ruta_archivo_guardado(), RUTA_GUARDADO):
        if ruta and os.path.exists(ruta):
            try:
                with open(ruta, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
    return None
def guardar_partida_disco(datos):
    exito = False
    for ruta in (ruta_archivo_guardado(), RUTA_GUARDADO):
        if ruta:
            try:
                with open(ruta, "w", encoding="utf-8") as f:
                    json.dump(datos, f, ensure_ascii=False, indent=2)
                exito = True
            except Exception:
                pass
    return exito

try:
    from expansion_politica import LORES_POR_CIUDAD, DAMAS_POR_CIUDAD, PRETENDIENTES, generar_mision_lord
except Exception:
    LORES_POR_CIUDAD, DAMAS_POR_CIUDAD, PRETENDIENTES = {}, {}, {}
    def generar_mision_lord(ciudad, lord):
        return {"desc": f"Patrullar caminos cerca de {ciudad}", "recompensa": 300, "completada": False}

try:
    from companeros_interaccion import HISTORIAS_COMPANEROS, NIVELES_EQUIPO
except Exception:
    HISTORIAS_COMPANEROS = {}
    NIVELES_EQUIPO = ["Equipo Básico", "Equipo Reforzado", "Armadura de Placas", "Equipo Maestro"]

PAGINAS_MANUAL = [
    ("1. VIAJES Y LOGÍSTICA EN CALRADIA", "CIUDAD", "Calradia está dividida en 6 Reinos y 22 Ciudades, cada una con su propia aldea.\n\n• VIAJAR: Pulsa 'VIAJAR' en cualquier ciudad para elegir Reino y Ciudad.\n• MARCHAS: Cada día consume comida, entrena tus reclutas por la noche y puede generar encuentros en el camino."),
    ("2. ENCUENTROS EN LOS CAMINOS", "ENCUENTRO_MAPA", "• BANDIDOS Y GUARIDAS: Patrulla o viaja para limpiar bandidos regionales y descubrir sus guaridas secretas.\n• CARAVANAS Y CAZARRECOMPENSAS: Escolta o asalta caravanas comerciales y recluta cazarrecompensas.\n• LORES VASALLOS: Saluda a los señores que viajan por el mapa o desafía sus huestes."),
    ("3. MERCADO DINÁMICO DE BIENES", "MERCADO_ESC", "• Los precios de las mercancías varían según la ciudad y fluctúan cada día.\n• Compra barato donde abunda un producto y véndelo caro en reinos lejanos."),
    ("4. ARMERO, EQUIPO Y BOTÍN", "ARMERO", "• Visita al Armero y Tratante de Caballos de cada ciudad para comprar armas, escudos, armaduras y monturas.\n• Saquea equipo de los enemigos derrotados y véndelo aquí o equípalo en HÉROE -> EQUIPO."),
    ("5. EMPRESAS PRODUCTIVAS Y GREMIO", "GREMIO", "• Abre talleres (Tintorería, Herrería o Cervecería) por 1.500 denares para recibir +180 denares cada semana.\n• Puedes revisar y gestionar tus talleres desde el Gremio o la pestaña NOTAS."),
    ("6. ARENA Y TORNEOS REALES", "TORNEO", "• Apuesta por ti mismo en la Arena de cada ciudad y supera las 3 rondas del Torneo Real.\n• Ganar otorga oro, +25 Fama y te permite dedicar la victoria a una Dama."),
    ("7. TABERNA Y RECLUTAMIENTO", "TABERNA", "• Invita a rondas (+Moral), pregunta rumores, vende prisioneros al rescatador y contrata mercenarios.\n• Recluta a los 16 compañeros de Calradia y a Mayo, tu leal hermano de armas."),
    ("8. EJÉRCITO Y ÁRBOL DE TROPAS", "BATALLA", "• En EJÉRCITO verás tus tropas agrupadas por Reino y tipo (x2, x5, x20...).\n• Pulsa MEJORAR junto a cualquier unidad para elegir su rama real de ascenso (infantería, arqueros o caballería).\n• También puedes reclutar prisioneros o enviar compañeros a difundir tu Derecho a Gobernar."),
    ("9. SALA DEL TRONO Y DIPLOMACIA", "CASTILLO", "• Pide misiones a los Lores para mejorar tu relación con los 6 Reinos.\n• Si eres vasallo, únete a la Campaña del Mariscal cuando convoque al ejército real."),
    ("10. MAZMORRA Y RESCATE DE LORES", "MAZMORRA", "• Entra en la Mazmorra del Castillo para liberar a señores prisioneros (+25 relación con su Reino y +Honor)."),
    ("11. CORTEJO, BODA REAL Y BANQUETES", "BODA", "• Visita a las Damas en el Castillo, recítales poemas del Trovador o dedícales torneos.\n• Al llegar a 25+ de afecto celebra una Boda Real (+15 Derecho a Gobernar) y organiza banquetes."),
    ("12. ALDEAS, VOLUNTARIOS Y SAQUEOS", "ALDEA", "• Recluta voluntarios propios de cada Reino por 10 denares en su aldea.\n• Saquear aldeas enemigas da botín rápido a cambio de perder Honor."),
    ("13. ASEDIOS FIELES A WARBAND", "ASEDIO", "• Reúne al menos 25 soldados y elige entre construir Escaleras de Asedio, Torre de Asedio (mejorada por Ingeniería) o Rendir por Hambre."),
    ("14. FEUDOS, IMPUESTOS Y REINO PROPIO", "REINO_PROPIO", "• Tus ciudades conquistadas generan impuestos semanales (+350 denares/semana) y permiten dejar guarnición.\n• Funda tu propio Reino independiente y reclama toda Calradia."),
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
            COMPANEROS_DB.append(COMPANERO_GONZALO)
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
        self.unidad_mejorar = None
        self.encuentro_actual = None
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

    def recalcular_tropas_desde_roster(self):
        d = self.juego.datos
        roster = d.setdefault('roster', {})
        nuevos = {'reclutas': 0, 'infanteria': 0, 'arqueros': 0, 'caballeria': 0}
        for u, cant in list(roster.items()):
            if cant <= 0:
                del roster[u]; continue
            cat = ARBOL_TROPAS.get(u, {}).get('cat', 'infanteria')
            nuevos[cat] = nuevos.get(cat, 0) + cant
        d['tropas'] = nuevos
        return roster

    def sincronizar_roster(self):
        d = self.juego.datos
        roster = d.setdefault("roster", {})
        t = d["tropas"]
        tot_r = sum(roster.values())
        tot_t = sum(t.values())
        if tot_r == 0 and tot_t > 0:
            reino_act = self.juego.lugar_actual()["faccion"]
            rec_nom = RECLUTA_POR_REINO.get(reino_act, "Aldeano (Swadia)")
            if t.get("reclutas", 0) > 0: roster[rec_nom] = t["reclutas"]
            if t.get("infanteria", 0) > 0: roster["Miliciano Swadiano"] = t["infanteria"]
            if t.get("arqueros", 0) > 0: roster["Ballestero Rhodok"] = t["arqueros"]
            if t.get("caballeria", 0) > 0: roster["Jinete Khergit"] = t["caballeria"]
        elif tot_r != tot_t:
            dif = tot_r - tot_t
            if dif > 0:
                for k in list(roster.keys()):
                    if dif <= 0: break
                    quitar = min(roster[k], dif)
                    roster[k] -= quitar
                    dif -= quitar
                    if roster[k] <= 0: del roster[k]
            elif dif < 0:
                rec_nom = RECLUTA_POR_REINO.get(self.juego.lugar_actual()["faccion"], "Aldeano (Swadia)")
                roster[rec_nom] = roster.get(rec_nom, 0) + abs(dif)
        nuevos = {"reclutas": 0, "infanteria": 0, "arqueros": 0, "caballeria": 0}
        for u, cant in list(roster.items()):
            if cant <= 0:
                del roster[u]; continue
            cat = ARBOL_TROPAS.get(u, {}).get("cat", "infanteria")
            nuevos[cat] = nuevos.get(cat, 0) + cant
        d["tropas"] = nuevos
        return roster

    def bono_equipo_heroe(self):
        eq = self.juego.datos.get("equipo_heroe", {})
        return sum(EQUIPO_CATALOGO.get(item, {}).get("bono", 0) for item in eq.values())

    def guardar_partida_real(self):
        try:
            self.sincronizar_roster()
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
                self.sincronizar_roster()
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
            COMPANEROS_DB.append(COMPANERO_GONZALO)
            self.mostrar_creacion()
        if hay_partida:
            box.add_widget(self.btn("CONTINUAR ÚLTIMA PARTIDA", (0.14, 0.25, 0.14, 1), continuar, 54))
        box.add_widget(self.btn("COMENZAR NUEVA AVENTURA", (0.28, 0.14, 0.10, 1), nueva, 54))
        box.add_widget(self.btn("MODO DESARROLLADOR (9.000.000 den | 200 Tropas)", (0.28, 0.14, 0.32, 1), self.iniciar_dev, 50))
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
        REINOS_INICIO = {
            "Reino de Swadia": {}, "Reino de los Nords": {}, "Reino de Vaegir": {},
            "Reino de Rhodok": {}, "Kanato Khergit": {}, "Sultanato Sarraní": {}, "Reino de Hispania": {}
        }
        preguntas = [
            ("1. Tu padre fue:", CREACION_PADRE),
            ("2. Tu infancia transcurrió como:", CREACION_INFANCIA),
            ("3. De joven trabajaste como:", CREACION_JUVENTUD),
            ("4. Tu motivo para venir a Calradia:", CREACION_MOTIVO),
            ("5. Reino donde desembarcas:", REINOS_INICIO),
            ("6. Dificultad de campaña:", {"Normal": {}, "Difícil": {}, "Extremo": {}})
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
            if len(spinners) > 5:
                self.juego.datos["dificultad"] = spinners[5].text
            if len(spinners) > 4:
                reino_el = spinners[4].text
                cands = [idx for idx, ciu in enumerate(self.juego.datos["mundo"]) if ciu["faccion"] == reino_el]
                if cands:
                    self.juego.datos["ciudad_id"] = random.choice(cands)
            self.juego.datos["en_aldea"] = False
            self.juego.datos["creado"] = True
            self.sincronizar_roster()
            self.anotar_registro(f"Comienzas tu aventura como {ent.text.strip() or 'Héroe'} en {self.juego.lugar_actual()['ciudad']}.")
            self.guardar_partida_real()
            self.dibujar()
        c.add_widget(self.btn("COMENZAR AVENTURA EN CALRADIA", (0.14, 0.25, 0.14, 1), ok, 52))
        sc.add_widget(c)
        self.raiz.add_widget(sc)
    def dibujar(self):
        self.raiz.clear_widgets()
        if self.juego.datos.get("ciudad_id", 0) >= len(self.juego.datos.get("mundo", [])):
            self.juego.datos["ciudad_id"] = 0
        self.sincronizar_roster()
        d, lug = self.juego.datos, self.juego.lugar_actual()
        sitio = lug["aldea"] if d.get("en_aldea") else lug["ciudad"]
        top = self.lbl(f"DÍA {d['dia']} | {sitio} | {d['denares']} DEN\nTropas:{self.juego.total_tropas()}/{self.juego.limite_tropas()} Comida:{d['comida']} Moral:{d['moral']}% Fama:{d['renombre']}", (0.79, 0.63, 0.31, 1), 12, True, caja=True)
        self.raiz.add_widget(top)

        mapa_esc = {
            "CASTILLO": ("CASTILLO", f"SALA DEL TRONO - {lug['ciudad'].upper()}"),
            "MAZMORRA": ("MAZMORRA", f"MAZMORRAS DE {lug['ciudad'].upper()}"),
            "BODA": ("BODA", f"BODA REAL EN {lug['ciudad'].upper()}"),
            "TABERNA": ("TABERNA", f"TABERNA DE {lug['ciudad'].upper()}"),
            "MERCADO": ("MERCADO_ESC", f"MERCADO DE {lug['ciudad'].upper()}"),
            "ARMERO": ("ARMERO", f"ARMERO Y ESTABLO - {lug['ciudad'].upper()}"),
            "TORNEO": ("TORNEO", f"ARENA DE TORNEOS - {lug['ciudad'].upper()}"),
            "GREMIO": ("GREMIO", f"GREMIO Y TALLERES - {lug['ciudad'].upper()}"),
            "REINO_PROPIO": ("REINO_PROPIO", f"CORTE REAL DE {(d.get('nombre_reino') or 'TU REINO').upper()}"),
            "ENCUENTRO": ("ENCUENTRO_MAPA", "ENCUENTRO EN LOS CAMINOS DE CALRADIA"),
            "ASEDIO_PREP": ("ASEDIO", f"PREPARANDO ASEDIO A {lug['ciudad'].upper()}"),
        }
        if d.get("batalla"):
            t_esc, tit_esc = ("ASEDIO" if d["batalla"].get("es_asedio") else "BATALLA"), f"BATALLA: {d['batalla']['terreno']['nombre'].upper()}"
        elif self.subvista in mapa_esc:
            t_esc, tit_esc = mapa_esc[self.subvista]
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
            if self.subvista == "ENCUENTRO" and self.encuentro_actual:
                enc = self.encuentro_actual
                c.add_widget(self.lbl(enc["desc"], (0.95, 0.85, 0.45, 1), 13, True, caja=True))
                for txt_op, act_op in enc["opciones"]:
                    c.add_widget(self.btn(txt_op, (0.14, 0.25, 0.14, 1), lambda a=act_op: self.resolver_encuentro(a), 45))
            elif self.subvista == "ASEDIO_PREP":
                ing = self.juego.skill_efectiva("ingenieria")
                c.add_widget(self.lbl(f"PREPARATIVOS DE ASEDIO A {lug['ciudad'].upper()}\nGuarnición defensora: {lug['guarnicion']} | Tu Ingeniería: {ing}", (0.92, 0.38, 0.38, 1), 13, True, caja=True))
                c.add_widget(self.btn("CONSTRUIR ESCALERAS DE ASEDIO (Asalto rápido)", (0.36, 0.10, 0.10, 1), lambda: self.ejecutar_asedio("ESCALERAS"), 45))
                c.add_widget(self.btn("CONSTRUIR TORRE DE ASEDIO (150 den | Reduce bajas)", (0.14, 0.25, 0.14, 1), lambda: self.ejecutar_asedio("TORRE"), 45))
                c.add_widget(self.btn("MANTENER CERCO Y RENDIR POR HAMBRE (-15 Comida)", (0.28, 0.20, 0.09, 1), lambda: self.ejecutar_asedio("HAMBRE"), 45))
                c.add_widget(self.btn("LEVANTAR EL ASEDIO Y RETIRARSE", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "VIAJAR_REINO":
                c.add_widget(self.lbl("MAPA DE CALRADIA - PASO 1\nElige a qué Reino quieres viajar:", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("CANCELAR Y VOLVER", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
                reinos = list(dict.fromkeys(ciu["faccion"] for ciu in d["mundo"]))
                for r in reinos:
                    suf = " (ESTÁS AQUÍ)" if r == lug["faccion"] else ""
                    c.add_widget(self.btn(f"{r}{suf}", (0.17, 0.13, 0.09, 1), lambda rk=r: self.elegir_reino_viaje(rk), 44))
            elif self.subvista == "VIAJAR_CIUDAD":
                c.add_widget(self.lbl(f"MAPA DE CALRADIA - PASO 2 ({self.reino_viaje})", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("CASTILLOS Y ALDEAS DEL REINO", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("FORTALEZAS"), 44))
                c.add_widget(self.btn("VOLVER A ELEGIR REINO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 44))
                for idx, ciu in enumerate(d["mundo"]):
                    if ciu["faccion"] == self.reino_viaje:
                        p_tag = " [PUERTO]" if ciu["ciudad"] in PUERTOS_CALRADIA else ""
                        c.add_widget(self.btn(f"VIAJAR A {ciu['ciudad'].upper()}{p_tag} (Aldea: {ciu['aldea']})", (0.14, 0.25, 0.14, 1), lambda i=idx: self.viajar_a(i), 44))

            elif self.subvista == "FORTALEZAS":
                conq_f, ald_conq = d.setdefault("fortalezas_jugador", []), d.setdefault("aldeas_conquistadas", [])
                c.add_widget(self.lbl(f"CASTILLOS Y ALDEAS ({self.reino_viaje.upper()}):", (0.79, 0.63, 0.31, 1), 13, True))
                for item_c in CASTILLOS_Y_ALDEAS.get(self.reino_viaje, []):
                    cf = item_c["castillo"]
                    dueno_c = "TU CASTILLO" if cf in conq_f else self.reino_viaje
                    c.add_widget(self.btn(f"ASEDIAR {cf.upper()} ({dueno_c})", (0.36, 0.10, 0.10, 1), lambda nom_f=cf: self.asediar_fortaleza(nom_f), 44))
                    for ald_c in item_c.get("aldeas", []):
                        marca_a = " [TU ALDEA]" if ald_c in ald_conq else ""
                        c.add_widget(self.btn(f"   ALDEA DE {ald_c.upper()}{marca_a}", (0.17, 0.13, 0.09, 1), lambda na=ald_c, rf=self.reino_viaje: self.visitar_aldea_castillo(na, rf), 40))
                c.add_widget(self.btn("VOLVER A CIUDADES", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("VIAJAR_CIUDAD"), 44))
            elif self.subvista == "PUERTO":
                c.add_widget(self.lbl(f"PUERTO MARÍTIMO DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                for pr_m, val_m in MERCANCIAS_PUERTO.items():
                    ten = d["inventario"].get(pr_m, 0)
                    c.add_widget(self.btn(f"COMPRAR {pr_m.upper()} ({val_m} den | Tienes: {ten})", (0.14, 0.25, 0.14, 1), lambda p=pr_m, v=val_m: self.comprar_prod(p, v), 42))
                    if ten > 0:
                        c.add_widget(self.btn(f"VENDER {pr_m.upper()} (+{int(val_m*1.35)} den)", (0.29, 0.22, 0.10, 1), lambda p=pr_m, v=int(val_m*1.35): self.vender_prod(p, v), 42))
                for p_dest in PUERTOS_CALRADIA:
                    if p_dest != lug["ciudad"]:
                        c.add_widget(self.btn(f"ZARPAR A PUERTO DE {p_dest.upper()} (40 den)", (0.12, 0.24, 0.34, 1), lambda pd=p_dest: self.zarpar_puerto(pd), 43))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "CAMPAMENTO":
                ban_t = d.get("estandarte") or "Sin Estandarte"
                con_t = d.get("contrato_mercenario") or "Ninguno"
                c.add_widget(self.lbl(f"CAMPAMENTO DE {d['nombre'].upper()} | Dificultad: {d.get('dificultad', 'Normal')} | Estandarte: {ban_t} | Contrato: {con_t}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if not d.get("estandarte") and (d.get("renombre", 0) >= 100 or d.get("rango_politico") or d.get("contrato_mercenario")):
                    for est_b in ESTANDARTES_DB:
                        c.add_widget(self.btn(f"IZAR ESTANDARTE: {est_b}", (0.22, 0.16, 0.28, 1), lambda eb=est_b: self.elegir_estandarte(eb), 42))
                for lib_n, (sk_l, bon_l, pr_l) in LIBROS_REFERENCIA.items():
                    if lib_n not in d.setdefault("libros_ref", []):
                        c.add_widget(self.btn(f"LIBRO: {lib_n} (+{bon_l} {sk_l.upper()} = {pr_l} den)", (0.14, 0.25, 0.14, 1), lambda ln=lib_n, sk=sk_l, bn=bon_l, pr=pr_l: self.comprar_libro_ref(ln, sk, bn, pr), 42))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "COMERCIO":
                c.add_widget(self.lbl(f"BARRIO COMERCIAL DE {lug['ciudad'].upper()}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                c.add_widget(self.btn("MERCADO DE BIENES Y PROVISIONES", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMERCIANTE DE CABALLOS Y MONTURAS", (0.25, 0.18, 0.10, 1), lambda: self.ir_subvista("CABALLOS"), 45))
                c.add_widget(self.btn("ARMERO Y HERRERO DE GUERRA", (0.22, 0.16, 0.14, 1), lambda: self.ir_subvista("ARMERO"), 45))
                if lug["ciudad"] in PUERTOS_CALRADIA:
                    c.add_widget(self.btn("MUELLE Y COMERCIO MARÍTIMO DE ULTRAMAR", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "CASTILLO":
                lord = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Gobernador"))
                dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
                rel_d = d.setdefault("relaciones_damas", {}).get(dama, 0)
                c.add_widget(self.lbl(f"CASTILLO DE {lug['ciudad'].upper()}\nSeñor: {lord} ({lug['faccion']})", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn(f"PEDIR MISIÓN A {lord.upper()}", (0.17, 0.13, 0.09, 1), self.hablar_lord, 45))
                if d.get("rango_politico") == f"Vasallo de {lug['faccion']}":
                    c.add_widget(self.btn("UNIRSE A CAMPAÑA DEL MARISCAL (+Fama y Botín)", (0.36, 0.12, 0.12, 1), self.campana_mariscal, 45))
                c.add_widget(self.btn("ENTRAR A LA MAZMORRA (Rescatar Lores Prisioneros)", (0.18, 0.20, 0.28, 1), lambda: self.ir_subvista("MAZMORRA"), 45))
                ult_fest = d.setdefault("ultimo_festin", {}).get(lug["ciudad"], -99)
                rel_fac = self._asegurar_relaciones().get(lug["faccion"], 0)
                if (d.get("renombre", 0) >= 150 or rel_fac >= 15) and (d["dia"] - ult_fest >= 15):
                    c.add_widget(self.btn("ASISTIR A FESTÍN REAL EN LA SALA (Invitado | +Relación)", (0.28, 0.20, 0.09, 1), self.asistir_festin_real, 45))
                if self._asegurar_relaciones().get(lug["faccion"], 0) <= -15:
                    c.add_widget(self.btn("INFILTRARSE DISFRAZADO DE PEREGRINO (Ciudad Enemiga)", (0.36, 0.10, 0.10, 1), self.infiltrarse_ciudad, 45))
                ult_vis = d.setdefault("ultima_visita_dama", {}).get(dama, -99)
                if d["dia"] - ult_vis >= 5:
                    c.add_widget(self.btn(f"VISITAR A {dama.upper()} (Afecto: {rel_d}/100)", (0.28, 0.18, 0.08, 1), self.cortejar_dama, 45))
                else:
                    faltan = 5 - (d["dia"] - ult_vis)
                    c.add_widget(self.lbl(f"{dama} recibirá visitas de nuevo en {faltan} día(s).", (0.75, 0.70, 0.62, 1), 12))
                if d.get("poemas", 0) > 0:
                    c.add_widget(self.btn(f"RECITAR POEMA DE TROVADOR ({d['poemas']} disp. | +10 Afecto)", (0.22, 0.14, 0.28, 1), self.recitar_poema_dama, 45))
                if d.get("torneo_ganado"):
                    c.add_widget(self.btn(f"DEDICAR VICTORIA DE TORNEO A {dama.upper()} (+15 Afecto)", (0.14, 0.25, 0.14, 1), self.dedicar_torneo_dama, 45))
                if rel_d >= 80 and not d.get("conyuge"):
                    c.add_widget(self.btn(f"CELEBRAR BODA REAL CON {dama.upper()} (+15 Derecho Gobernar)", (0.36, 0.12, 0.20, 1), lambda dm=dama: self.celebrar_boda(dm), 45))
                elif d.get("conyuge"):
                    c.add_widget(self.btn("ORGANIZAR BANQUETE REAL (300 den | +Relación Reinos)", (0.28, 0.20, 0.09, 1), self.organizar_banquete, 45))
                c.add_widget(self.btn("SALIR A LA CIUDAD", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 45))
            elif self.subvista == "MAZMORRA":
                ult_res = d.setdefault("ultimo_rescate_maz", {}).get(lug["ciudad"], -99)
                hay_preso = (d["dia"] - ult_res >= 10)
                if hay_preso:
                    lores_cautivos = ["Conde Grainwad", "Jarl Olaf", "Boyardo Vuldrat", "Conde Matheas", "Noyan Urumuda", "Emir Atis"]
                    motivos = ["Capturado en escaramuza fronteriza", "Traicionado tras un asedio", "Emboscado mientras recaudaba impuestos", "Prisionero de guerra sin rescate pagado"]
                    sem_m = sum(ord(ch) for ch in lug["ciudad"]) + (d["dia"] // 10)
                    preso_nom = lores_cautivos[sem_m % len(lores_cautivos)]
                    motivo_txt = motivos[sem_m % len(motivos)]
                    c.add_widget(self.lbl(f"CALABOZOS DE {lug['ciudad'].upper()}\nPrisionero: {preso_nom} ({lug['faccion']})\nMotivo: {motivo_txt}.", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                    c.add_widget(self.btn(f"SOBORNAR CARCELERO Y LIBERAR A {preso_nom.upper()} (200 den)", (0.14, 0.25, 0.14, 1), lambda p=preso_nom: self.rescatar_lord_mazmorra(True, p), 45))
                    c.add_widget(self.btn(f"ASALTAR CELDA Y RESCATAR A {preso_nom.upper()} (+Honor)", (0.36, 0.10, 0.10, 1), lambda p=preso_nom: self.rescatar_lord_mazmorra(False, p), 45))
                else:
                    faltan_m = 10 - (d["dia"] - ult_res)
                    c.add_widget(self.lbl(f"CALABOZOS DE {lug['ciudad'].upper()}\nLas celdas están vacías por ahora (próximo traslado en {faltan_m} día(s)).", (0.75, 0.70, 0.62, 1), 13, True, caja=True))
                c.add_widget(self.btn("VOLVER AL CASTILLO", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("CASTILLO"), 44))
            elif self.subvista == "BODA":
                c.add_widget(self.lbl(f"¡BODA REAL CELEBRADA!\nTu unión con {d.get('conyuge', 'tu Dama')} resuena en toda Calradia (+15 Derecho a Gobernar y +30 Fama).", (0.95, 0.85, 0.45, 1), 13, True, caja=True))
                c.add_widget(self.btn("VOLVER AL CASTILLO", (0.14, 0.25, 0.14, 1), lambda: self.ir_subvista("CASTILLO"), 46))
            elif self.subvista == "TORNEO":
                c.add_widget(self.lbl(f"ARENA DE {lug['ciudad'].upper()} - Ronda {self.torneo_ronda}/3\nApuesta acumulada: {self.torneo_apuesta} denares", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if self.torneo_ronda == 0:
                    c.add_widget(self.btn("PRÁCTICAS DE COMBATE EN LA ARENA (Gratis | +15-40 den)", (0.17, 0.13, 0.09, 1), self.practica_arena, 45))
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
                else:
                    c.add_widget(self.btn(f"VENDER {actual_emp.upper()} (+750 denares)", (0.36, 0.10, 0.10, 1), self.vender_empresa, 45))
                c.add_widget(self.btn("VOLVER A LA PLAZA", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "REINO_PROPIO":
                dg = d.get("derecho_gobernar", 0)
                ministro = d.get("ministro", "Ninguno nombrado")
                c.add_widget(self.lbl(f"CORTE REAL DE {(d.get('nombre_reino') or 'CALRADIA LIBRE').upper()}\nDerecho a Gobernar: {dg}/100 | Ministro: {ministro}\nGuarnición en {lug['ciudad']}: {lug.get('guarnicion', 0)} soldados", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                if d["companeros"]:
                    c.add_widget(self.btn(f"NOMBRAR A {d['companeros'][0].upper()} COMO MINISTRO REAL", (0.17, 0.13, 0.09, 1), self.nombrar_ministro, 45))
                if lug.get("dueno_jugador"):
                    c.add_widget(self.btn("DEJAR +5 SOLDADOS DE GUARNICIÓN EN ESTE FEUDO", (0.14, 0.25, 0.14, 1), self.reforzar_guarnicion_feudo, 45))
                c.add_widget(self.btn("ENVIAR EMISARIO DIPLOMÁTICO (250 den | +10 Derecho Gobernar)", (0.14, 0.25, 0.14, 1), self.enviar_emisario, 45))
                c.add_widget(self.btn("VOLVER A LA CIUDAD", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "TABERNA":
                semilla = sum(ord(ch) for ch in lug["ciudad"]) + d.get("dia", 1)
                c.add_widget(self.lbl(f"TABERNA DE {lug['ciudad'].upper()}\nHumo de pipa, jarras de cerveza, bardos y mercenarios buscando contrato.", (0.79, 0.63, 0.31, 1), 13, caja=True))
                c.add_widget(self.btn("TABERNERO: INVITAR A RONDA (+12 Moral = 25 den)", (0.14, 0.25, 0.14, 1), self.ronda_taberna, 44))
                c.add_widget(self.btn("TABERNERO: PREGUNTAR POR RUMORES Y TRABAJOS", (0.17, 0.13, 0.09, 1), self.rumores_tabernero, 44))
                c.add_widget(self.btn(f"INTERMEDIARIO DE RESCATES (Vender {d.get('prisioneros', 0)} prisioneros)", (0.28, 0.20, 0.09, 1), self.vender_prisioneros, 44))
                if "Mayo" not in d["companeros"] and (semilla % 2 == 0):
                    c.add_widget(self.btn("COMPAÑERO: MAYO (Coloso a Dos Manos | Gratis)", (0.17, 0.13, 0.09, 1), lambda: self.contratar_comp(COMPANERO_MAYO), 44))
                pool_merc = [("Espadachín Mercenario", 3, 95), ("Ballestero Mercenario", 3, 105), ("Caballería Mercenaria", 2, 140), ("Lancero Rhodok", 3, 90), ("Arquero Sarraní", 3, 95), ("Escudero Swadiano", 2, 150), ("Guerrero Nord", 3, 100), ("Arquero Vaegir", 3, 100), ("Jinete Khergit", 2, 135)]
                contratados_hoy = d.setdefault("merc_contratados", [])
                for nom_m, cant_m, costo_m in (pool_merc[semilla % len(pool_merc)], pool_merc[(semilla + 4) % len(pool_merc)]):
                    clave_m = f"{lug['ciudad']}_{d['dia']}_{nom_m}"
                    if clave_m not in contratados_hoy:
                        c.add_widget(self.btn(f"CONTRATAR {cant_m} {nom_m.upper()} ({costo_m} den)", (0.14, 0.25, 0.14, 1), lambda nm=nom_m, cm=cant_m, pr=costo_m: self.contratar_mercenarios(nm, cm, pr), 44))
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
                c.add_widget(self.lbl(f"MERCADO DE {lug['ciudad'].upper()} (Día {d['dia']})\nBarato hoy: {lug['barato']} | Caro hoy: {lug['caro']}", (0.79, 0.63, 0.31, 1), 13, True))
                for prod, base in PRECIOS_BASE.items():
                    mult = 0.7 if prod == lug["barato"] else (1.45 if prod == lug["caro"] else 1.0)
                    fluc = 0.85 + (((sum(ord(ch) for ch in prod + lug["ciudad"]) + d.get("dia", 1)) % 35) / 100.0)
                    precio = max(5, int(base * mult * fluc)); tiene = d["inventario"].get(prod, 0)
                    c.add_widget(self.btn(f"Comprar {prod} ({precio} den) [Tienes: {tiene}]", (0.14, 0.25, 0.14, 1), lambda p=prod, pr=precio: self.comprar_prod(p, pr), 42))
                    if tiene > 0:
                        c.add_widget(self.btn(f"Vender 1 de {prod} (+{precio} den)", (0.29, 0.22, 0.10, 1), lambda p=prod, pr=precio: self.vender_prod(p, pr), 42))
                c.add_widget(self.btn("SALIR DEL MERCADO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif self.subvista == "ARMERO":
                c.add_widget(self.lbl(f"ARMERO Y TRATANTE DE CABALLOS - {lug['ciudad'].upper()}\nCompra armas/armaduras/caballos o vende el botín saqueado.", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
                for item, info in EQUIPO_CATALOGO.items():
                    c.add_widget(self.btn(f"Comprar {item} [{info['slot'].upper()} +{info['bono']}] ({info['precio']} den)", (0.14, 0.25, 0.14, 1), lambda it=item, pr=info["precio"]: self.comprar_equipo(it, pr), 42))
                mochila = d.setdefault("mochila_equipo", {})
                if mochila:
                    c.add_widget(self.lbl("BOTÍN Y EQUIPO EN TU MOCHILA (Toca para vender):", (0.79, 0.63, 0.31, 1), 13, True))
                    for item, cant in list(mochila.items()):
                        if cant > 0:
                            val_v = max(15, EQUIPO_CATALOGO.get(item, {}).get("precio", 80) // 2)
                            c.add_widget(self.btn(f"Vender {item} x{cant} (+{val_v} den)", (0.29, 0.22, 0.10, 1), lambda it=item, vv=val_v: self.vender_equipo(it, vv), 42))
                c.add_widget(self.btn("SALIR DEL ARMERO", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 44))
            elif d.get("en_aldea"):
                rec_r = RECLUTA_POR_REINO.get(lug["faccion"], "Aldeano (Swadia)")
                clave_ald = f"{lug['aldea']}_{d['dia']}"
                disp_dic = d.setdefault("aldeanos_aldea", {})
                if clave_ald not in disp_dic:
                    disp_dic[clave_ald] = random.randint(2, 6)
                disp_a = disp_dic[clave_ald]
                c.add_widget(self.lbl(f"{lug['aldea'].upper()} ({lug['faccion']})\nVoluntarios disponibles hoy: {disp_a} ({rec_r})", (0.79, 0.63, 0.31, 1), 13, True))
                if disp_a > 0:
                    c.add_widget(self.btn(f"RECLUTAR 1 {rec_r.upper()} ({disp_a} disp. | 10 den)", (0.14, 0.25, 0.14, 1), self.reclutar_1, 45))
                else:
                    c.add_widget(self.lbl("No quedan más voluntarios en esta aldea hoy. Vuelve mañana o duerme en la posada.", (0.75, 0.70, 0.62, 1), 12))
                c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))
                c.add_widget(self.btn(f"VOLVER A {lug['ciudad'].upper()}", (0.17, 0.13, 0.09, 1), self.alternar_aldea, 45))
            else:
                lord_c = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Señor"))
                c.add_widget(self.lbl(f"CIUDAD DE {lug['ciudad'].upper()} ({lug['faccion']})\nSeñor: {lord_c} | Barato: {lug['barato']} | Caro: {lug['caro']}", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("PATRULLAR ALREDEDORES (Bandidos / Guaridas)", (0.36, 0.10, 0.10, 1), self.patrullar, 45))
                c.add_widget(self.btn("VIAJAR (ELEGIR REINO / CIUDAD / ALDEA)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 45))
                c.add_widget(self.btn("ENTRAR AL CASTILLO (Lores / Mazmorra / Cortejo)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("CASTILLO"), 45))
                c.add_widget(self.btn("ARENA Y TORNEOS REALES (Apostar y Competir)", (0.28, 0.18, 0.08, 1), lambda: self.ir_subvista("TORNEO"), 45))
                c.add_widget(self.btn("GREMIO DE ARTESANOS (Empresas Productivas)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("GREMIO"), 45))
                c.add_widget(self.btn(f"IR A {lug['aldea'].upper()} (Reclutar / Saquear)", (0.14, 0.25, 0.14, 1), self.alternar_aldea, 45))
                c.add_widget(self.btn("POSADA: PASAR LA NOCHE EN LA CIUDAD (25 den | Renovar todo)", (0.15, 0.22, 0.32, 1), self.dormir_posada, 45))
                if lug["ciudad"] in PUERTOS_CALRADIA:
                    c.add_widget(self.btn("MUELLE Y PUERTO MARÍTIMO (Zarpar / Comercio Ultramar)", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))
                c.add_widget(self.btn("CAMPAMENTO Y PROPIEDADES (Estandarte / Libros / Feudos)", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 44))
                c.add_widget(self.btn("CAMPAMENTO Y PROPIEDADES (Estandarte / Libros)", (0.20, 0.18, 0.28, 1), lambda: self.ir_subvista("CAMPAMENTO"), 44))
                if lug["ciudad"] in ["Praven", "Tihr", "Sargoth", "Wercheg", "Rivacheg", "Yalen", "Shariz", "Bariyye", "Málaga"]:
                    c.add_widget(self.btn("MUELLE Y PUERTO MARÍTIMO (Zarpar / Ultramar)", (0.12, 0.24, 0.34, 1), lambda: self.ir_subvista("PUERTO"), 45))
                c.add_widget(self.btn("ENTRAR A LA TABERNA (Mercenarios / Héroes / Viajero)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("TABERNA"), 45))
                c.add_widget(self.btn("ARMERO Y TRATANTE DE CABALLOS (Comprar / Vender Botín)", (0.22, 0.16, 0.10, 1), lambda: self.ir_subvista("ARMERO"), 45))
                c.add_widget(self.btn(f"MERCADO DE BIENES ({lug['barato']} / {lug['caro']})", (0.28, 0.20, 0.09, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMPRAR COMIDA (+15 = 20 denares)", (0.14, 0.25, 0.14, 1), self.comida, 45))
                if any(ciu.get("dueno_jugador") for ciu in d["mundo"]):
                    c.add_widget(self.btn("CORTE DE TU REINO PROPIO (Feudos / Derecho Gobernar)", (0.22, 0.14, 0.28, 1), lambda: self.ir_subvista("REINO_PROPIO"), 45))
                c.add_widget(self.btn(f"ASEDIAR {lug['ciudad'].upper()} (Guarnición: {lug['guarnicion']})", (0.36, 0.10, 0.10, 1), self.asediar, 45))
        elif self.pestana == "EJERCITO":
            roster = self.sincronizar_roster()
            exp_t = d.get("exp_tropas", 0)
            her_dic = d.get("heridos_roster", {})
            her_tot = sum(her_dic.values())
            det_her = ", ".join(f"{k} x{v}" for k, v in her_dic.items()) if her_dic else "Ninguno"
            c.add_widget(self.lbl(f"EJÉRCITO ({self.juego.total_tropas()}/{self.juego.limite_tropas()}) | Heridos ({her_tot}): {det_her}\nEXP Tropa: {exp_t} | Prisioneros: {d.get('prisioneros', 0)}", (0.79, 0.63, 0.31, 1), 13, True, caja=True))
            if self.unidad_mejorar and self.unidad_mejorar in roster:
                u_sel = self.unidad_mejorar
                info_u = ARBOL_TROPAS.get(u_sel, {})
                c.add_widget(self.lbl(f"ELIGE RAMA DE ASCENSO PARA {u_sel.upper()} ({info_u.get('costo', 20)} den + {info_u.get('exp', 20)} EXP):", (0.95, 0.85, 0.45, 1), 13, True, caja=True))
                disp_u = roster.get(u_sel, 0)
                c_u = max(1, info_u.get("costo", 20))
                e_u = max(1, info_u.get("exp", 20))
                max_pos = min(disp_u, d["denares"] // c_u, d.get("exp_tropas", 0) // e_u)
                for dest in info_u.get("opciones", []):
                    cat_d = ARBOL_TROPAS.get(dest, {}).get("cat", "").upper()
                    c.add_widget(self.btn(f"ASCENDER 1 -> {dest.upper()} [{cat_d}]", (0.14, 0.25, 0.14, 1), lambda o=u_sel, dst=dest: self.confirmar_ascenso(o, dst, 1), 44))
                    if max_pos > 1:
                        c.add_widget(self.btn(f"ASCENDER TODOS (x{max_pos}) -> {dest.upper()} ({max_pos*c_u}d | {max_pos*e_u}EXP)", (0.20, 0.34, 0.16, 1), lambda o=u_sel, dst=dest, n=max_pos: self.confirmar_ascenso(o, dst, n), 44))
                c.add_widget(self.btn("CANCELAR MEJORA", (0.28, 0.10, 0.10, 1), lambda: self.seleccionar_mejora(None), 42))
            for u_nom, cant in roster.items():
                info_u = ARBOL_TROPAS.get(u_nom, {"reino": "Calradia", "cat": "tropa", "costo": 0, "exp": 0, "opciones": []})
                fila = BoxLayout(size_hint_y=None, height="44dp", spacing=6)
                et_u = CajaPergamino(text=f"{u_nom} x{cant} ({info_u['reino']})", color=(0.91, 0.86, 0.77, 1), font_size="12sp", bold=True, halign="left", valign="middle")
                et_u.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 16, None)))
                fila.add_widget(et_u)
                if info_u.get("opciones"):
                    puede = (exp_t >= info_u["exp"] and d["denares"] >= info_u["costo"])
                    b_mej = BotonMedieval(text="MEJORAR" if puede else f"{info_u['exp']}EXP/{info_u['costo']}d", bg=(0.14, 0.25, 0.14, 1) if puede else (0.16, 0.14, 0.12, 1), font_size="11sp", size_hint_x=None, width="108dp")
                    b_mej.bind(on_release=lambda inst, u=u_nom: self.seleccionar_mejora(u))
                    fila.add_widget(b_mej)
                c.add_widget(fila)
            if d.get("prisioneros", 0) > 0:
                c.add_widget(self.btn(f"RECLUTAR PRISIONEROS A TUS FILAS ({d['prisioneros']} disp. | -5 Moral)", (0.28, 0.20, 0.09, 1), self.reclutar_prisioneros, 44))
            if d["companeros"]:
                c.add_widget(self.btn(f"ENVIAR A {d['companeros'][0].upper()} A DIFUNDIR TU NOMBRE (+5 Derecho Gobernar)", (0.18, 0.20, 0.30, 1), self.enviar_companero_derecho, 44))
            if self.juego.total_tropas() > 1:
                c.add_widget(self.btn("DESPEDIR / PRESCINDIR DE 1 SOLDADO DEL EJÉRCITO (Reducir Paga/Comida)", (0.28, 0.10, 0.10, 1), self.licenciar_tropa, 44))
            c.add_widget(self.lbl(f"COMPAÑEROS ({len(d['companeros'])}/17) - Toca para ver armas, habilidad o mejorar:", (0.79, 0.63, 0.31, 1), 13, True))
            for comp in d["companeros"]:
                nv = d.setdefault("equipo_companeros", {}).get(comp, 0)
                c.add_widget(self.btn(f"HABLAR CON {comp.upper()} (Equipo Nv.{nv})", (0.17, 0.13, 0.09, 1), lambda x=comp: self.interaccion_companero(x), 45))
        elif self.pestana == "HEROE":
            st = d["stats"]; pts = d.get("puntos_stat", 0); hon = d.get("honor", 0); dg = d.get("derecho_gobernar", 0)
            eq_h = d.setdefault("equipo_heroe", {"arma": "Espada Corta", "escudo": "Escudo Redondo", "armadura": "Cota de Malla", "montura": "Caballo de Silla"})
            bono_eq = self.bono_equipo_heroe()
            c.add_widget(self.lbl(f"{d['nombre'].upper()} (Bono Equipo: +{bono_eq} Combate)\nRango: {d.get('rango_politico', 'Aventurero Libre')}\nCónyuge: {d.get('conyuge', 'Soltero/a')}\nRenombre: {d.get('renombre', 0)} | Honor: {hon} | Derecho Gobernar: {dg}\n\nEQUIPO ACTUAL:\n• Arma: {eq_h.get('arma', 'Ninguna')} | Escudo: {eq_h.get('escudo', 'Ninguno')}\n• Armadura: {eq_h.get('armadura', 'Ninguna')} | Montura: {eq_h.get('montura', 'Ninguna')}\n\nATRIBUTOS (Puntos libres: {pts}):\n• Fuerza: {st['fuerza']} | Agilidad: {st['agilidad']}\n• Inteligencia: {st['inteligencia']} | Carisma: {st['carisma']}\n\nHABILIDADES:\n• Liderazgo: {self.juego.skill_efectiva('liderazgo')} | Táctica: {self.juego.skill_efectiva('tactica')}\n• Cirugía: {self.juego.skill_efectiva('cirugia')} | Ingeniería: {self.juego.skill_efectiva('ingenieria')}\n• Saqueo: {self.juego.skill_efectiva('saqueo')} | Comercio: {self.juego.skill_efectiva('comercio')}", sp=12, caja=True))
            mochila = d.setdefault("mochila_equipo", {})
            if any(v > 0 for v in mochila.values()):
                c.add_widget(self.lbl("MOCHILA DE EQUIPO Y BOTÍN SAQUEADO (Equipar):", (0.79, 0.63, 0.31, 1), 13, True))
                for item, cant in list(mochila.items()):
                    if cant > 0 and item in EQUIPO_CATALOGO:
                        sl = EQUIPO_CATALOGO[item]["slot"]
                        c.add_widget(self.btn(f"EQUIPAR {item.upper()} x{cant} [{sl.upper()} +{EQUIPO_CATALOGO[item]['bono']}]", (0.14, 0.25, 0.14, 1), lambda it=item: self.equipar_desde_mochila(it), 42))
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
            feudos = [f"{ciu['ciudad']} (Guarnición: {ciu.get('guarnicion', 0)} | +350 den/sem)" for ciu in d["mundo"] if ciu.get("dueno_jugador")]
            emps = [f"{k}: {v} (+180 den/sem)" for k, v in d.get("empresas", {}).items()]
            guerras = d.get("guerras_activas", ["Reino de Swadia vs Reino de Rhodok"])
            c.add_widget(self.lbl(f"DIPLOMACIA Y RELACIONES:\n{txt_rel}\n\nGUERRAS EN CALRADIA:\n• " + "\n• ".join(guerras) + f"\n\nTUS FEUDOS:\n• " + ("\n• ".join(feudos) if feudos else "Ninguno") + f"\n\nTUS EMPRESAS PRODUCTIVAS:\n• " + ("\n• ".join(emps) if emps else "Ninguna"), sp=12, caja=True))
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
        for r in ("Reino de Swadia", "Reino de los Nords", "Reino de Vaegir", "Reino de Rhodok", "Kanato Khergit", "Sultanato Sarraní", "Reino de Hispania"):
            rels.setdefault(r, 0)
        return rels

    def _avanzar_dia_completo(self):
        d = self.juego.datos
        dia_antes = d.get("dia", 1)
        evs = self.juego.avanzar_dia()
        inst = d.get("stats", {}).get("inteligencia", 5) + self.juego.skill_efectiva("liderazgo") * 2
        if "Lezalit" in d.get("companeros", []): inst += 5
        her = d.setdefault("heridos_roster", {})
        if her:
            curados = []
            for hu in list(her.keys()):
                c_h = min(her[hu], 2)
                her[hu] -= c_h
                if her[hu] <= 0: del her[hu]
                d.setdefault("roster", {})[hu] = d["roster"].get(hu, 0) + c_h
                curados.append(f"{hu} x{c_h}")
            self.recalcular_tropas_desde_roster()
            evs.append("Heridos recuperados: " + ", ".join(curados) + ".")
        if len(d.get("companeros", [])) >= 2 and random.random() < 0.18:
            c1, c2 = random.sample(d["companeros"], 2)
            if c1 != "Mayo" and c2 != "Mayo":
                evs.append(f"Discusión en la marcha entre {c1} y {c2}; medias para mantener la disciplina.")
        if d.get("alguacil_activo"):
            lug_a = self.juego.lugar_actual()
            lug_a["guarnicion"] = lug_a.get("guarnicion", 10) + 3
            evs.append("Alguacil recluta +3 guardias en tu guarnición.")
        if d.get("contrato_mercenario"):
            paga_m = max(30, self.juego.total_tropas() * 3)
            d["denares"] += paga_m
            evs.append(f"Contrato mercenario ({d['contrato_mercenario']}): +{paga_m} denares.")
        if d.get("tropas", {}).get("reclutas", 0) > 0:
            d["exp_tropas"] = d.get("exp_tropas", 0) + inst
            evs.append(f"Instrucción nocturna: +{inst} EXP de tropa.")
        if d.get("dia", 1) // 7 > dia_antes // 7:
            if d.get("empresas"):
                renta = len(d["empresas"]) * 180
                d["denares"] += renta
                evs.append(f"Rentas de tus {len(d['empresas'])} empresas: +{renta} denares.")
            feudos_j = [ciu for ciu in d["mundo"] if ciu.get("dueno_jugador")]
            if feudos_j:
                imp = len(feudos_j) * 350
                d["denares"] += imp
                evs.append(f"Impuestos de tus {len(feudos_j)} feudos: +{imp} denares.")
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

    def orden_batalla(self, k):
        try:
            d = self.juego.datos
            b = d.get("batalla")
            if not b or not isinstance(b, dict):
                d["batalla"] = None
                self.mensaje = "El combate ha concluido."
                self.dibujar()
                return

            ene = b.setdefault("enemigo", {"nombre": "Bandidos", "inf": 4, "arq": 1, "cab": 0, "oro": 80, "renombre": 10, "exp": 40})
            if not self.batalla_info:
                self.batalla_info = {
                    "nombre": ene.get("nombre", "Enemigo"),
                    "ini_propios": self.juego.total_tropas(),
                    "ini_enemigos": ene.get("inf", 0) + ene.get("arq", 0) + ene.get("cab", 0),
                    "roster_ini": dict(self.sincronizar_roster())
                }

            t = d.setdefault("tropas", {"reclutas": 0, "infanteria": 0, "arqueros": 0, "caballeria": 0})
            fuerza_h = d.get("stats", {}).get("fuerza", 5) + self.bono_equipo_heroe()
            tactica = self.juego.skill_efectiva("tactica")
            ataque = t.get("reclutas", 0) * 1.2 + t.get("infanteria", 0) * 2.2 + t.get("arqueros", 0) * 2.4 + t.get("caballeria", 0) * 3.0 + fuerza_h + tactica * 2
            clima_b = CLIMAS_CALRADIA[(d.get("dia", 1) + d.get("ciudad_id", 0)) % len(CLIMAS_CALRADIA)]
            if "ARQUEROS" in str(k): ataque *= (1.15 * clima_b["mult_arq"])
            elif "CABALLERIA" in str(k): ataque *= 1.25
            elif "FLANQUEO" in str(k): ataque *= 1.30

            tot_ene = ene.get("inf", 0) + ene.get("arq", 0) + ene.get("cab", 0)
            bajas_e = max(1, min(tot_ene, int(ataque // 7) + random.randint(0, 2)))
            for tipo_e in ("inf", "arq", "cab"):
                if bajas_e <= 0: break
                q = min(ene.get(tipo_e, 0), bajas_e)
                ene[tipo_e] = ene.get(tipo_e, 0) - q
                bajas_e -= q

            def_bonus = 0.65 if "MURO" in str(k) else (1.15 if "FLANQUEO" in str(k) else 1.0)
            fuerza_e = (ene.get("inf", 0) * 2.1 + ene.get("arq", 0) * 2.5 + ene.get("cab", 0) * 3.2) * def_bonus
            bajas_p = min(self.juego.total_tropas(), max(0, int(fuerza_e // 4) + random.randint(0, 1)))
            roster = d.setdefault("roster", {})
            for _ in range(bajas_p):
                if not roster: break
                u_eleg = random.choice(list(roster.keys()))
                roster[u_eleg] -= 1
                if roster[u_eleg] <= 0: del roster[u_eleg]
            self.recalcular_tropas_desde_roster()

            queda_e = ene.get("inf", 0) + ene.get("arq", 0) + ene.get("cab", 0)
            queda_p = self.juego.total_tropas()
            if queda_e <= 0 or queda_p <= 0:
                d["batalla"] = None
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
                gano = fin_propios > 0
                bajas_ene = info["ini_enemigos"] if gano else max(1, info["ini_enemigos"] - queda_e)
                if gano:
                    oro_g = ene.get("oro", 90)
                    exp_g = ene.get("exp", 50)
                    ren_g = ene.get("renombre", 12)
                    d["denares"] += oro_g
                    d["exp_tropas"] = d.get("exp_tropas", 0) + exp_g
                    d["renombre"] += ren_g
                    d["prisioneros"] = d.get("prisioneros", 0) + random.randint(0, 2)
                    pieza = random.choice(BOTIN_POSIBLE)
                    if not isinstance(d.get("mochila_equipo"), dict): d["mochila_equipo"] = {}
                    d["mochila_equipo"][pieza] = d["mochila_equipo"].get(pieza, 0) + 1
                    res_txt = f"Botín: +{oro_g} den, +{exp_g} EXP, +{ren_g} Fama y +1 {pieza}"
                    estado = "¡VICTORIA EN BATALLA!"
                else:
                    res_txt = "Tus tropas caen derrotadas en el campo."
                    estado = "DERROTA EN BATALLA"
                self.mensaje = f"{estado} vs {info['nombre']}\nMuertos: {txt_mue}\nHeridos: {txt_her}\nBajas enemigas: {bajas_ene}\n{res_txt}"
                self.anotar_registro(f"{estado} vs {info['nombre']} | Muertos: {txt_mue} | Heridos: {txt_her}")
                self.batalla_info = None
            else:
                self.mensaje = f"Choque táctico: Enemigos restantes: {queda_e} | Tus tropas: {queda_p}"
            self.dibujar()
        except Exception as err:
            self.juego.datos["batalla"] = None
            self.batalla_info = None
            self.mensaje = f"Batalla finalizada ({err})."
            self.dibujar()

    def alternar_aldea(self):
        self.juego.datos["en_aldea"] = not self.juego.datos.get("en_aldea", False)
        destino = self.juego.lugar_actual()["aldea"] if self.juego.datos["en_aldea"] else self.juego.lugar_actual()["ciudad"]
        self.mensaje = f"Entras en {destino}."
        self.anotar_registro(self.mensaje)
        self.dibujar()

    def patrullar(self):
        evs = self._avanzar_dia_completo()
        tot = self.juego.total_tropas()
        if random.random() < 0.25 and tot >= 10:
            ene = {"nombre": "Guarida Secreta de Bandidos", "inf": 8, "arq": 5, "cab": 2, "oro": 420, "renombre": 30, "exp": 140}
        elif tot < 12:
            ene = random.choice([{"nombre": "Saqueadores Solitarios", "inf": random.randint(3, 5), "arq": random.randint(0, 1), "cab": 0, "oro": 65, "renombre": 8, "exp": 35}, {"nombre": "Desertores Swadianos", "inf": 4, "arq": 2, "cab": 1, "oro": 110, "renombre": 12, "exp": 55}])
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
        evs = self._avanzar_dia_completo()
        lug = self.juego.lugar_actual()
        ciu = lug["ciudad"]; fac = lug["faccion"]
        azar = random.random()
        if azar < 0.22:
            self.encuentro_actual = {
                "tipo": "CARAVANA", "faccion": fac,
                "desc": f"En el camino hacia {ciu} te cruzas con una Caravana Comercial de {fac}.",
                "opciones": [("Escoltar caravana hasta la ciudad (+140 den | +4 Relación)", "ESCOLTAR"), ("Exigir peaje de paso (+85 den | -5 Relación)", "PEAJE"), ("Asaltar y saquear la caravana (+380 den | -20 Relación)", "ASALTAR"), ("Dejar pasar en paz", "PASAR")]
            }
            self.subvista = "ENCUENTRO"
        elif azar < 0.42:
            lord = LORES_POR_CIUDAD.get(ciu, "Conde Haringoth")
            self.encuentro_actual = {
                "tipo": "LORD", "faccion": fac, "lord": lord,
                "desc": f"La hueste de {lord} ({fac}) marcha por el camino real cerca de {ciu}.",
                "opciones": [("Saludar con honor (+3 Relación | +5 Fama)", "SALUDAR"), ("Desafiar y atacar su ejército (Gran botín | Guerra)", "ATACAR_LORD"), ("Continuar tu marcha", "PASAR")]
            }
            self.subvista = "ENCUENTRO"
        elif azar < 0.54:
            self.encuentro_actual = {
                "tipo": "CAZARRECOMPENSAS", "faccion": fac,
                "desc": "Una patrulla de Cazarrecompensas de Calradia te saluda en el cruce de caminos.",
                "opciones": [("Reclutar 2 Cazarrecompensas a caballo (120 den)", "RECLUTAR_CAZA"), ("Seguir la marcha", "PASAR")]
            }
            self.subvista = "ENCUENTRO"
        else:
            self.subvista = "PRINCIPAL"
        self.mensaje = f"Llegas a {ciu}. " + " ".join(evs)
        self.anotar_registro(f"Viajas hasta {ciu}.")
        self.dibujar()

    def resolver_encuentro(self, act):
        d = self.juego.datos; enc = self.encuentro_actual or {}; fac = enc.get("faccion", "Reino de Swadia")
        rels = self._asegurar_relaciones()
        self.subvista = "PRINCIPAL"; self.encuentro_actual = None
        if act == "ESCOLTAR":
            d["denares"] += 140; rels[fac] += 4; d["renombre"] += 6
            self.mensaje = f"Escoltas la caravana de {fac} (+140 denares, +4 Relación)."
            self.anotar_registro(f"Escoltas caravana de {fac} (+140 den).")
        elif act == "PEAJE":
            d["denares"] += 85; rels[fac] -= 5; d["honor"] = d.get("honor", 0) - 1
            self.mensaje = f"Exiges un peaje de paso a la caravana de {fac} (+85 denares, -5 Relación)."
            self.anotar_registro(f"Cobras peaje a caravana de {fac} (+85 den).")
        elif act == "ASALTAR":
            d["denares"] += 380; rels[fac] -= 20; d["honor"] = d.get("honor", 0) - 4
            self.mensaje = f"¡Saqueas la caravana de {fac}! (+380 denares, -20 Relación, -4 Honor)."
            self.anotar_registro(f"Asaltas caravana de {fac} (+380 den).")
        elif act == "SALUDAR":
            rels[fac] += 3; d["renombre"] += 5
            self.mensaje = f"Intercambias saludos caballerescos con {enc.get('lord', 'el Señor')} (+3 Relación, +5 Fama)."
            self.anotar_registro(f"Saludas a {enc.get('lord', 'un Lord')} en el camino.")
        elif act == "ATACAR_LORD":
            rels[fac] -= 25
            ene = {"nombre": f"Hueste de {enc.get('lord', 'Lord Vasallo')}", "inf": 12, "arq": 7, "cab": 5, "oro": 650, "renombre": 45, "exp": 200}
            self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": 24}
            self.juego.iniciar_batalla(ene)
            self.mensaje = f"¡Cargas contra {ene['nombre']}!"
            self.anotar_registro(f"Atacas a {ene['nombre']}.")
        elif act == "RECLUTAR_CAZA":
            if d["denares"] >= 120 and self.juego.total_tropas() + 2 <= self.juego.limite_tropas():
                d["denares"] -= 120
                r = d.setdefault("roster", {})
                r["Cazarrecompensas"] = r.get("Cazarrecompensas", 0) + 2
                self.recalcular_tropas_desde_roster()
                self.mensaje = "¡2 Cazarrecompensas se unen a tu caballería!"
                self.anotar_registro("Reclutas 2 Cazarrecompensas en el camino.")
            else:
                self.mensaje = "Sin denares o espacio suficiente en tu grupo."
        else:
            self.mensaje = "Continúas tu marcha sin contratiempos."
        self.dibujar()

    def reclutar_1(self):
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

    def seleccionar_mejora(self, unidad):
        self.unidad_mejorar = unidad
        self.dibujar()

    def confirmar_ascenso(self, origen, destino, cantidad=1):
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
            self.anotar_registro(f"Asciendes {origen} x{n} -> {destino}.")
        else:
            self.mensaje = f"Necesitas {costo} denares y {exp_req} EXP."
        self.dibujar()

    def reclutar_prisioneros(self):
        d = self.juego.datos
        cant = d.get("prisioneros", 0)
        espacio = self.juego.limite_tropas() - self.juego.total_tropas()
        reclutables = min(cant, espacio)
        if reclutables > 0:
            d["prisioneros"] -= reclutables
            d["moral"] = max(10, d["moral"] - 5)
            r = d.setdefault("roster", {})
            r["Espadachín Mercenario"] = r.get("Espadachín Mercenario", 0) + reclutables
            self.recalcular_tropas_desde_roster()
            self.mensaje = f"Convences a {reclutables} prisioneros para unirse a tus filas (-5 Moral)."
            self.anotar_registro(f"Reclutas {reclutables} prisioneros.")
        else:
            self.mensaje = "No tienes espacio en tu grupo para reclutar prisioneros."
        self.dibujar()

    def enviar_companero_derecho(self):
        d = self.juego.datos
        if d["companeros"] and d["denares"] >= 100:
            d["denares"] -= 100
            comp = d["companeros"][0]
            d["derecho_gobernar"] = min(100, d.get("derecho_gobernar", 0) + 5)
            self.mensaje = f"{comp} difunde tu nombre por Calradia (+5 Derecho a Gobernar -> {d['derecho_gobernar']}/100)."
            self.anotar_registro(f"Envías a {comp} a ganar Derecho a Gobernar (+5).")
        else:
            self.mensaje = "Necesitas un compañero y 100 denares para el viaje."
        self.dibujar()

    def comprar_equipo(self, item, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio
            if not isinstance(d.get("mochila_equipo"), dict): d["mochila_equipo"] = {}
            d["mochila_equipo"][item] = d["mochila_equipo"].get(item, 0) + 1
            self.mensaje = f"Compras {item} por {precio} denares (guardado en Mochila)."
            self.anotar_registro(f"Compras {item} en el Armero ({precio} den).")
        else:
            self.mensaje = f"Necesitas {precio} denares."
        self.dibujar()

    def vender_equipo(self, item, valor):
        d = self.juego.datos
        moch = d.setdefault("mochila_equipo", {})
        if moch.get(item, 0) > 0:
            moch[item] -= 1
            if moch[item] <= 0: del moch[item]
            d["denares"] += valor
            self.mensaje = f"Vendes {item} al Armero por +{valor} denares."
            self.anotar_registro(f"Vendes {item} (+{valor} den).")
        self.dibujar()

    def equipar_desde_mochila(self, item):
        d = self.juego.datos
        moch = d.setdefault("mochila_equipo", {})
        info = EQUIPO_CATALOGO.get(item)
        if info and moch.get(item, 0) > 0:
            slot = info["slot"]
            eq_h = d.setdefault("equipo_heroe", {})
            anterior = eq_h.get(slot)
            moch[item] -= 1
            if moch[item] <= 0: del moch[item]
            if anterior:
                moch[anterior] = moch.get(anterior, 0) + 1
            eq_h[slot] = item
            self.mensaje = f"¡Equipas {item} en {slot.upper()} (+{info['bono']} Combate)!"
            self.anotar_registro(f"Equipas {item} ({slot}).")
        self.dibujar()
    def elegir_estandarte(self, ban):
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

    def duelo_singular_noble(self):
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

    def saquear_aldea(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        rels = self._asegurar_relaciones()
        d["denares"] += 260; d["comida"] += 12; d["honor"] = d.get("honor", 0) - 6
        rels[lug["faccion"]] -= 15
        self.mensaje = f"¡Saqueas {lug['aldea']}! +260 denares, +12 comida, -6 Honor y -15 relación con {lug['faccion']}."
        self.anotar_registro(f"Saqueas {lug['aldea']} (+260 den, -6 Honor).")
        self.dibujar()

    def comida(self):
        d = self.juego.datos
        if d["denares"] >= 20:
            d["denares"] -= 20; d["comida"] += 15; self.mensaje = "Compras +15 raciones de comida."
            self.anotar_registro("Compras +15 raciones de comida.")
        else: self.mensaje = "Sin denares."
        self.dibujar()

    def comprar_prod(self, prod, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio; d["inventario"][prod] = d["inventario"].get(prod, 0) + 1
            if "comida" in prod.lower() or "pan" in prod.lower() or "carne" in prod.lower():
                d["comida"] += 3
            self.mensaje = f"Compras {prod} por {precio} denares."
            self.anotar_registro(f"Compras {prod} ({precio} den).")
        else: self.mensaje = "Sin denares."
        self.dibujar()

    def vender_prod(self, prod, precio):
        d = self.juego.datos
        if d["inventario"].get(prod, 0) > 0:
            d["inventario"][prod] -= 1; d["denares"] += precio
            self.mensaje = f"Vendes {prod} por +{precio} denares."
            self.anotar_registro(f"Vendes {prod} (+{precio} den).")
        self.dibujar()

    def dormir_posada(self):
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
        d.setdefault("ultimo_festin", {})[lug["ciudad"]] = d["dia"]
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

    def iniciar_dev(self):
        self.juego = MundoWarband()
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

    def cazar_recompensa(self):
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

    def ronda_taberna(self):
        d = self.juego.datos
        if d["denares"] >= 25:
            d["denares"] -= 25; d["moral"] = min(100, d["moral"] + 12)
            self.mensaje = "Invitas a una ronda en la taberna (+12 Moral)."
            self.anotar_registro("Invitas a una ronda en la taberna (+12 Moral).")
        else: self.mensaje = "Necesitas 25 denares."
        self.dibujar()

    def rumores_tabernero(self):
        lug = self.juego.lugar_actual()
        rumores = [
            f"Dicen que en {lug['ciudad']} pagan bien por sedas y especias.",
            "Las patrullas de bandidos se han vuelto más audaces en los caminos.",
            "Los talleres de tintorería y herrería dan renta segura cada semana.",
            "Mayo anda buscando un buen capitán para repartir hachazos en Calradia."
        ]
        self.mensaje = "Tabernero: " + random.choice(rumores)
        self.dibujar()
    def vender_prisioneros(self):
        d = self.juego.datos; p = d.get("prisioneros", 0)
        if p > 0:
            gan = p * 55; d["prisioneros"] = 0; d["denares"] += gan
            self.mensaje = f"Vendes {p} prisioneros al intermediario por +{gan} denares."
            self.anotar_registro(f"Vendes {p} prisioneros (+{gan} den).")
        else: self.mensaje = "No tienes prisioneros que vender."
        self.dibujar()

    def contratar_mercenarios(self, nom, cant, costo):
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

    def contratar_comp(self, comp):
        d = self.juego.datos
        if comp["nombre"] in d["companeros"]:
            self.mensaje = f"{comp['nombre']} ya está en tu grupo."; self.dibujar(); return
        if d["denares"] >= comp["costo"]:
            d["denares"] -= comp["costo"]; d["companeros"].append(comp["nombre"])
            d.setdefault("equipo_companeros", {})[comp["nombre"]] = 0
            if comp["nombre"] == "Mayo":
                self.mensaje = "¡Mayo se une a ti! '¡Vamos allá, Titi! Que hoy se reparten hachazos por Calradia.'"
            else:
                self.mensaje = f"{comp['nombre']} ({comp['rol']}) se une a tu grupo."
            self.anotar_registro(f"Reclutas a {comp['nombre']}.")
        else: self.mensaje = f"Necesitas {comp['costo']} denares."
        self.dibujar()

    def comprar_libro(self, nom, skill, precio):
        d = self.juego.datos
        if d["denares"] >= precio:
            d["denares"] -= precio; d.setdefault("libros_leidos", []).append(nom)
            d["skills"][skill] = d["skills"].get(skill, 0) + 1
            self.mensaje = f"Lees '{nom}' (+1 {skill.capitalize()})."
            self.anotar_registro(f"Lees '{nom}' (+1 {skill}).")
        else: self.mensaje = "Sin denares."
        self.dibujar()

    def hablar_viajero(self):
        d = self.juego.datos
        if d["denares"] >= 30:
            d["denares"] -= 30
            libres = [c["nombre"] for c in COMPANEROS_DB if c["nombre"] not in d["companeros"]]
            pista = random.choice(libres) if libres else "todos los grandes héroes"
            self.mensaje = f"Viajero: 'Vi a {pista} rondando las tabernas de Calradia'."
        else: self.mensaje = "Necesitas 30 denares."
        self.dibujar()

    def hablar_trovador(self):
        d = self.juego.datos
        if d["denares"] >= 60:
            d["denares"] -= 60; d["poemas"] = d.get("poemas", 0) + 1
            self.mensaje = "Aprendes un poema de cortejo del Trovador."
        else: self.mensaje = "Necesitas 60 denares."
        self.dibujar()

    def mision_aldeano_taberna(self):
        d = self.juego.datos; d["honor"] = d.get("honor", 0) + 3; d["renombre"] += 10; d["denares"] += 120
        self.mensaje = "¡Liberas la aldea de bandidos! +3 Honor, +10 Fama y +120 denares."
        self.anotar_registro("Liberas una aldea de bandidos (+3 Honor).")
        self.dibujar()

    def iniciar_rebelion(self, pret):
        d = self.juego.datos; d["rango_politico"] = f"Campeón de {pret}"; d["renombre"] += 25
        self.mensaje = f"¡Alzas tu estandarte por {pret}! Comienza la rebelión en Calradia."
        self.anotar_registro(f"Inicias rebelión por {pret}.")
        self.dibujar()

    def hablar_lord(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        rels = self._asegurar_relaciones(); fac = lug["faccion"]
        lord = LORES_POR_CIUDAD.get(lug["ciudad"], "El Señor")
        m = generar_mision_lord(lug["ciudad"], lord)
        d["denares"] += m["recompensa"]; rels[fac] += 5; d["renombre"] += 8
        self.mensaje = f"{lord}: '{m['desc']}'. Cumplido: +{m['recompensa']} denares y +5 relación."
        self.anotar_registro(f"Misión de {lord} completada (+{m['recompensa']} den).")
        self.dibujar()

    def campana_mariscal(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        evs = self._avanzar_dia_completo()
        d["renombre"] += 18; d["denares"] += 220
        self.mensaje = f"Marchas en la Campaña del Mariscal de {lug['faccion']} (+18 Fama, +220 den). " + " ".join(evs)
        self.anotar_registro(f"Campaña del Mariscal de {lug['faccion']}.")
        self.dibujar()

    def rescatar_lord_mazmorra(self, soborno, preso_nom="el Lord"):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        ult_res = d.setdefault("ultimo_rescate_maz", {}).get(lug["ciudad"], -99)
        if d["dia"] - ult_res < 10:
            self.mensaje = "Ya no quedan nobles cautivos en esta mazmorra."; self.dibujar(); return
        rels = self._asegurar_relaciones(); fac = lug["faccion"]
        if soborno:
            if d["denares"] < 200:
                self.mensaje = "Necesitas 200 denares para sobornar al carcelero."; self.dibujar(); return
            d["denares"] -= 200
        else:
            d["honor"] = d.get("honor", 0) + 5
        d.setdefault("ultimo_rescate_maz", {})[lug["ciudad"]] = d["dia"]
        rels[fac] += 15; d["renombre"] += 12
        self.mensaje = f"¡Rescatas a {preso_nom} de las mazmorras de {lug['ciudad']}! (+15 relación con {fac}, +12 Fama)."
        self.anotar_registro(f"Rescatas a {preso_nom} en {lug['ciudad']}.")
        self.dibujar()
    def cortejar_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        rels_d = d.setdefault("relaciones_damas", {})
        rels_d[dama] = min(100, rels_d.get(dama, 0) + 5)
        d.setdefault("ultima_visita_dama", {})[dama] = d["dia"]
        self.mensaje = f"Conversas con {dama} en la corte (+5 Afecto -> {rels_d[dama]}/100)."
        self.anotar_registro(f"Cortejas a {dama} (+5 Afecto).")
        self.dibujar()

    def recitar_poema_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        if d.get("poemas", 0) > 0:
            d["poemas"] -= 1
            rels_d = d.setdefault("relaciones_damas", {})
            rels_d[dama] = min(100, rels_d.get(dama, 0) + 10)
            self.mensaje = f"Recitas un poema a {dama} (+10 Afecto -> {rels_d[dama]})."
            self.anotar_registro(f"Recitas poema a {dama}.")
        self.dibujar()

    def dedicar_torneo_dama(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        d["torneo_ganado"] = False
        rels_d = d.setdefault("relaciones_damas", {})
        rels_d[dama] = min(100, rels_d.get(dama, 0) + 15)
        self.mensaje = f"Dedicas tu victoria del torneo a {dama} (+15 Afecto -> {rels_d[dama]})."
        self.anotar_registro(f"Dedicas torneo a {dama}.")
        self.dibujar()

    def celebrar_boda(self, dama):
        d = self.juego.datos
        d["conyuge"] = dama
        d["derecho_gobernar"] = min(100, d.get("derecho_gobernar", 0) + 15)
        d["renombre"] += 30
        self.subvista = "BODA"
        self.mensaje = f"¡Te desposas con {dama} en una Boda Real!"
        self.anotar_registro(f"Boda Real con {dama} (+15 Derecho Gobernar).")
        self.dibujar()

    def organizar_banquete(self):
        d = self.juego.datos
        if d["denares"] >= 300:
            d["denares"] -= 300
            rels = self._asegurar_relaciones()
            for k in rels: rels[k] += 4
            d["renombre"] += 15
            self.mensaje = "Organizas un banquete espléndido (+4 relación con los 6 Reinos, +15 Fama)."
            self.anotar_registro("Organizas un banquete real.")
        else: self.mensaje = "Necesitas 300 denares para el banquete."
        self.dibujar()

    def iniciar_torneo(self, apuesta):
        d = self.juego.datos
        if d["denares"] < apuesta:
            self.mensaje = "No tienes suficientes denares para esa apuesta."; self.dibujar(); return
        d["denares"] -= apuesta
        self.torneo_apuesta = apuesta * 2
        self.torneo_ronda = 1
        self.mensaje = f"¡Comienza el Torneo! Ronda 1/3. Apuesta en juego: {self.torneo_apuesta} denares."
        self.dibujar()

    def luchar_ronda_torneo(self, estilo):
        d = self.juego.datos
        prob = 0.72 + (d["stats"]["fuerza"] + d["stats"]["agilidad"]) * 0.015 + (0.06 if estilo == "DEFENSIVO" else 0.0)
        if random.random() < prob:
            if self.torneo_ronda < 3:
                self.torneo_ronda += 1
                self.mensaje = f"¡Superas la ronda! Pasas a la Ronda {self.torneo_ronda}/3."
            else:
                premio = self.torneo_apuesta + 350
                d["denares"] += premio; d["renombre"] += 25; d["torneo_ganado"] = True
                self.torneo_ronda = 0; self.torneo_apuesta = 0
                self.mensaje = f"¡CAMPEÓN DEL TORNEO! Ganas {premio} denares y +25 Fama."
                self.anotar_registro(f"Ganas el Torneo Real (+{premio} den).")
        else:
            self.torneo_ronda = 0; self.torneo_apuesta = 0
            self.mensaje = "Caes eliminado en la arena. ¡Inténtalo en el próximo torneo!"
            self.anotar_registro("Eliminado en el Torneo de la Arena.")
        self.dibujar()
    def abrir_empresa(self, nombre_emp):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        emp = d.setdefault("empresas", {})
        if lug["ciudad"] in emp:
            self.mensaje = "Ya tienes una empresa en esta ciudad."; self.dibujar(); return
        if d["denares"] >= 1500:
            d["denares"] -= 1500; emp[lug["ciudad"]] = nombre_emp
            self.mensaje = f"Abres {nombre_emp} en {lug['ciudad']} (+180 denares/semana)."
            self.anotar_registro(f"Abres {nombre_emp} en {lug['ciudad']}.")
        else: self.mensaje = "Necesitas 1.500 denares para abrir un taller."
        self.dibujar()

    def vender_empresa(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        emp = d.setdefault("empresas", {})
        if lug["ciudad"] in emp:
            nom = emp.pop(lug["ciudad"]); d["denares"] += 750
            self.mensaje = f"Vendes {nom} por +750 denares."
            self.anotar_registro(f"Vendes {nom} (+750 den).")
        self.dibujar()

    def nombrar_ministro(self):
        d = self.juego.datos
        if d["companeros"]:
            d["ministro"] = d["companeros"][0]
            self.mensaje = f"{d['ministro']} asume como Ministro de tu Reino."
            self.anotar_registro(f"Nombras Ministro a {d['ministro']}.")
        self.dibujar()

    def reforzar_guarnicion_feudo(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        if self.juego.total_tropas() >= 5:
            r = d.setdefault("roster", {})
            for k in list(r.keys()):
                quitar = min(r[k], 5)
                r[k] -= quitar
                if r[k] <= 0: del r[k]
                break
            lug["guarnicion"] = lug.get("guarnicion", 10) + 5
            self.sincronizar_roster()
            self.mensaje = f"Dejas +5 soldados de guarnición en {lug['ciudad']}."
            self.anotar_registro(f"Refuerzas guarnición de {lug['ciudad']} (+5).")
        else: self.mensaje = "Necesitas al menos 5 soldados en tu ejército."
        self.dibujar()

    def enviar_emisario(self):
        d = self.juego.datos
        if d["denares"] >= 250:
            d["denares"] -= 250; d["derecho_gobernar"] = min(100, d.get("derecho_gobernar", 0) + 10)
            self.mensaje = f"Tu emisario negocia en las cortes (+10 Derecho a Gobernar -> {d['derecho_gobernar']}/100)."
            self.anotar_registro("Envías emisario (+10 Derecho a Gobernar).")
        else: self.mensaje = "Necesitas 250 denares."
        self.dibujar()

    def fundar_reino_propio(self):
        d = self.juego.datos
        d["rango_politico"] = "Rey Independiente"
        d["nombre_reino"] = f"Reino de {d['nombre']}"
        d["derecho_gobernar"] = min(100, d.get("derecho_gobernar", 0) + 20)
        self.mensaje = f"¡Has fundado el {d['nombre_reino']}! Ahora eres un soberano de Calradia."
        self.anotar_registro(f"Fundas el {d['nombre_reino']}.")
        self.dibujar()

    def interaccion_companero(self, comp):
        d = self.juego.datos
        nv = d.setdefault("equipo_companeros", {}).get(comp, 0)
        historia = HISTORIAS_COMPANEROS.get(comp, "Un veterano curtido en los caminos de Calradia.")
        costo = (nv + 1) * 250
        if d["denares"] >= costo and nv < len(NIVELES_EQUIPO) - 1:
            d["denares"] -= costo; d["equipo_companeros"][comp] = nv + 1
            self.mensaje = f"{comp}: '{historia}'\nMejoras su equipo a {NIVELES_EQUIPO[nv + 1]} (-{costo} den)."
            self.anotar_registro(f"Mejoras equipo de {comp} a {NIVELES_EQUIPO[nv + 1]}.")
        else:
            self.mensaje = f"{comp}: '{historia}'\nEquipo actual: {NIVELES_EQUIPO[min(nv, len(NIVELES_EQUIPO)-1)]}."
        self.dibujar()

    def subir_atr(self, atr):
        d = self.juego.datos
        if d.get("puntos_stat", 0) > 0:
            d["stats"][atr] += 1; d["puntos_stat"] -= 1
            self.mensaje = f"+1 en {atr.capitalize()}."
            self.anotar_registro(f"Sube +1 {atr.capitalize()}.")
        self.dibujar()

    def jurar_vasallaje(self):
        d, fac = self.juego.datos, self.juego.lugar_actual()["faccion"]
        d["rango_politico"] = f"Vasallo de {fac}"; d["renombre"] += 20
        self.mensaje = f"¡Has jurado vasallaje al {fac}!"
        self.anotar_registro(f"Juras vasallaje al {fac}.")
        self.dibujar()

    def asediar(self):
        lug = self.juego.lugar_actual()
        if self.juego.total_tropas() < 25:
            self.mensaje = "Necesitas al menos 25 soldados para iniciar un asedio."; self.dibujar(); return
        self.subvista = "ASEDIO_PREP"
        self.mensaje = f"Sitias {lug['ciudad']}. Elige cómo asaltar sus murallas."
        self.dibujar()

    def ejecutar_asedio(self, metodo):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        ing = self.juego.skill_efectiva("ingenieria")
        bajas_extra = 0
        if metodo == "TORRE":
            if d["denares"] < 150:
                self.mensaje = "Necesitas 150 denares para construir la Torre de Asedio."; self.dibujar(); return
            d["denares"] -= 150
            bajas_extra = -max(1, ing)
        elif metodo == "HAMBRE":
            if d["comida"] < 15:
                self.mensaje = "Necesitas al menos 15 raciones de comida para mantener el cerco."; self.dibujar(); return
            d["comida"] -= 15
            lug["guarnicion"] = max(4, lug.get("guarnicion", 12) // 2)
        evs = self._avanzar_dia_completo()
        ene = {"nombre": f"Guarnición de {lug['ciudad']}", "inf": max(6, lug.get("guarnicion", 12) + bajas_extra), "arq": 5, "cab": 0, "oro": 900, "renombre": 60, "exp": 260}
        lug["dueno_jugador"] = True; lug["faccion"] = (d.get("nombre_reino") or "Reino de Calradia"); lug["guarnicion"] = 14
        self.batalla_info = {"nombre": ene["nombre"], "ini_propios": self.juego.total_tropas(), "ini_enemigos": ene["inf"] + ene["arq"]}
        self.juego.iniciar_batalla(ene)
        self.subvista = "PRINCIPAL"
        self.mensaje = f"¡Asalto ({metodo}) sobre {lug['ciudad']}! " + " ".join(evs)
        self.anotar_registro(f"Asedias {lug['ciudad']} ({metodo}).")
        self.dibujar()

if __name__ == "__main__":
    WarbandApp().run()

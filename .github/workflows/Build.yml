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
from kivy.clock import Clock

Window.clearcolor = (0.07, 0.055, 0.04, 1)

from datos_calradia import CREACION_PADRE, CREACION_INFANCIA, CREACION_JUVENTUD, CREACION_MOTIVO, FACCIONES, PRECIOS_BASE, COMPANEROS_DB
from motor_warband import MundoWarband, ENEMIGOS_BASE
from notificaciones import programar_notificacion_diaria_19h
from escenas_kivy import EscudoPortada, EscenaJuego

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
    ("CIUDAD DE CALRADIA", "CIUDAD", "1. EL CONTINENTE DE CALRADIA Y LOS VIAJES\nCalradia está dividida en 6 Reinos rivales y 22 Ciudades, cada una con su propia aldea asociada.\n\n• VIAJAR: Pulsa 'VIAJAR' en cualquier ciudad para elegir primero el Reino y luego la Ciudad o Aldea exacta adónde marchar.\n• LOGÍSTICA: Cada día de marcha consume comida de tu inventario.\n• SALARIOS: Cada 7 días pagarás el sueldo semanal a tus soldados y compañeros."),
    ("MERCADO Y COMERCIO", "CIUDAD", "2. COMERCIO Y EMPRESAS PRODUCTIVAS\n• En cada ciudad hay un producto barato y otro caro. Compra barato y vende caro en otras regiones.\n• Cuando reúnas 1.500 denares puedes abrir una empresa productiva en cada ciudad para cobrar rentas semanales."),
    ("CAMPO DE BATALLA", "BATALLA", "3. TÁCTICA EN EL CAMPO DE BATALLA\n• MURO DE ESCUDOS: Resiste flechas y frena cargas de caballería.\n• DESCARGA DE ARQUEROS: Diezma a la infantería antes del choque.\n• CARGA DE CABALLERÍA: Arrolla a los arqueros enemigos.\n• FLANQUEO COMANDANTE: Usa tu Fuerza y Táctica para golpear por el flanco."),
    ("TABERNA DE CALRADIA", "TABERNA", "4. TABERNAS Y LOS 16 COMPAÑEROS ESPECIALES\nEn las tabernas encontrarás personajes únicos:\n• COMPAÑEROS HÉROES: Existen 16 compañeros con nombres propios (Firentis, Jeremus, Ymira, Artimenner, etc.). Aportan habilidades clave al grupo.\n• INTERACCIÓN Y RIVALIDADES: Toca el nombre de un compañero en EJÉRCITO para hablar o mejorar su equipo."),
    ("SALA DEL TRONO", "CASTILLO", "5. NOBLEZA, MISIONES Y CORTEJO\n• Entra en el Castillo para pedir misiones a los Reyes y Lores y subir tu relación con ellos.\n• Visita a las Damas de la corte para ganar afecto y dedicarles tus victorias en torneos."),
    ("ALDEA DE CALRADIA", "ALDEA", "6. ALDEAS, RECLUTAMIENTO Y SAQUEOS\n• En las aldeas puedes reclutar voluntarios a 10 denares por unidad.\n• También puedes saquear y quemar aldeas enemigas para obtener botín rápido a cambio de perder honor."),
    ("ASEDIO Y CONQUISTA DE FORTALEZA", "ASEDIO", "7. ASEDIOS, VASALLAJE Y TU PROPIO REINO\nConquista Calradia entera a tu manera:\n• VASALLAJE O REBELIÓN: Jura lealtad a un Rey para recibir feudos, o apoya a un Pretendiente en las tabernas para iniciar una guerra civil."),
    ("~ ¡BUENA SUERTE EN CALRADIA! ~", "MANUAL_FINAL", "8. PALABRAS DEL CREADOR\nGracias por jugar a mi proyecto.\n\nEstá creado por una sola persona. No quiero que me invites a un café; simplemente disfrútalo.")
]
class WarbandApp(App):
    def build(self):
        self.title = "Calradia"
        self.juego = MundoWarband()
        os.makedirs(self.user_data_dir, exist_ok=True)
        self.juego.archivo_guardado = os.path.join(self.user_data_dir, "partida_calradia.json")
        self.pestana = "MUNDO"
        self.subvista = "PRINCIPAL"
        self.reino_viaje = None
        self.escena_actual = "CIUDAD"
        self.pagina_manual = 0
        self.mensaje = "Bienvenido a Calradia."
        self.raiz = BoxLayout(orientation="vertical")
        self.mostrar_inicio()
        return self.raiz

    def lbl(self, texto, color=(0.91, 0.86, 0.77, 1), sp=14, bold=False, halign="left"):
        l = Label(text=texto, color=color, font_size=f"{sp}sp", bold=bold, halign=halign, valign="middle", size_hint_y=None)
        l.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 20, None)))
        l.bind(texture_size=lambda inst, ts: setattr(inst, "height", ts[1] + 14))
        return l

    def btn(self, texto, bg, cmd, alto=46):
        b = Button(text=f">  {texto}", background_normal="", background_color=bg, color=(0.95, 0.90, 0.67, 1),
                   font_size="13sp", bold=True, halign="left", valign="middle", size_hint_y=None, height=f"{alto}dp")
        b.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 22, None)))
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
        zona_botones = BoxLayout(orientation="vertical", spacing=8, size_hint_y=None, height="112dp")
        box.add_widget(zona_botones)
        box.add_widget(self.lbl("Creado por Roberwan", (0.91, 0.86, 0.77, 1), 15, True, "center"))
        box.add_widget(self.lbl("Obra creada por un aficionado sin ánimo de lucro.\nEsta es una adaptación de rol en texto inspirada en el universo original, por lo que sus mecánicas y eventos pueden diferir de la entrega oficial.", (0.58, 0.53, 0.46, 1), 10, False, "center"))
        cont.add_widget(box)
        self.raiz.add_widget(cont)

        def listo(*a):
            lbl_estado.text = "¡Calradia está lista!"
            b1 = Button(text="ADELANTE", background_normal="", background_color=(0.14, 0.25, 0.14, 1), color=(0.95, 0.90, 0.67, 1), font_size="15sp", bold=True)
            b1.bind(on_release=lambda *x: self.animar_puertas(cont))
            b2 = Button(text="CÓMO JUGAR", background_normal="", background_color=(0.10, 0.20, 0.32, 1), color=(0.95, 0.90, 0.67, 1), font_size="15sp", bold=True)
            b2.bind(on_release=lambda *x: self.abrir_manual(0))
            zona_botones.add_widget(b1); zona_botones.add_widget(b2)
        Clock.schedule_once(listo, 0.7)

    def animar_puertas(self, cont):
        izq = Button(text="", background_normal="", background_color=(0.12, 0.08, 0.05, 1), size_hint=(0.5, 1), pos_hint={"x": -0.5, "y": 0})
        der = Button(text="", background_normal="", background_color=(0.12, 0.08, 0.05, 1), size_hint=(0.5, 1), pos_hint={"x": 1.0, "y": 0})
        cont.add_widget(izq); cont.add_widget(der)
        Animation(pos_hint={"x": 0, "y": 0}, duration=0.35).start(izq)
        c_der = Animation(pos_hint={"x": 0.5, "y": 0}, duration=0.35)
        def abrir(*a):
            Animation(pos_hint={"x": -0.52, "y": 0}, duration=0.5).start(izq)
            a_der = Animation(pos_hint={"x": 1.02, "y": 0}, duration=0.5)
            a_der.bind(on_complete=lambda *x: self.entrar_juego())
            a_der.start(der)
        c_der.bind(on_complete=abrir)
        c_der.start(der)
    def abrir_manual(self, pag):
        self.pagina_manual = max(0, min(len(PAGINAS_MANUAL) - 1, pag))
        self.raiz.clear_widgets()
        tit_esc, tipo_esc, cuerpo = PAGINAS_MANUAL[self.pagina_manual]
        self.raiz.add_widget(self.lbl(f"~ MANUAL DE CALRADIA ({self.pagina_manual + 1}/{len(PAGINAS_MANUAL)}) ~", (0.79, 0.63, 0.31, 1), 14, True, "center"))
        self.raiz.add_widget(self.lbl(tit_esc, (0.79, 0.63, 0.31, 1), 16, True, "center"))

        esc = EscenaJuego(size_hint_y=None, height="125dp")
        esc.actualizar(tipo_esc, tit_esc)
        self.raiz.add_widget(esc)

        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=14, spacing=8, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(cuerpo, (0.91, 0.86, 0.77, 1), 14))
        sc.add_widget(c)
        self.raiz.add_widget(sc)

        barra = BoxLayout(size_hint_y=None, height="48dp", spacing=4, padding=(6, 4))
        b_atr = Button(text="ATRÁS", background_normal="", background_color=(0.18, 0.16, 0.14, 1), color=(0.91, 0.86, 0.77, 1), bold=True)
        b_atr.bind(on_release=lambda *a: self.abrir_manual(self.pagina_manual - 1))
        es_ultima = (self.pagina_manual == len(PAGINAS_MANUAL) - 1)
        b_sig = Button(text="CONTINUAR" if es_ultima else "SIGUIENTE", background_normal="", background_color=(0.14, 0.25, 0.14, 1) if es_ultima else (0.10, 0.20, 0.32, 1), color=(0.95, 0.90, 0.67, 1), bold=True)
        b_sig.bind(on_release=lambda *a: self.mostrar_inicio() if es_ultima else self.abrir_manual(self.pagina_manual + 1))
        b_sal = Button(text="SALIR", background_normal="", background_color=(0.36, 0.10, 0.10, 1), color=(0.95, 0.90, 0.67, 1), bold=True)
        b_sal.bind(on_release=lambda *a: self.mostrar_inicio())
        barra.add_widget(b_atr); barra.add_widget(b_sig); barra.add_widget(b_sal)
        self.raiz.add_widget(barra)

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
        c.add_widget(self.lbl("CREACIÓN DE PERSONAJE (WARBAND)\nDefine tu pasado antes de llegar a Calradia:", (0.79, 0.63, 0.31, 1), 16, True))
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
        c.add_widget(self.btn("COMENZAR AVENTURA", (0.14, 0.25, 0.14, 1), ok, 54))
        sc.add_widget(c)
        self.raiz.add_widget(sc)
    def dibujar(self):
        self.raiz.clear_widgets()
        d, lug = self.juego.datos, self.juego.lugar_actual()
        sitio = lug["aldea"] if d.get("en_aldea") else lug["ciudad"]
        top = self.lbl(f"DÍA {d['dia']} | {sitio} | {d['denares']} DEN\nTropas:{self.juego.total_tropas()}/{self.juego.limite_tropas()} Comida:{d['comida']} Moral:{d['moral']}% Fama:{d['renombre']}", (0.79, 0.63, 0.31, 1), 12, True)
        self.raiz.add_widget(top)

        if d.get("batalla"):
            t_esc, tit_esc = ("ASEDIO" if d["batalla"].get("es_asedio") else "BATALLA"), f"BATALLA: {d['batalla']['terreno']['nombre'].upper()}"
        elif self.subvista == "CASTILLO":
            t_esc, tit_esc = "CASTILLO", f"SALA DEL TRONO - {lug['ciudad'].upper()}"
        elif self.subvista == "TABERNA":
            t_esc, tit_esc = "TABERNA", f"TABERNA DE {lug['ciudad'].upper()}"
        elif d.get("en_aldea"):
            t_esc, tit_esc = "ALDEA", f"ALDEA DE {lug['aldea'].upper()}"
        else:
            t_esc, tit_esc = "CIUDAD", f"CIUDAD DE {lug['ciudad'].upper()}"

        self.raiz.add_widget(self.lbl(tit_esc, (0.79, 0.63, 0.31, 1), 14, True))
        esc = EscenaJuego(size_hint_y=None, height="115dp")
        esc.actualizar(t_esc, tit_esc)
        self.raiz.add_widget(esc)

        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=10, spacing=5, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(self.mensaje, sp=13))

        if d.get("batalla"):
            b = d["batalla"]; ene = b["enemigo"]; t = d["tropas"]
            c.add_widget(self.lbl(f"¡BATALLA vs {ene['nombre']}!\nTerreno: {b['terreno']['nombre']}\nEnemigos: Inf:{ene['inf']} Arq:{ene['arq']} Cab:{ene['cab']}\nTus Tropas: Rec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}", (0.92, 0.38, 0.38, 1), 13, True))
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
                        c.add_widget(self.btn(f"Marcha a {ciu['ciudad']} (Aldea: {ciu['aldea']})", (0.14, 0.25, 0.14, 1), lambda i=idx: self.viajar_a(i), 44))
            elif self.subvista == "CASTILLO":
                lord = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Gobernador"))
                dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
                rel_d = d.setdefault("relaciones_damas", {}).get(dama, 0)
                c.add_widget(self.lbl(f"CASTILLO DE {lug['ciudad'].upper()}\nSeñor: {lord} ({lug['faccion']})", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn(f"PEDIR MISIÓN A {lord.upper()}", (0.17, 0.13, 0.09, 1), self.hablar_lord, 45))
                c.add_widget(self.btn(f"VISITAR A {dama.upper()} (Afecto: {rel_d})", (0.28, 0.18, 0.08, 1), self.cortejar_dama, 45))
                c.add_widget(self.btn("SALIR A LA CIUDAD", (0.28, 0.10, 0.10, 1), lambda: self.ir_subvista("PRINCIPAL"), 45))
            elif self.subvista == "TABERNA":
                c.add_widget(self.lbl(f"TABERNA DE {lug['ciudad'].upper()}\nHumo de pipa, jarras de cerveza y mercenarios buscando contrato.", (0.79, 0.63, 0.31, 1), 13))
                c.add_widget(self.btn(f"INTERMEDIARIO DE RESCATES (Vender {d.get('prisioneros', 0)} prisioneros)", (0.28, 0.20, 0.09, 1), self.vender_prisioneros, 44))
                c.add_widget(self.btn("INVITAR A RONDA DE CERVEZA (+12 Moral = 25 denares)", (0.14, 0.25, 0.14, 1), self.ronda_taberna, 44))
                for comp in COMPANEROS_DB:
                    if comp["nombre"] not in d["companeros"]:
                        txt_c = "Gratis" if comp["costo"] == 0 else f"{comp['costo']} denares"
                        c.add_widget(self.btn(f"CONTRATAR A {comp['nombre'].upper()} ({comp['rol']} | {txt_c})", (0.17, 0.13, 0.09, 1), lambda cp=comp: self.contratar_comp(cp), 44))
                pret = PRETENDIENTES.get(lug["faccion"]) if isinstance(PRETENDIENTES, dict) else None
                if pret:
                    c.add_widget(self.btn(f"HABLAR CON {pret.upper()} (Iniciar Rebelión)", (0.36, 0.10, 0.10, 1), lambda p=pret: self.iniciar_rebelion(p), 44))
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
                c.add_widget(self.lbl(f"ALDEA DE {lug['aldea'].upper()} ({lug['faccion']})\nEstado: Próspera", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("RECLUTAR VOLUNTARIOS (10 den/u)", (0.14, 0.25, 0.14, 1), self.reclutar_1, 45))
                c.add_widget(self.btn("SAQUEAR Y QUEMAR ALDEA", (0.36, 0.10, 0.10, 1), self.saquear_aldea, 45))
                c.add_widget(self.btn(f"VOLVER A {lug['ciudad'].upper()}", (0.17, 0.13, 0.09, 1), self.alternar_aldea, 45))
            else:
                lord_c = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Señor"))
                c.add_widget(self.lbl(f"CIUDAD DE {lug['ciudad'].upper()} ({lug['faccion']})\nSeñor: {lord_c} | Barato: {lug['barato']} | Caro: {lug['caro']}", (0.79, 0.63, 0.31, 1), 13, True))
                c.add_widget(self.btn("PATRULLAR ALREDEDORES", (0.36, 0.10, 0.10, 1), self.patrullar, 45))
                c.add_widget(self.btn("VIAJAR (ELEGIR REINO / CIUDAD / ALDEA)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("VIAJAR_REINO"), 45))
                c.add_widget(self.btn("ENTRAR AL CASTILLO (Lores / Misiones)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("CASTILLO"), 45))
                c.add_widget(self.btn(f"IR A ALDEA DE {lug['aldea'].upper()} (Reclutar / Saquear)", (0.14, 0.25, 0.14, 1), self.alternar_aldea, 45))
                c.add_widget(self.btn("ENTRAR A LA TABERNA (Héroes / Rescates / Ronda)", (0.17, 0.13, 0.09, 1), lambda: self.ir_subvista("TABERNA"), 45))
                c.add_widget(self.btn(f"MERCADO ({lug['barato']} / {lug['caro']})", (0.28, 0.20, 0.09, 1), lambda: self.ir_subvista("MERCADO"), 45))
                c.add_widget(self.btn("COMPRAR COMIDA (+15 = 20 denares)", (0.14, 0.25, 0.14, 1), self.comida, 45))
                c.add_widget(self.btn(f"ASEDIAR {lug['ciudad'].upper()} (Guarnición: {lug['guarnicion']})", (0.36, 0.10, 0.10, 1), self.asediar, 45))
        elif self.pestana == "EJERCITO":
            t = d["tropas"]
            c.add_widget(self.lbl(f"TROPA ({self.juego.total_tropas()}/{self.juego.limite_tropas()}) | EXP: {d.get('exp_tropas', 0)}/25\nRec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}\nPrisioneros: {d.get('prisioneros', 0)}", sp=13))
            c.add_widget(self.btn("ASCENDER RECLUTA (25 den + 25 EXP)", (0.14, 0.25, 0.14, 1), self.ascender, 45))
            c.add_widget(self.lbl(f"COMPAÑEROS EN TU COMPAÑÍA ({len(d['companeros'])}/16) - Toca para hablar:", (0.79, 0.63, 0.31, 1), 13, True))
            for comp in d["companeros"]:
                nv = d.setdefault("equipo_companeros", {}).get(comp, 0)
                c.add_widget(self.btn(f"HABLAR CON {comp.upper()} (Equipo Nv.{nv})", (0.17, 0.13, 0.09, 1), lambda x=comp: self.interaccion_companero(x), 45))
        elif self.pestana == "HEROE":
            st = d["stats"]; pts = d.get("puntos_stat", 0); hon = d.get("honor", 0)
            c.add_widget(self.lbl(f"{d['nombre'].upper()}\nRango: {d.get('rango_politico', 'Aventurero Libre')}\nNobleza: {'Noble' if d.get('es_noble') else 'Plebeyo'}\nRenombre: {d.get('renombre', 0)}\nHonor: {hon}\n\nATRIBUTOS (Puntos libres: {pts}):\n• Fuerza: {st['fuerza']}\n• Agilidad: {st['agilidad']}\n• Inteligencia: {st['inteligencia']}\n• Carisma: {st['carisma']}\n\nHABILIDADES:\n• Liderazgo: {self.juego.skill_efectiva('liderazgo')}\n• Táctica: {self.juego.skill_efectiva('tactica')}\n• Cirugía: {self.juego.skill_efectiva('cirugia')}\n• Ingeniería: {self.juego.skill_efectiva('ingenieria')}\n• Saqueo: {self.juego.skill_efectiva('saqueo')}\n• Comercio: {self.juego.skill_efectiva('comercio')}\n• Persuasión: {self.juego.skill_efectiva('persuasion')}\n• Rastreo: {self.juego.skill_efectiva('rastreo')}\n• Orientación: {self.juego.skill_efectiva('orientacion')}", sp=13))
            if pts > 0:
                for atr in ("fuerza", "agilidad", "inteligencia", "carisma"):
                    c.add_widget(self.btn(f"+1 {atr.upper()}", (0.14, 0.25, 0.14, 1), lambda a=atr: self.subir_atr(a), 44))
            if d.get("renombre", 0) >= 150 and d.get("rango_politico") == "Aventurero Libre":
                c.add_widget(self.btn(f"JURAR VASALLAJE ({lug['faccion']})", (0.14, 0.25, 0.14, 1), self.jurar_vasallaje, 45))
        elif self.pestana == "NOTAS":
            feudos = [ciu["ciudad"] for ciu in d["mundo"] if ciu.get("dueno_jugador")]
            saq = d.get("aldeas_saqueadas", [])
            rutas = "\n".join([f"• {ciu['ciudad']} ({ciu['faccion']}) -> Aldea de {ciu['aldea']}" for ciu in d["mundo"]])
            c.add_widget(self.lbl(f"RELACIONES CON LOS 6 REINOS:\n• Reino de Swadia: +0 (Neutral)\n• Reino de los Nords: +0 (Neutral)\n• Reino de Vaegir: +0 (Neutral)\n• Reino de Rhodok: +0 (Neutral)\n• Kanato Khergit: +0 (Neutral)\n• Sultanato Sarraní: +0 (Neutral)\n\nTUS FEUDOS:\n{', '.join(feudos) if feudos else 'Ninguno'}\n\nALDEAS SAQUEADAS:\n{', '.join(saq) if saq else 'Ninguna'}\n\nCALRADIA:\n{rutas}", sp=13))

        sc.add_widget(c)
        self.raiz.add_widget(sc)

        nav = BoxLayout(size_hint_y=None, height="46dp", spacing=2)
        for et, cl in [("MUNDO","MUNDO"), ("EJÉRCITO","EJERCITO"), ("HÉROE","HEROE"), ("NOTAS","NOTAS"), ("GUARDAR","GUARDAR")]:
            b = Button(text=et, background_normal="", background_color=(0.14, 0.25, 0.14, 1) if self.pestana==cl else (0.15, 0.11, 0.08, 1), color=(0.95, 0.90, 0.67, 1), font_size="11sp", bold=True)
            b.bind(on_release=lambda inst, k=cl: self.nav_click(k))
            nav.add_widget(b)
        self.raiz.add_widget(nav)
    def ir_subvista(self, sub):
        self.subvista = sub; self.dibujar()

    def elegir_reino_viaje(self, rk):
        self.reino_viaje = rk; self.subvista = "VIAJAR_CIUDAD"; self.dibujar()

    def nav_click(self, k):
        if k == "GUARDAR": self.juego.guardar(); self.mensaje = "Partida guardada correctamente."
        else: self.pestana = k; self.subvista = "PRINCIPAL"
        self.dibujar()

    def alternar_aldea(self):
        self.juego.datos["en_aldea"] = not self.juego.datos.get("en_aldea", False)
        self.mensaje = f"Entras en {'la aldea de ' + self.juego.lugar_actual()['aldea'] if self.juego.datos['en_aldea'] else self.juego.lugar_actual()['ciudad']}."
        self.dibujar()

    def orden_batalla(self, k):
        _, self.mensaje = self.juego.resolver_turno_batalla(k); self.dibujar()

    def patrullar(self):
        self.juego.avanzar_dia()
        tot = self.juego.total_tropas()
        if tot < 12:
            ene = {"nombre": "Saqueadores Solitarios", "inf": random.randint(3, 5), "arq": random.randint(0, 1), "cab": 0, "oro": 65, "renombre": 8, "exp": 35}
        else:
            pool = ENEMIGOS_BASE[:3] if tot < 24 else ENEMIGOS_BASE
            ene = random.choice(pool)
        self.juego.iniciar_batalla(ene)
        self.mensaje = f"¡Avistas a {ene['nombre']}!"
        self.dibujar()

    def viajar_a(self, idx):
        d = self.juego.datos; d["en_aldea"] = False; d["ciudad_id"] = idx
        self.subvista = "PRINCIPAL"
        evs = self.juego.avanzar_dia()
        self.mensaje = f"Llegas a {self.juego.lugar_actual()['ciudad']}. " + " ".join(evs)
        self.dibujar()

    def reclutar_1(self):
        d = self.juego.datos
        if d["denares"] >= 10 and self.juego.total_tropas() + 1 <= self.juego.limite_tropas():
            d["denares"] -= 10; d["tropas"]["reclutas"] += 1; self.mensaje = "Reclutas 1 voluntario de la aldea."
        else: self.mensaje = "Sin denares suficientes o límite alcanzado."
        self.dibujar()

    def saquear_aldea(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        botin = random.randint(250, 550)
        d["denares"] += botin
        d["honor"] = d.get("honor", 0) - 5
        d.setdefault("aldeas_saqueadas", [])
        if lug["aldea"] not in d["aldeas_saqueadas"]: d["aldeas_saqueadas"].append(lug["aldea"])
        self.mensaje = f"¡Saqueas y quemas {lug['aldea']}! Obtienes {botin} denares de botín (-5 Honor)."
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
        d = self.juego.datos; pago = d.get("prisioneros", 0) * 12
        d["denares"] += pago; d["prisioneros"] = 0; self.mensaje = f"Vendes tus prisioneros al rescatador por {pago} denares."
        self.dibujar()

    def ronda_taberna(self):
        d = self.juego.datos
        if d["denares"] >= 25:
            d["denares"] -= 25; d["moral"] = min(100, d["moral"] + 12)
            self.mensaje = "Invitas a una ronda de cerveza (+12 Moral de la compañía)."
        else: self.mensaje = "Necesitas 25 denares."
        self.dibujar()

    def contratar_comp(self, comp):
        d = self.juego.datos
        if d["denares"] >= comp["costo"]:
            d["denares"] -= comp["costo"]; d["companeros"].append(comp["nombre"])
            self.mensaje = f"¡{comp['nombre']} ({comp['rol']}) se une a tu compañía!"
        else: self.mensaje = f"Necesitas {comp['costo']} denares para contratar a {comp['nombre']}."
        self.dibujar()

    def iniciar_rebelion(self, pret):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["rango_politico"] = f"Mariscal Rebelde de {pret}"
        self.mensaje = f"¡Inicias una rebelión junto a {pret} para reclamar el trono de {lug['faccion']}!"
        self.dibujar()

    def hablar_lord(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        lord = LORES_POR_CIUDAD.get(lug["ciudad"], FACCIONES.get(lug["faccion"], {}).get("rey", "El Señor"))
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
        dama = DAMAS_POR_CIUDAD.get(lug["ciudad"], "Lady Isolla")
        rel = d.setdefault("relaciones_damas", {})
        rel[dama] = rel.get(dama, 0) + 5
        d["renombre"] += 5
        self.mensaje = f"Conversas con {dama}. Vuestra relación sube a {rel[dama]} (+5 fama)."
        self.dibujar()

    def jurar_vasallaje(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        d["rango_politico"] = f"Vasallo de {lug['faccion']}"
        lug["dueno_jugador"] = True
        self.mensaje = f"¡Juras lealtad a {lug['faccion']} y recibes {lug['ciudad']} como tu primer feudo!"
        self.dibujar()

    def ascender(self):
        d = self.juego.datos; esp = FACCIONES[self.juego.lugar_actual()["faccion"]]["tropa_esp"]
        if d["tropas"]["reclutas"] > 0 and d["exp_tropas"] >= 25 and d["denares"] >= 25:
            d["denares"] -= 25; d["exp_tropas"] -= 25; d["tropas"]["reclutas"] -= 1; d["tropas"][esp] += 1; self.mensaje = f"¡Recluta ascendido a {esp}!"
        else: self.mensaje = "Necesitas 1 recluta, 25 EXP y 25 denares."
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
        if d.get("puntos_stat", 0) > 0:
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

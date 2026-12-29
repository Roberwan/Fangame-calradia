import os, sys, random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.core.window import Window

Window.clearcolor = (0.07, 0.055, 0.04, 1)

from datos_calradia import CREACION_PADRE, CREACION_INFANCIA, CREACION_JUVENTUD, CREACION_MOTIVO, FACCIONES, PRECIOS_BASE, COMPANEROS_DB
from motor_warband import MundoWarband, ENEMIGOS_BASE
from notificaciones import programar_notificacion_diaria_19h

class WarbandApp(App):
    def build(self):
        self.title = "Calradia"
        self.juego = MundoWarband()
        os.makedirs(self.user_data_dir, exist_ok=True)
        self.juego.archivo_guardado = os.path.join(self.user_data_dir, "partida_calradia.json")
        self.pestana = "MUNDO"
        self.mensaje = "Bienvenido a Calradia. Elige tu destino."
        self.raiz = BoxLayout(orientation="vertical")
        self.mostrar_inicio()
        return self.raiz

    def lbl(self, texto, color=(0.91, 0.86, 0.77, 1), sp=15, bold=False, halign="left"):
        l = Label(text=texto, color=color, font_size=f"{sp}sp", bold=bold, halign=halign, valign="middle", size_hint_y=None)
        l.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 24, None)))
        l.bind(texture_size=lambda inst, ts: setattr(inst, "height", ts[1] + 18))
        return l

    def btn(self, texto, bg, cmd, alto=54):
        b = Button(text=f"▸  {texto}", background_normal="", background_color=bg, color=(0.95, 0.90, 0.67, 1),
                   font_size="14sp", bold=True, halign="left", valign="middle", size_hint_y=None, height=f"{alto}dp")
        b.bind(width=lambda inst, w: setattr(inst, "text_size", (w - 28, None)))
        b.bind(on_release=lambda *a: cmd())
        return b

    def mostrar_inicio(self):
        self.raiz.clear_widgets()
        box = BoxLayout(orientation="vertical", padding=20, spacing=12)
        box.add_widget(self.lbl("MOUNT & BLADE\nWARBAND: CALRADIA", (0.79, 0.63, 0.31, 1), 24, True, "center"))
        box.add_widget(self.lbl("Creado por Roberwan", (0.91, 0.86, 0.77, 1), 16, True, "center"))
        box.add_widget(self.lbl("Obra creada por un aficionado sin ánimo de lucro.\nAdaptación de rol en texto inspirada en el universo original.", (0.6, 0.55, 0.48, 1), 12, False, "center"))
        box.add_widget(self.btn("ADELANTE", (0.14, 0.22, 0.14, 1), self.entrar_juego, 60))
        self.raiz.add_widget(box)

    def entrar_juego(self):
        programar_notificacion_diaria_19h()
        if not self.juego.cargar() or not self.juego.datos.get("creado"):
            self.mostrar_creacion()
        else:
            self.mensaje = f"Partida cargada en {self.juego.lugar_actual()['ciudad']}."
            self.dibujar()
    def mostrar_creacion(self):
        self.raiz.clear_widgets()
        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=14, spacing=10, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl("CREACIÓN DE PERSONAJE", (0.79, 0.63, 0.31, 1), 18, True))
        ent = TextInput(text="Roberwan", multiline=False, size_hint_y=None, height="46dp")
        c.add_widget(ent)
        sp1 = Spinner(text=list(CREACION_PADRE.keys())[0], values=list(CREACION_PADRE.keys()), size_hint_y=None, height="48dp")
        sp2 = Spinner(text=list(CREACION_INFANCIA.keys())[0], values=list(CREACION_INFANCIA.keys()), size_hint_y=None, height="48dp")
        sp3 = Spinner(text=list(CREACION_JUVENTUD.keys())[0], values=list(CREACION_JUVENTUD.keys()), size_hint_y=None, height="48dp")
        sp4 = Spinner(text=list(CREACION_MOTIVO.keys())[0], values=list(CREACION_MOTIVO.keys()), size_hint_y=None, height="48dp")
        for s in (sp1, sp2, sp3, sp4): c.add_widget(s)
        def ok():
            self.juego.aplicar_creacion(ent.text, sp1.text, sp2.text, sp3.text, sp4.text)
            self.dibujar()
        c.add_widget(self.btn("COMENZAR AVENTURA", (0.14, 0.22, 0.14, 1), ok, 58))
        sc.add_widget(c)
        self.raiz.add_widget(sc)

    def dibujar(self):
        self.raiz.clear_widgets()
        d, lug = self.juego.datos, self.juego.lugar_actual()
        sitio = lug["aldea"] if d["en_aldea"] else lug["ciudad"]
        top = self.lbl(f"DÍA {d['dia']} | {sitio} ({lug['faccion']}) | {d['denares']} DEN\nTropas: {self.juego.total_tropas()}/{self.juego.limite_tropas()} | Comida: {d['comida']} | Moral: {d['moral']}% | Fama: {d['renombre']}", (0.79, 0.63, 0.31, 1), 13, True)
        self.raiz.add_widget(top)

        sc = ScrollView()
        c = BoxLayout(orientation="vertical", padding=12, spacing=8, size_hint_y=None)
        c.bind(minimum_height=c.setter("height"))
        c.add_widget(self.lbl(self.mensaje))

        if d.get("batalla"):
            b = d["batalla"]
            ene = b["enemigo"]
            c.add_widget(self.lbl(f"¡BATALLA vs {ene['nombre']}! ({b['terreno']['nombre']})\nEnemigos -> Inf:{ene['inf']} Arq:{ene['arq']} Cab:{ene['cab']}", (0.9, 0.35, 0.35, 1), 14, True))
            for o_txt, o_cl in [("MURO DE ESCUDOS", "MURO_ESCUDOS"), ("DESCARGA DE ARQUEROS", "DESCARGA_ARQUEROS"), ("CARGA DE CABALLERÍA", "CARGA_CABALLERIA"), ("FLANQUEO COMANDANTE", "FLANQUEO_COMANDANTE")]:
                c.add_widget(self.btn(o_txt, (0.36, 0.10, 0.10, 1), lambda k=o_cl: self.orden_batalla(k)))
        elif self.pestana == "MUNDO":
            c.add_widget(self.btn("PATRULLAR ALREDEDORES", (0.36, 0.10, 0.10, 1), self.patrullar))
            c.add_widget(self.btn("VIAJAR A SIGUIENTE CIUDAD", (0.17, 0.13, 0.09, 1), self.viajar))
            c.add_widget(self.btn("RECLUTAR EN ALDEA (40 denares = 4 reclutas)", (0.14, 0.22, 0.14, 1), self.reclutar))
            c.add_widget(self.btn("COMPRAR PROVISIONES (20 denares = +15 comida)", (0.14, 0.22, 0.14, 1), self.comida))
            c.add_widget(self.btn(f"MERCADO: COMPRAR {lug['barato']} / VENDER {lug['caro']}", (0.29, 0.22, 0.10, 1), self.comerciar))
            c.add_widget(self.btn("TABERNA (Vender Prisioneros / Reclutar Héroe)", (0.18, 0.15, 0.13, 1), self.taberna))
            c.add_widget(self.btn(f"ASEDIAR {lug['ciudad'].upper()} (Guarnición: {lug['guarnicion']})", (0.29, 0.07, 0.07, 1), self.asediar))
        elif self.pestana == "EJERCITO":
            t = d["tropas"]
            c.add_widget(self.lbl(f"TROPAS: Rec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}\nEXP:{d['exp_tropas']}/25 | Prisioneros:{d['prisioneros']}"))
            c.add_widget(self.btn("ASCENDER RECLUTA (25 den + 25 EXP)", (0.14, 0.22, 0.14, 1), self.ascender))
            c.add_widget(self.lbl("COMPAÑEROS: " + (", ".join(d["companeros"]) or "Ninguno"), (0.79, 0.63, 0.31, 1)))
        elif self.pestana == "HEROE":
            st = d["stats"]
            c.add_widget(self.lbl(f"{d['nombre'].upper()} | {d['rango_politico']}\nFuerza:{st['fuerza']} Agilidad:{st['agilidad']} Inteligencia:{st['inteligencia']} Carisma:{st['carisma']}\nLiderazgo:{self.juego.skill_efectiva('liderazgo')} Táctica:{self.juego.skill_efectiva('tactica')} Cirugía:{self.juego.skill_efectiva('cirugia')} Ingeniería:{self.juego.skill_efectiva('ingenieria')}"))

        sc.add_widget(c)
        self.raiz.add_widget(sc)

        nav = BoxLayout(size_hint_y=None, height="52dp", spacing=2)
        for et, cl in [("MUNDO","MUNDO"), ("EJÉRCITO","EJERCITO"), ("HÉROE","HEROE"), ("GUARDAR","GUARDAR")]:
            b = Button(text=et, background_normal="", background_color=(0.14, 0.22, 0.14, 1) if self.pestana==cl else (0.15, 0.11, 0.08, 1), color=(0.95, 0.90, 0.67, 1), font_size="12sp", bold=True)
            b.bind(on_release=lambda inst, k=cl: self.nav_click(k))
            nav.add_widget(b)
        self.raiz.add_widget(nav)
    def nav_click(self, k):
        if k == "GUARDAR": self.juego.guardar(); self.mensaje = "Partida guardada."
        else: self.pestana = k
        self.dibujar()

    def orden_batalla(self, k):
        _, self.mensaje = self.juego.resolver_turno_batalla(k); self.dibujar()

    def patrullar(self):
        self.juego.avanzar_dia(); self.juego.iniciar_batalla(random.choice(ENEMIGOS_BASE[:5])); self.mensaje = "¡Enemigos avistados!"; self.dibujar()

    def viajar(self):
        d = self.juego.datos; d["ciudad_id"] = (d["ciudad_id"] + 1) % len(d["mundo"]); evs = self.juego.avanzar_dia()
        self.mensaje = f"Llegas a {self.juego.lugar_actual()['ciudad']}. " + " ".join(evs); self.dibujar()

    def reclutar(self):
        d = self.juego.datos
        if d["denares"] >= 40 and self.juego.total_tropas() + 4 <= self.juego.limite_tropas():
            d["denares"] -= 40; d["tropas"]["reclutas"] += 4; self.mensaje = "Reclutas 4 voluntarios."
        else: self.mensaje = "Sin denares o límite alcanzado."
        self.dibujar()

    def comida(self):
        d = self.juego.datos
        if d["denares"] >= 20: d["denares"] -= 20; d["comida"] += 15; self.mensaje = "+15 Comida."
        self.dibujar()

    def comerciar(self):
        d, lug = self.juego.datos, self.juego.lugar_actual()
        pc, pv = int(PRECIOS_BASE[lug["barato"]]*0.7), int(PRECIOS_BASE[lug["caro"]]*1.45)
        if d["inventario"].get(lug["caro"], 0) > 0:
            cant = d["inventario"].pop(lug["caro"]); d["denares"] += cant * pv; self.mensaje = f"Vendes {lug['caro']} por {cant*pv} denares."
        elif d["denares"] >= pc:
            d["denares"] -= pc; d["inventario"][lug["barato"]] = d["inventario"].get(lug["barato"], 0) + 1; self.mensaje = f"Compras 1 de {lug['barato']} por {pc} denares."
        self.dibujar()

    def taberna(self):
        d = self.juego.datos
        if d["prisioneros"] > 0:
            pago = d["prisioneros"] * 35; d["denares"] += pago; d["prisioneros"] = 0; self.mensaje = f"Vendes prisioneros por {pago} denares."
        else:
            disp = [c for c in COMPANEROS_DB if c["nombre"] not in d["companeros"]]
            if disp and d["denares"] >= disp[0]["costo"]:
                d["denares"] -= disp[0]["costo"]; d["companeros"].append(disp[0]["nombre"]); self.mensaje = f"Reclutas a {disp[0]['nombre']}."
        self.dibujar()

    def ascender(self):
        d = self.juego.datos; esp = FACCIONES[self.juego.lugar_actual()["faccion"]]["tropa_esp"]
        if d["tropas"]["reclutas"] > 0 and d["exp_tropas"] >= 25 and d["denares"] >= 25:
            d["denares"] -= 25; d["exp_tropas"] -= 25; d["tropas"]["reclutas"] -= 1; d["tropas"][esp] += 1; self.mensaje = f"Ascenso a {esp}!"
        self.dibujar()

    def asediar(self):
        lug = self.juego.lugar_actual()
        if self.juego.total_tropas() >= 25:
            g = lug["guarnicion"]
            self.juego.iniciar_batalla({"nombre": f"Guarnición {lug['ciudad']}", "inf": int(g*0.6), "arq": int(g*0.4), "cab": 0, "oro": 900, "renombre": 100, "exp": 350}, es_asedio=True)
            self.mensaje = f"¡Asedio a {lug['ciudad']}!"
        else: self.mensaje = "Necesitas 25 soldados."
        self.dibujar()

if __name__ == "__main__":
    WarbandApp().run()

import os, sys, random
import tkinter as tk
from tkinter import ttk

CARPETA = "/storage/emulated/0/warband_calradia"
if CARPETA not in sys.path:
    sys.path.insert(0, CARPETA)

from companeros_interaccion import HISTORIAS_COMPANEROS, NIVELES_EQUIPO
from datos_calradia import CREACION_PADRE, CREACION_INFANCIA, CREACION_JUVENTUD, CREACION_MOTIVO, FACCIONES, PRECIOS_BASE, COMPANEROS_DB
from escenas_visuales import dibujar_escena
from guia_juego import abrir_guia_paso_a_paso
from motor_warband import MundoWarband, ENEMIGOS_BASE
from expansion_politica import LORES_POR_CIUDAD, DAMAS_POR_CIUDAD, PRETENDIENTES, generar_mision_lord

juego = MundoWarband()
root = tk.Tk()
root.title("Warband: Calradia")
root.configure(bg="#120e0a")
ancho, alto = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"{ancho}x{alto}+0+0")

top_bar = tk.Frame(root, bg="#1c1610", pady=7, padx=10, highlightbackground="#6b5134", highlightthickness=1)
top_bar.pack(side="top", fill="x")
lbl_top1 = tk.Label(top_bar, text="WARBAND: CALRADIA", bg="#1c1610", fg="#c9a050", font=("DroidSerif", 9, "bold"))
lbl_top1.pack(anchor="w")
lbl_top2 = tk.Label(top_bar, text="", bg="#1c1610", fg="#b89f7d", font=("DroidSerif", 8, "bold"))
lbl_top2.pack(anchor="w")

nav_bar = tk.Frame(root, bg="#1c1610", pady=5, padx=4, highlightbackground="#6b5134", highlightthickness=1)
nav_bar.pack(side="bottom", fill="x")

frame_central = tk.Frame(root, bg="#120e0a")
frame_central.pack(side="top", fill="both", expand=True)
canvas_ui = tk.Canvas(frame_central, bg="#120e0a", highlightthickness=0)
scroll_ui = tk.Scrollbar(frame_central, orient="vertical", command=canvas_ui.yview, width=12)
contenedor = tk.Frame(canvas_ui, bg="#120e0a", padx=8, pady=6)
contenedor.bind("<Configure>", lambda e: canvas_ui.configure(scrollregion=canvas_ui.bbox("all")))
canvas_ui.create_window((0, 0), window=contenedor, anchor="nw", width=ancho - 28)
canvas_ui.configure(yscrollcommand=scroll_ui.set)
canvas_ui.pack(side="left", fill="both", expand=True)
scroll_ui.pack(side="right", fill="y")

pestana_actual = "MUNDO"
mensaje_evento = "Bienvenido a Calradia. Elige tu destino."

def limpiar_contenedor():
    for w in contenedor.winfo_children():
        w.destroy()
    canvas_ui.yview_moveto(0)

def tarjeta_texto(texto, color="#e8dcc5", bg="#1c1610"):
    tk.Label(contenedor, text=texto, bg=bg, fg=color, font=("DroidSerif", 10), justify="left", anchor="w", padx=12, pady=9, wraplength=ancho - 56, highlightbackground="#5c442a", highlightthickness=1).pack(fill="x", pady=6)

def boton_accion(texto, color, cmd):
    alto_caja = 124 if len(texto) > 31 else 76
    caja_btn = tk.Frame(contenedor, bg="#120e0a", height=alto_caja)
    caja_btn.pack(fill="x", pady=6)
    caja_btn.pack_propagate(False)
    tk.Button(
        caja_btn, text=f"▸  {texto}", bg=color, fg="#f3e5ab",
        activebackground="#4a3723", activeforeground="#ffffff",
        font=("NotoSerif", 9, "bold"), relief="ridge", bd=2,
        anchor="w", justify="left", padx=14,
        wraplength=ancho - 64, command=cmd
    ).pack(fill="both", expand=True)

def comprobar_rivalidades():
    comps = juego.datos.get("companeros", [])
    for c_nom in list(comps):
        info = next((x for x in COMPANEROS_DB if x["nombre"] == c_nom), None)
        if info and info["odia"] in comps:
            if random.random() < (0.35 - juego.skill_efectiva("persuasion") * 0.05):
                comps.remove(c_nom)
                return f"¡DISPUTA! {c_nom} no soporta a {info['odia']} y abandona tu compañía."
            return f"Tensión entre {c_nom} y {info['odia']}, pero tu Persuasión calma los ánimos."
    return ""

def mostrar_creacion():
    nav_bar.pack_forget()
    limpiar_contenedor()
    tarjeta_texto("CREACIÓN DE PERSONAJE (WARBAND)\nDefine tu pasado antes de llegar a Calradia:", color="#c9a050")
    tk.Label(contenedor, text="Nombre:", bg="#120e0a", fg="white", font=("DroidSerif", 10, "bold")).pack(anchor="w")
    ent_nom = tk.Entry(contenedor, bg="#1c1610", fg="white", insertbackground="white", font=("DroidSerif", 11))
    ent_nom.insert(0, "Arthas")
    ent_nom.pack(fill="x", pady=4, ipady=4)

    def combo(tit, opc):
        tk.Label(contenedor, text=tit, bg="#120e0a", fg="#b89f7d", font=("DroidSerif", 9, "bold")).pack(anchor="w")
        cb = ttk.Combobox(contenedor, values=list(opc.keys()), state="readonly", font=("DroidSerif", 10))
        cb.current(0)
        cb.pack(fill="x", pady=3)
        return cb

    cb_p = combo("1. ¿Quién era tu padre?", CREACION_PADRE)
    cb_i = combo("2. ¿Cómo pasaste tu infancia?", CREACION_INFANCIA)
    cb_j = combo("3. ¿A qué te dedicaste de joven?", CREACION_JUVENTUD)
    cb_m = combo("4. ¿Por qué viajas a Calradia?", CREACION_MOTIVO)

    def confirmar():
        global mensaje_evento
        juego.aplicar_creacion(ent_nom.get(), cb_p.get(), cb_i.get(), cb_j.get(), cb_m.get())
        mensaje_evento = f"Desembarcas cerca de {juego.lugar_actual()['ciudad']}. Tu leyenda comienza hoy."
        nav_bar.pack(side="bottom", fill="x")
        ir_pestana("MUNDO")

    boton_accion("COMENZAR AVENTURA EN CALRADIA", "#233824", confirmar)


def mostrar_aviso_resultado(es_victoria, texto_detalle):
    overlay = tk.Frame(root, bg="#090c10")
    overlay.place(x=0, y=0, width=ancho, height=alto)

    borde_color = "#233824" if es_victoria else "#5c1919"
    titulo_txt = "¡VICTORIA GLORIOSA!" if es_victoria else "¡DERROTA EN COMBATE!"

    caja = tk.Frame(overlay, bg="#1c1610", bd=3, relief="ridge", padx=18, pady=22)
    caja.place(relx=0.5, rely=0.48, anchor="center", width=int(ancho * 0.88))

    tk.Label(
        caja, text=titulo_txt, bg="#1c1610", fg="#c9a050" if es_victoria else "#ff7b72",
        font=("DroidSerif", 13, "bold"), wraplength=int(ancho * 0.78), justify="center"
    ).pack(pady=(0, 12))

    tk.Frame(caja, bg=borde_color, height=3).pack(fill="x", pady=(0, 14))

    tk.Label(
        caja, text=texto_detalle, bg="#1c1610", fg="#e8dcc5",
        font=("DroidSerif", 10), justify="left", wraplength=int(ancho * 0.78)
    ).pack(pady=(0, 20))

    tk.Button(
        caja, text="CONTINUAR CAMPAÑA", bg=borde_color, fg="white",
        font=("DroidSerif", 12, "bold"), relief="flat", padx=25, pady=8,
        command=lambda: [overlay.destroy(), dibujar_pantalla()]
    ).pack()

def dibujar_batalla():
    dibujar_escena(contenedor, ancho, juego)
    b = juego.datos["batalla"]
    ene, ter, t = b["enemigo"], b["terreno"], juego.datos["tropas"]
    tarjeta_texto(
        f"¡BATALLA! vs {ene['nombre']}\nTerreno: {ter['nombre']}\n"
        f"Enemigos: Inf:{ene['inf']} Arq:{ene['arq']} Cab:{ene['cab']} (Moral:{max(0, b['moral_ene'])}%)\n"
        f"Tus Tropas: Rec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} (Flechas:{b['municion_arq']}%) Cab:{t['caballeria']}",
        color="#ff7b72"
    )
    tarjeta_texto(mensaje_evento)

    def orden(tipo):
        global mensaje_evento
        fin, res = juego.resolver_turno_batalla(tipo)
        m = juego.datos.get("mision_activa")
        if fin and m and m["tipo"] == "CAZAR_BANDIDOS" and not m["completada"]:
            m["completada"] = True
            res += "\n[MISIÓN CUMPLIDA] Vuelve al castillo a cobrar."
        mensaje_evento = res
        if fin:
            es_vic = ("VICTORIA" in res or "PÁNICO" in res or "CONQUISTADO" in res)
            mostrar_aviso_resultado(es_vic, res)
        else:
            dibujar_pantalla()

    boton_accion("ORDEN: MURO DE ESCUDOS", "#2b2118", lambda: orden("MURO_ESCUDOS"))
    boton_accion("ORDEN: DESCARGA DE ARQUEROS", "#233824", lambda: orden("DESCARGA_ARQUEROS"))
    boton_accion("ORDEN: CARGA DE CABALLERÍA", "#5c1919", lambda: orden("CARGA_CABALLERIA"))
    boton_accion("ORDEN: FLANQUEO DEL COMANDANTE", "#3b2820", lambda: orden("FLANQUEO_COMANDANTE"))

def vista_castillo(d, lug):
    dibujar_escena(contenedor, ancho, juego)
    lord = LORES_POR_CIUDAD.get(lug["ciudad"], "Señor Local")
    m = d.get("mision_activa")
    tarjeta_texto(f"CASTILLO DE {lug['ciudad'].upper()}\nSeñor: {lord} ({lug['faccion']}) | Relación: {lug['rel_ciudad']}", color="#c9a050")

    def mision_cmd():
        global mensaje_evento
        m_act = d.get("mision_activa")
        if m_act:
            if m_act["completada"]:
                d["denares"] += m_act["recompensa_oro"]
                lug["rel_ciudad"] += m_act["recompensa_rel"]
                d["renombre"] += 10
                d["mision_activa"] = None
                mensaje_evento = f"¡{lord} te paga +{m_act['recompensa_oro']} denares y +10 Renombre!"
            else:
                mensaje_evento = f"Misión activa: {m_act['titulo']}\n{m_act['desc']}"
        else:
            nueva = generar_mision_lord(lord, lug["ciudad"], lug["aldea"])
            d["mision_activa"] = nueva
            mensaje_evento = f"NUEVA MISIÓN DE {lord.upper()}:\n{nueva['desc']}"
        dibujar_pantalla()

    txt_m = "COBRAR RECOMPENSA" if (m and m["completada"]) else ("VER MISIÓN" if m else f"PEDIR MISIÓN A {lord.upper()}")
    boton_accion(txt_m, "#3b2820", mision_cmd)

    # Cortejar a la Dama Noble / Hija del Rey residente en este castillo
    dama = DAMAS_POR_CIUDAD.get(lug["ciudad"])
    if dama:
        rel_damas = d.setdefault("rel_damas", {})
        afecto = rel_damas.get(dama, 0)
        esposa = d.get("esposa")

        def visitar_dama():
            global mensaje_evento
            if esposa == dama:
                mensaje_evento = f"Tu esposa {dama} te recibe con alegría y organiza un banquete en tu honor (+5 Moral)."
                d["moral"] = min(100, d["moral"] + 5)
            elif esposa:
                mensaje_evento = f"Ya estás casado con {esposa}; las damas de la corte guardan distancia."
            elif not d["noble"] and d["renombre"] < 80:
                mensaje_evento = f"{dama}: \"Un plebeyo sin renombre (necesitas 80+) no tiene permiso para cortejarme.\""
            else:
                pers = juego.skill_efectiva("persuasion")
                ganancia = 6 + pers * 2
                rel_damas[dama] = afecto + ganancia
                mensaje_evento = f"Recitas poemas cortesanos y dedicas tus hazañas a {dama} (+{ganancia} Afecto, total: {rel_damas[dama]})."
            dibujar_pantalla()

        def pedir_matrimonio():
            global mensaje_evento
            if afecto < 25:
                mensaje_evento = f"{dama} aún no siente suficiente afecto por ti (necesitas 25+ de Afecto, tienes {afecto})."
            elif d["denares"] < 300:
                mensaje_evento = "Celebrar una boda noble en la corte cuesta 300 denares de dote."
            else:
                d["denares"] -= 300
                d["esposa"] = dama
                d["renombre"] += 50
                d["derecho_gobernar"] = d.get("derecho_gobernar", 0) + 15
                d["rel_facciones"][lug["faccion"]] = d["rel_facciones"].get(lug["faccion"], 0) + 15
                mensaje_evento = f"¡BODA REAL EN {lug['ciudad'].upper()}! Te casas con {dama}. Ganas +50 Renombre, +15 Derecho a Gobernar y alianza con {lug['faccion']}."
            dibujar_pantalla()

        lbl_dama = f"VISITAR A {dama.upper()} (Afecto: {afecto})" if esposa != dama else f"HABLAR CON TU ESPOSA {dama.upper()}"
        boton_accion(lbl_dama, "#4a3719", visitar_dama)
        if not esposa and afecto >= 25:
            boton_accion(f"PEDIR LA MANO DE {dama.upper()} (Boda: 300 denares)", "#233824", pedir_matrimonio)

    boton_accion("SALIR A LA CIUDAD", "#2b2118", lambda: [d.update({"en_castillo": False}), dibujar_pantalla()])


def vista_viaje(d):
    reino_sel = d.get("reino_viaje")

    def ir_destino(idx_dest, ir_a_aldea):
        global mensaje_evento
        origen = juego.lugar_actual()
        destino = d["mundo"][idx_dest]
        d["ciudad_id"] = idx_dest
        d["en_aldea"] = ir_a_aldea
        d["en_viaje"] = False
        d["reino_viaje"] = None

        dias_viaje = 2 if origen["faccion"] != destino["faccion"] else 1
        evs = []
        for _ in range(dias_viaje):
            evs.extend(juego.avanzar_dia())
        riv = comprobar_rivalidades()
        if riv:
            evs.append(riv)

        m = d.get("mision_activa")
        if m and m["tipo"] == "MENSAJE_DIPLOMATICO" and not m["completada"]:
            m["completada"] = True
            evs.append("[MISIÓN CUMPLIDA] Entrega realizada.")

        sitio_nom = destino["aldea"] if ir_a_aldea else destino["ciudad"]
        if random.random() < 0.30 and juego.total_tropas() > 0:
            ene = random.choice(ENEMIGOS_BASE[:4])
            juego.iniciar_batalla(ene)
            mensaje_evento = f"¡Emboscada rumbo a {sitio_nom}!\nMovida: {d['batalla']['postura_ene']}"
        else:
            mensaje_evento = f"Tras {dias_viaje} día(s) de marcha, llegas a {sitio_nom} ({destino['faccion']}). " + " ".join(evs)
        dibujar_pantalla()

    if not reino_sel:
        tarjeta_texto("MAPA DE CALRADIA - PASO 1\nElige a qué Reino quieres viajar (o selecciona tu reino actual):", color="#c9a050")
        boton_accion("CANCELAR Y VOLVER", "#2e2620", lambda: [d.update({"en_viaje": False}), dibujar_pantalla()])
        reino_actual = juego.lugar_actual()["faccion"]
        for fac in FACCIONES:
            etiqueta = f"{fac} (ESTÁS AQUÍ)" if fac == reino_actual else fac
            color_b = "#233824" if fac == reino_actual else "#2b2118"
            boton_accion(etiqueta, color_b, lambda f=fac: [d.update({"reino_viaje": f}), dibujar_pantalla()])
    else:
        tarjeta_texto(f"{reino_sel.upper()} - PASO 2\nElige la Ciudad o Aldea exacta:", color="#c9a050")
        boton_accion("<- ELEGIR OTRO REINO", "#2e2620", lambda: [d.update({"reino_viaje": None}), dibujar_pantalla()])
        for lug in d["mundo"]:
            if lug["faccion"] == reino_sel:
                marca_c = " [TUYA]" if lug["es_feudo_jugador"] else ""
                boton_accion(f"Ciudad: {lug['ciudad']}{marca_c} (Paga caro: {lug['caro']})", "#2b2118", lambda i=lug["id"]: ir_destino(i, False))
                marca_a = " [SAQUEADA]" if lug["aldea_saqueada_dias"] > 0 else (" [TU FEUDO]" if lug["es_feudo_aldea"] else "")
                boton_accion(f"   ↳ Aldea: {lug['aldea']}{marca_a}", "#283d29", lambda i=lug["id"]: ir_destino(i, True))


def vista_taberna(d, lug):
    dibujar_escena(contenedor, ancho, juego)
    tarjeta_texto(f"TABERNA DE {lug['ciudad'].upper()}\nHumo de pipa, jarras de cerveza y mercenarios buscando contrato.", color="#c9a050")

    # Generar 2 compañeros presentes en esta taberna si no se han generado hoy
    clave_tab = f"tab_{lug['id']}_{d['dia']}"
    if d.get("taberna_clave") != clave_tab:
        disp = [c for c in COMPANEROS_DB if c["nombre"] not in d["companeros"]]
        random.shuffle(disp)
        d["taberna_presentes"] = [c["nombre"] for c in disp[:2]]
        d["taberna_clave"] = clave_tab

    # 1. Intermediario de Rescates
    def vender_pris():
        global mensaje_evento
        if d["prisioneros"] <= 0:
            mensaje_evento = "No llevas ningún prisionero capturado en tu comitiva."
        else:
            pago = d["prisioneros"] * 35
            mensaje_evento = f"El Intermediario de Rescates te paga {pago} denares por tus {d['prisioneros']} prisioneros."
            d["denares"] += pago
            d["prisioneros"] = 0
        dibujar_pantalla()

    boton_accion(f"INTERMEDIARIO DE RESCATES (Vender {d['prisioneros']} prisioneros)", "#3b2820", vender_pris)

    # 2. Invitar a ronda para subir moral
    def ronda_cerveza():
        global mensaje_evento
        if d["denares"] < 25:
            mensaje_evento = "El tabernero pide 25 denares por invitar a toda tu compañía."
        else:
            d["denares"] -= 25
            d["moral"] = min(100, d["moral"] + 12)
            mensaje_evento = "¡Invitas a una ronda de cerveza! La moral de tus hombres sube (+12 Moral)."
        dibujar_pantalla()

    boton_accion("INVITAR A RONDA DE CERVEZA (+12 Moral = 25 denares)", "#4a3719", ronda_cerveza)

    # 3. Compañeros presentes en la taberna
    presentes = d.get("taberna_presentes", [])
    for c_nom in list(presentes):
        if c_nom in d["companeros"]:
            continue
        info = next((x for x in COMPANEROS_DB if x["nombre"] == c_nom), None)
        if info:
            def contratar(c=info):
                global mensaje_evento
                if d["denares"] < c["costo"]:
                    mensaje_evento = f"{c['nombre']} pide {c['costo']} denares para unirse (tienes {d['denares']})."
                else:
                    d["denares"] -= c["costo"]
                    d["companeros"].append(c["nombre"])
                    mensaje_evento = f"¡{c['nombre']} ({c['rol']}, +{c['bonus']} {c['skill']}) se une a tu grupo!"
                dibujar_pantalla()

            coste_txt = "Gratis" if info["costo"] == 0 else f"{info['costo']} denares"
            boton_accion(f"CONTRATAR A {info['nombre'].upper()} ({info['rol']} | +{info['bonus']} {info['skill']} | {coste_txt})", "#233824", contratar)

    # 4. Pretendiente al trono del reino
    pret = next((p for p in PRETENDIENTES if p["faccion"] == lug["faccion"]), None)
    if pret and d["rango_politico"] == "Aventurero Libre":
        def apoyar_pret():
            global mensaje_evento
            d["rango_politico"] = f"Rebelde ({pret['nombre']})"
            d["faccion_jugador"] = f"Rebeldes de {lug['faccion']}"
            d["rel_facciones"][lug["faccion"]] = -60
            mensaje_evento = f"¡REBELIÓN INICIADA! Apoyas a {pret['nombre']} para derrocar al rey de {lug['faccion']}."
            dibujar_pantalla()

        boton_accion(f"HABLAR CON {pret['nombre'].upper()} (Iniciar Rebelión)", "#5c1919", apoyar_pret)

    boton_accion(f"SALIR A LA PLAZA DE {lug['ciudad'].upper()}", "#2b2118", lambda: [d.update({"en_taberna": False}), dibujar_pantalla()])

def vista_ciudad(d, lug):
    if d.get("en_viaje"):
        vista_viaje(d)
        return
    if d.get("en_taberna"):
        vista_taberna(d, lug)
        return
    if d.get("en_castillo"):
        vista_castillo(d, lug)
        return
    dibujar_escena(contenedor, ancho, juego)
    dueno = "TU FEUDO" if lug["es_feudo_jugador"] else lug["faccion"]
    lord = LORES_POR_CIUDAD.get(lug["ciudad"], "Señor Local")
    tarjeta_texto(f"CIUDAD DE {lug['ciudad'].upper()} [{dueno}]\nSeñor: {lord} | Barato: {lug['barato']} | Caro: {lug['caro']}", color="#c9a050")

    def viajar():
        global mensaje_evento
        d["ciudad_id"] = (d["ciudad_id"] + 1) % len(d["mundo"])
        evs = juego.avanzar_dia()
        riv = comprobar_rivalidades()
        if riv: evs.append(riv)
        nl = juego.lugar_actual()
        m = d.get("mision_activa")
        if m and m["tipo"] == "MENSAJE_DIPLOMATICO" and not m["completada"]:
            m["completada"] = True
            evs.append("[MISIÓN CUMPLIDA] Carta entregada.")
        if random.random() < 0.35 and juego.total_tropas() > 0:
            ene = random.choice(ENEMIGOS_BASE[:4])
            juego.iniciar_batalla(ene)
            mensaje_evento = f"¡Emboscada hacia {nl['ciudad']}!\nMovida: {d['batalla']['postura_ene']}"
        else:
            mensaje_evento = f"Llegas a {nl['ciudad']}. " + " ".join(evs)
        dibujar_pantalla()

    def patrullar():
        global mensaje_evento
        juego.avanzar_dia()
        ene = random.choice(ENEMIGOS_BASE[:5])
        juego.iniciar_batalla(ene)
        mensaje_evento = f"Encuentras: {ene['nombre']}.\nMovida: {d['batalla']['postura_ene']}"
        dibujar_pantalla()

    def taberna():
        global mensaje_evento
        if d["prisioneros"] > 0:
            pago = d["prisioneros"] * 35
            mensaje_evento = f"Vendes {d['prisioneros']} prisioneros por {pago} denares."
            d["denares"] += pago
            d["prisioneros"] = 0
            dibujar_pantalla()
            return
        pret = next((p for p in PRETENDIENTES if p["faccion"] == lug["faccion"]), None)
        if pret and random.random() < 0.30 and d["rango_politico"] == "Aventurero Libre":
            d["rango_politico"] = f"Rebelde ({pret['nombre']})"
            d["faccion_jugador"] = f"Rebeldes de {lug['faccion']}"
            d["rel_facciones"][lug["faccion"]] = -60
            mensaje_evento = f"¡REBELIÓN! Apoyas a {pret['nombre']} por el trono de {lug['faccion']}."
            dibujar_pantalla()
            return
        disp = [c for c in COMPANEROS_DB if c["nombre"] not in d["companeros"]]
        if disp:
            c = random.choice(disp)
            if d["denares"] >= c["costo"]:
                d["denares"] -= c["costo"]
                d["companeros"].append(c["nombre"])
                mensaje_evento = f"¡Reclutas a {c['nombre']} ({c['rol']}, +{c['bonus']} {c['skill']})!"
            else:
                mensaje_evento = f"Está {c['nombre']} ({c['rol']}), pide {c['costo']} denares."
        else:
            mensaje_evento = "Ya reclutaste a todos los héroes."
        dibujar_pantalla()

    def comerciar():
        global mensaje_evento
        pc, pv = int(PRECIOS_BASE[lug["barato"]] * 0.7), int(PRECIOS_BASE[lug["caro"]] * 1.45)
        inv = d["inventario"]
        if inv.get(lug["caro"], 0) > 0:
            cant = inv.pop(lug["caro"])
            d["denares"] += cant * pv
            mensaje_evento = f"Vendes {cant} de {lug['caro']} por {cant * pv} denares."
        elif d["denares"] >= pc:
            d["denares"] -= pc
            inv[lug["barato"]] = inv.get(lug["barato"], 0) + 1
            mensaje_evento = f"Compras 1 lote de {lug['barato']} por {pc} denares."
        else:
            mensaje_evento = f"{lug['barato']} vale {pc} den | Compran {lug['caro']} a {pv} den."
        dibujar_pantalla()

    def asediar():
        global mensaje_evento
        if lug["es_feudo_jugador"]: mensaje_evento = "Ya es tuya."
        elif juego.total_tropas() < 25: mensaje_evento = "Necesitas 25 soldados."
        else:
            ing = juego.skill_efectiva("ingenieria")
            hrs = max(4, 24 - ing * 3)
            juego.avanzar_dia()
            if random.random() < 0.30:
                soc = {"nombre": f"Socorro de {lug['faccion']}", "inf": 22, "arq": 14, "cab": 10, "oro": 500, "renombre": 70, "exp": 220}
                juego.iniciar_batalla(soc)
                mensaje_evento = f"¡EMBOSCADA EN ASEDIO ({hrs}h)! Llega ejército enemigo.\nMovida: {d['batalla']['postura_ene']}"
            else:
                g = lug["guarnicion"]
                ene = {"nombre": f"Guarnición {lug['ciudad']}", "inf": int(g*0.6), "arq": int(g*0.4), "cab": 0, "oro": 900, "renombre": 100, "exp": 350}
                juego.iniciar_batalla(ene, es_asedio=True)
                mensaje_evento = f"¡TORRES LISTAS ({hrs}h)! Asalto a {lug['ciudad']}.\nMovida: {d['batalla']['postura_ene']}"
        dibujar_pantalla()

    boton_accion("PATRULLAR ALREDEDORES", "#5c1919", patrullar)
    boton_accion("VIAJAR (ELEGIR REINO / CIUDAD / ALDEA)", "#2b2118", lambda: [d.update({"en_viaje": True, "reino_viaje": None}), dibujar_pantalla()])
    boton_accion("ENTRAR AL CASTILLO (Lores / Misiones)", "#3b2820", lambda: [d.update({"en_castillo": True}), dibujar_pantalla()])
    boton_accion(f"IR A {lug['aldea'].upper()} (Reclutar / Saquear)", "#283d29", lambda: [d.update({"en_aldea": True}), dibujar_pantalla()])
    boton_accion("ENTRAR A LA TABERNA (Héroes / Rescates / Ronda)", "#2e2620", lambda: [d.update({"en_taberna": True}), dibujar_pantalla()])
    boton_accion(f"MERCADO ({lug['barato']} / {lug['caro']})", "#4a3719", comerciar)
    boton_accion("COMPRAR COMIDA (+15 = 20 denares)", "#233824", lambda: [d.update({"denares": d["denares"]-20, "comida": d["comida"]+15}) if d["denares"]>=20 else None, dibujar_pantalla()])
    if not lug["es_feudo_jugador"]:
        boton_accion(f"ASEDIAR {lug['ciudad'].upper()} (Guarnición: {lug['guarnicion']})", "#4a1212", asediar)

def vista_aldea(d, lug):
    dibujar_escena(contenedor, ancho, juego)
    tarjeta_texto(mensaje_evento, color="#dfd3bc")
    ds = lug["aldea_saqueada_dias"]
    est = f"SAQUEADA ({ds}d)" if ds > 0 else ("TU FEUDO" if lug["es_feudo_aldea"] else "Próspera")
    tarjeta_texto(f"{lug['aldea'].upper()} ({lug['faccion']})\nEstado: {est} | Relación: {lug['rel_aldea']}", color="#c9a050")

    def reclutar():
        global mensaje_evento
        if ds > 0: mensaje_evento = "Aldea arrasada."
        elif juego.total_tropas() >= juego.limite_tropas(): mensaje_evento = "Límite alcanzado."
        else:
            cant = min(4, juego.limite_tropas() - juego.total_tropas())
            if d["denares"] >= cant * 10:
                d["denares"] -= cant * 10
                d["tropas"]["reclutas"] += cant
                mensaje_evento = f"Reclutas {cant} voluntarios."
            else: mensaje_evento = "Sin denares."
        dibujar_pantalla()

    def saquear():
        global mensaje_evento
        if ds > 0 or lug["es_feudo_aldea"]: mensaje_evento = "No puedes saquearla."
        else:
            mil = {"nombre": f"Milicia {lug['aldea']}", "inf": 14, "arq": 4, "cab": 0, "oro": 480, "renombre": 15, "exp": 60}
            juego.iniciar_batalla(mil, es_saqueo=True)
            mensaje_evento = f"¡SAQUEANDO {lug['aldea'].upper()}!\nMovida: {d['batalla']['postura_ene']}"
        dibujar_pantalla()

    boton_accion("RECLUTAR VOLUNTARIOS (10 den/u)", "#233824", reclutar)
    boton_accion("SAQUEAR Y QUEMAR ALDEA", "#5c1919", saquear)
    m = d.get("mision_activa")
    if m and m["tipo"] == "RECAUDAR_IMPUESTOS" and not m["completada"] and lug["aldea"] in m["titulo"]:
        boton_accion("RECAUDAR IMPUESTOS (Misión)", "#3b2820", lambda: [m.update({"completada": True}), dibujar_pantalla()])
    boton_accion(f"VOLVER A {lug['ciudad'].upper()}", "#2b2118", lambda: [d.update({"en_aldea": False}), dibujar_pantalla()])


def vista_detalle_companero(c_nom):
    global mensaje_evento
    d = juego.datos
    info = next((x for x in COMPANEROS_DB if x["nombre"] == c_nom), None)
    if not info:
        d["comp_sel"] = None
        dibujar_pantalla()
        return

    eq_dict = d.setdefault("equipo_companeros", {})
    nivel_eq = eq_dict.get(c_nom, 0)
    eq_actual = NIVELES_EQUIPO[nivel_eq]
    historia = HISTORIAS_COMPANEROS.get(c_nom, "Un fiel compañero de armas de Calradia.")

    tarjeta_texto(
        f"~ {c_nom.upper()} ({info['rol'].upper()}) ~\n"
        f"Especialidad: +{info['bonus']} {info['skill'].capitalize()}\n"
        f"Equipo actual: {eq_actual['nombre']} (+{eq_actual['bonus_ataque']} Poder)\n"
        f"Rival en el grupo: {info['odia']}",
        color="#c9a050"
    )
    tarjeta_texto(mensaje_evento, color="#e8dcc5")

    def hablar_historia():
        global mensaje_evento
        mensaje_evento = f"{c_nom}: \"{historia}\""
        dibujar_pantalla()

    def preguntar_animo():
        global mensaje_evento
        if info["odia"] in d["companeros"]:
            mensaje_evento = f"{c_nom}: \"Sinceramente, capitán, no soporto viajar junto a {info['odia']}. Tarde o temprano habrá problemas.\""
        elif d["moral"] < 45:
            mensaje_evento = f"{c_nom}: \"Los hombres están desanimados y falta comida o victorias. Debemos mejorar la moral.\""
        elif d["honor"] < -5 and c_nom in ["Firentis", "Jeremus", "Bunduk", "Ymira"]:
            mensaje_evento = f"{c_nom}: \"No me gustan nada los saqueos ni la crueldad que estamos mostrando, capitán.\""
        else:
            mensaje_evento = f"{c_nom}: \"La compañía marcha con buen paso, capitán. Es un honor servir bajo tu estandarte.\""
        dibujar_pantalla()

    def mejorar_equipo():
        global mensaje_evento
        if nivel_eq >= len(NIVELES_EQUIPO) - 1:
            mensaje_evento = f"{c_nom} ya lleva el mejor equipamiento maestro de Calradia."
        else:
            sig = NIVELES_EQUIPO[nivel_eq + 1]
            if d["denares"] < sig["costo"]:
                mensaje_evento = f"Necesitas {sig['costo']} denares para comprar {sig['nombre']}."
            else:
                d["denares"] -= sig["costo"]
                eq_dict[c_nom] = nivel_eq + 1
                mensaje_evento = f"¡Equipas a {c_nom} con {sig['nombre']}! (+{sig['bonus_ataque']} poder en combate)."
        dibujar_pantalla()

    def mision_derecho_gobernar():
        global mensaje_evento
        enviados = d.setdefault("comp_mision_dtr", [])
        if c_nom in enviados:
            mensaje_evento = f"{c_nom} ya está difundiendo tu derecho al trono."
        else:
            d["companeros"].remove(c_nom)
            d["derecho_gobernar"] = d.get("derecho_gobernar", 0) + 5
            for _ in range(2):
                juego.avanzar_dia()
            d["companeros"].append(c_nom)
            mensaje_evento = f"{c_nom} viaja por las cortes de Calradia difundiendo tu legitimidad (+5 Derecho a Gobernar, total: {d['derecho_gobernar']})."
        dibujar_pantalla()

    def nombrar_vasallo():
        global mensaje_evento
        feudos_disp = [l for l in d["mundo"] if l["es_feudo_aldea"] or l["es_feudo_jugador"]]
        if d["rango_politico"] != "Rey Independiente":
            mensaje_evento = "Solo puedes nombrar Lores Vasallos cuando seas Rey Independiente."
        elif not feudos_disp:
            mensaje_evento = "Necesitas conquistar al menos una ciudad o aldea para otorgársela como feudo."
        else:
            feudo = feudos_disp[0]
            feudo["es_feudo_aldea"] = False
            feudo["es_feudo_jugador"] = False
            d["companeros"].remove(c_nom)
            d["comp_sel"] = None
            d.setdefault("rel_lores", {})[f"Lord {c_nom}"] = 35
            mensaje_evento = f"¡NOMBRAMIENTO REAL! Otorgas {feudo['ciudad']} a Lord {c_nom}, quien ahora gobierna como tu fiel vasallo (+35 Relación)."
        dibujar_pantalla()

    def despedir():
        global mensaje_evento
        d["companeros"].remove(c_nom)
        d["comp_sel"] = None
        mensaje_evento = f"{c_nom} recoge sus pertenencias y se despide respetuosamente de tu compañía."
        dibujar_pantalla()

    boton_accion(f"HABLAR CON {c_nom.upper()} SOBRE SU HISTORIA", "#2b2118", hablar_historia)
    boton_accion("PREGUNTAR CÓMO VAN LAS COSAS (MORAL Y QUEJAS)", "#2b2118", preguntar_animo)
    if nivel_eq < len(NIVELES_EQUIPO) - 1:
        sig_eq = NIVELES_EQUIPO[nivel_eq + 1]
        boton_accion(f"MEJORAR EQUIPO -> {sig_eq['nombre']} ({sig_eq['costo']} denares)", "#4a3719", mejorar_equipo)
    boton_accion("ENVIAR A DIFUNDIR DERECHO A GOBERNAR (+5 Legitimidad)", "#3b2820", mision_derecho_gobernar)
    boton_accion("NOMBRAR LORD VASALLO DE TU REINO (Requiere ser Rey)", "#233824", nombrar_vasallo)
    boton_accion(f"SEPARAROS POR UN TIEMPO (Despedir a {c_nom})", "#5c1919", despedir)
    boton_accion("<- VOLVER A LA LISTA DEL EJÉRCITO", "#2e2620", lambda: [d.update({"comp_sel": None}), dibujar_pantalla()])

def vista_ejercito():
    global mensaje_evento
    d, t, h = juego.datos, juego.datos["tropas"], juego.datos["heridos"]
    if d.get("comp_sel"):
        vista_detalle_companero(d["comp_sel"])
        return
    esp = FACCIONES[juego.lugar_actual()["faccion"]]["tropa_esp"]
    tarjeta_texto(f"TROPA ({juego.total_tropas()}/{juego.limite_tropas()}) | EXP: {d['exp_tropas']}/25\nRec:{t['reclutas']} Inf:{t['infanteria']} Arq:{t['arqueros']} Cab:{t['caballeria']}\nHeridos -> Rec:{h['reclutas']} Inf:{h['infanteria']} Arq:{h['arqueros']} Cab:{h['caballeria']}\nPrisioneros: {d['prisioneros']}", color="#b89f7d")
    def ascender():
        global mensaje_evento
        if t["reclutas"] > 0 and d["exp_tropas"] >= 25 and d["denares"] >= 25:
            d["denares"] -= 25; d["exp_tropas"] -= 25; t["reclutas"] -= 1; t[esp] += 1
            mensaje_evento = f"¡Ascenso a {esp.upper()}!"
        else: mensaje_evento = "Requiere 1 Recluta, 25 EXP y 25 denares."
        dibujar_pantalla()
    boton_accion(f"ASCENDER RECLUTA -> {esp.upper()}", "#233824", ascender)
    tarjeta_texto(f"COMPAÑEROS EN TU COMPAÑÍA ({len(d['companeros'])}/16) - Toca para hablar:", color="#c9a050")
    if not d["companeros"]:
        tarjeta_texto("Aún no has reclutado ningún héroe. Visita las tabernas de las ciudades.", color="#b89f7d")
    else:
        for c_nom in d["companeros"]:
            c_info = next((x for x in COMPANEROS_DB if x["nombre"] == c_nom), None)
            rol_t = f" ({c_info['rol']})" if c_info else ""
            boton_accion(f"HABLAR CON {c_nom.upper()}{rol_t}", "#3b2820", lambda n=c_nom: [d.update({"comp_sel": n}), dibujar_pantalla()])

def vista_heroe():
    global mensaje_evento
    d, st = juego.datos, juego.datos["stats"]
    tarjeta_texto(
        f"{d['nombre'].upper()}\n"
        f"Rango: {d['rango_politico']}\n"
        f"Nobleza: {'Sí (Estandarte propio)' if d['noble'] else 'Plebeyo'}\n"
        f"Renombre: {d['renombre']}\n"
        f"Honor: {d['honor']}",
        color="#c9a050"
    )
    tarjeta_texto(
        "ATRIBUTOS:\n"
        f"• Fuerza: {st['fuerza']}\n"
        f"• Agilidad: {st['agilidad']}\n"
        f"• Inteligencia: {st['inteligencia']}\n"
        f"• Carisma: {st['carisma']}",
        color="#b89f7d"
    )
    tarjeta_texto(
        "HABILIDADES:\n"
        f"• Liderazgo: {juego.skill_efectiva('liderazgo')}\n"
        f"• Táctica: {juego.skill_efectiva('tactica')}\n"
        f"• Cirugía: {juego.skill_efectiva('cirugia')}\n"
        f"• Ingeniería: {juego.skill_efectiva('ingenieria')}\n"
        f"• Saqueo: {juego.skill_efectiva('saqueo')}\n"
        f"• Comercio: {juego.skill_efectiva('comercio')}\n"
        f"• Persuasión: {juego.skill_efectiva('persuasion')}\n"
        f"• Rastreo: {juego.skill_efectiva('rastreo')}\n"
        f"• Orientación: {juego.skill_efectiva('orientacion')}",
        color="#e8dcc5"
    )
    if d["rango_politico"] == "Aventurero Libre":
        fac = juego.lugar_actual()["faccion"]
        def jurar():
            global mensaje_evento
            if d["renombre"] >= 120 or d["noble"]:
                d["rango_politico"] = f"Vasallo de {fac}"; d["faccion_jugador"] = fac
                juego.lugar_actual()["es_feudo_aldea"] = True
                mensaje_evento = f"¡Vasallo de {fac}! Recibes {juego.lugar_actual()['aldea']}."
            else: mensaje_evento = "Necesitas 120 de Renombre."
            dibujar_pantalla()
        boton_accion(f"JURAR VASALLAJE ({fac})", "#3b2820", jurar)

def vista_notas():
    d = juego.datos
    # Apartado de Relaciones con los 6 Reinos
    rel_f_txt = ["RELACIONES CON LOS 6 REINOS:"]
    for fac, val in d["rel_facciones"].items():
        est = "EN GUERRA" if val <= -25 else ("ALIADO" if val >= 25 else ("Amistoso" if val > 0 else "Neutral"))
        rel_f_txt.append(f"• {fac}: {val:+d} ({est})")
    tarjeta_texto("\n".join(rel_f_txt), color="#b89f7d")

    # Apartado de Relaciones con Reyes y Vasallos
    rel_lores = d.get("rel_lores", {})
    if rel_lores:
        rel_l_txt = ["RELACIÓN CON REYES Y VASALLOS:"]
        for nom_l, val_l in rel_lores.items():
            rel_l_txt.append(f"• {nom_l}: {val_l:+d}")
        tarjeta_texto("\n".join(rel_l_txt), color="#c9a050")
    else:
        tarjeta_texto("RELACIÓN CON REYES Y VASALLOS:\nAún no has completado misiones para ningún Rey o Lord.", color="#8b949e")
    feudos = [f"• {l['ciudad']}" for l in d["mundo"] if l["es_feudo_jugador"]] + [f"• {l['aldea']}" for l in d["mundo"] if l["es_feudo_aldea"]]
    saq = [f"• {l['aldea']} ({l['aldea_saqueada_dias']}d)" for l in d["mundo"] if l["aldea_saqueada_dias"] > 0]
    tarjeta_texto("TUS FEUDOS:\n" + ("\n".join(feudos) or "Ninguno"), color="#3fb950")
    tarjeta_texto("ALDEAS SAQUEADAS:\n" + ("\n".join(saq) or "Ninguna"), color="#ff7b72")
    mapa = [f"• {l['ciudad']} ({l['faccion']}) -> {l['aldea']}" + (" [SAQUEADA]" if l['aldea_saqueada_dias']>0 else "") for l in d["mundo"]]
    tarjeta_texto("CALRADIA:\n" + "\n".join(mapa))

def ir_pestana(nom):
    global pestana_actual
    pestana_actual = nom
    dibujar_pantalla()

def dibujar_pantalla():
    limpiar_contenedor()
    if not juego.datos["creado"]:
        mostrar_creacion(); return
    d, lug = juego.datos, juego.lugar_actual()
    sitio = lug["aldea"] if d["en_aldea"] else lug["ciudad"]
    lbl_top1.config(text=f"DÍA {d['dia']} | {sitio} | {d['denares']} DEN")
    lbl_top2.config(text=f"Tropas:{juego.total_tropas()}/{juego.limite_tropas()} Comida:{d['comida']} Moral:{d['moral']}% Fama:{d['renombre']}")
    for w in nav_bar.winfo_children(): w.destroy()
    if not d.get("batalla"):
        for et, cl in [("MUNDO","MUNDO"), ("EJÉRCITO","EJERCITO"), ("HÉROE","HEROE"), ("NOTAS","NOTAS"), ("GUARDAR","GUARDAR")]:
            tk.Button(nav_bar, text=et, bg="#233824" if pestana_actual==cl else "#261d15", fg="white", font=("DroidSerif",7,"bold"), relief="flat", padx=2, pady=8, command=lambda c=cl: [juego.guardar(), ir_pestana("MUNDO")] if c=="GUARDAR" else ir_pestana(c)).pack(side="left", fill="x", expand=True, padx=1)
    if d.get("batalla"): dibujar_batalla()
    elif pestana_actual == "MUNDO":
        vista_aldea(d, lug) if d["en_aldea"] else vista_ciudad(d, lug)
    elif pestana_actual == "EJERCITO": vista_ejercito()
    elif pestana_actual == "HEROE": vista_heroe()
    elif pestana_actual == "NOTAS": vista_notas()







def mostrar_pantalla_carga(al_terminar):
    splash = tk.Frame(root, bg="#090c10")
    splash.place(x=0, y=0, width=ancho, height=alto)

    # Bloque inferior fijo (Nota legal + Firma + Botón ADELANTE)
    frame_inf = tk.Frame(splash, bg="#090c10")
    frame_inf.pack(side="bottom", fill="x", pady=(0, 22))

    nota_fan = (
        "Obra creada por un aficionado\nsin ánimo de lucro.\n"
        "Esta es una adaptación de rol en texto inspirada en el universo original, "
        "por lo que sus mecánicas y eventos pueden diferir de la entrega oficial."
    )
    tk.Label(
        frame_inf, text=nota_fan, bg="#090c10", fg="#2e2620",
        font=("DroidSerif", 8), justify="center", wraplength=ancho - 48
    ).pack(side="bottom", pady=(6, 0))

    tk.Label(
        frame_inf, text="Creado por Roberwan", bg="#090c10", fg="#dfd3bc",
        font=("DroidSerif", 10, "bold")
    ).pack(side="bottom", pady=(14, 2))

    # Contenedor reservado para ADELANTE (arriba) y CÓMO JUGAR (debajo)
    hueco_boton = tk.Frame(frame_inf, bg="#090c10", height=155)
    hueco_boton.pack(side="bottom", fill="x", pady=(0, 42))

    # Escudo heráldico medieval centrado arriba
    canvas_sp = tk.Canvas(splash, width=160, height=180, bg="#090c10", highlightthickness=0)
    canvas_sp.pack(pady=(int(alto * 0.14), 12))
    canvas_sp.create_polygon(20, 15, 140, 15, 140, 100, 80, 165, 20, 100, fill="#1c1610", outline="#c9a050", width=4)
    canvas_sp.create_line(80, 20, 80, 160, fill="#c9a050", width=2)
    canvas_sp.create_line(24, 75, 136, 75, fill="#c9a050", width=2)
    canvas_sp.create_text(80, 75, text="W", fill="#ffffff", font=("DroidSerif", 32, "bold"))

    # Título del juego
    tk.Label(splash, text="MOUNT & BLADE", bg="#090c10", fg="#c9a050", font=("DroidSerif", 20, "bold")).pack()
    tk.Label(splash, text="WARBAND: CALRADIA", bg="#090c10", fg="#dfd3bc", font=("DroidSerif", 11, "bold")).pack(pady=(2, 24))

    # Barra de carga
    ancho_barra = int(ancho * 0.72)
    barra_bg = tk.Frame(splash, bg="#1c1610", width=ancho_barra, height=14)
    barra_bg.pack()
    barra_bg.pack_propagate(False)
    barra_fg = tk.Frame(barra_bg, bg="#233824", width=0, height=14)
    barra_fg.pack(side="left")

    lbl_estado = tk.Label(splash, text="Cargando mapa de Calradia...", bg="#090c10", fg="#8b949e", font=("DroidSerif", 9, "italic"))
    lbl_estado.pack(pady=8)



    def iniciar_secuencia_puertas():
        for w in splash.winfo_children():
            w.destroy()
        splash.config(bg="#000000")

        def mostrar_y_abrir_porton():
            # 1. Cargar el menú real del juego detrás primero
            al_terminar()
            splash.destroy()

            mitad = ancho // 2
            # 2. Crear dos hojas independientes encima del menú del juego
            puerta_izq = tk.Canvas(root, width=mitad, height=alto, bg="#2b1810", highlightthickness=2, highlightbackground="#1a0f0a")
            puerta_der = tk.Canvas(root, width=mitad, height=alto, bg="#2b1810", highlightthickness=2, highlightbackground="#1a0f0a")

            for x_tab in range(30, mitad, 45):
                puerta_izq.create_line(x_tab, 0, x_tab, alto, fill="#1a0f0a", width=2)
                puerta_der.create_line(x_tab, 0, x_tab, alto, fill="#1a0f0a", width=2)

            for y_her in range(120, alto - 80, 180):
                puerta_izq.create_rectangle(10, y_her, mitad - 4, y_her + 18, fill="#334155", outline="#0f172a")
                puerta_der.create_rectangle(4, y_her, mitad - 10, y_her + 18, fill="#334155", outline="#0f172a")

            puerta_izq.create_oval(mitad - 42, alto // 2 - 20, mitad - 14, alto // 2 + 8, outline="#c9a050", width=4)
            puerta_der.create_oval(14, alto // 2 - 20, 42, alto // 2 + 8, outline="#c9a050", width=4)


            # Desactivar todos los botones mientras las puertas se abren
            def cambiar_estado_botones(padre, estado):
                for hijo in padre.winfo_children():
                    if isinstance(hijo, tk.Button):
                        hijo.config(state=estado)
                    cambiar_estado_botones(hijo, estado)

            cambiar_estado_botones(root, "disabled")

            puerta_izq.place(x=0, y=0)
            puerta_der.place(x=mitad, y=0)

            def deslizar(desplazado=0):
                paso_px = max(4, ancho // 60)
                if desplazado < mitad + 10:
                    puerta_izq.place(x=-desplazado, y=0)
                    puerta_der.place(x=mitad + desplazado, y=0)
                    root.after(28, lambda: deslizar(desplazado + paso_px))
                else:
                    puerta_izq.destroy()
                    puerta_der.destroy()
                    cambiar_estado_botones(root, "normal")

            root.after(300, lambda: deslizar(0))

        root.after(1000, mostrar_y_abrir_porton)

    def animar(paso=0):
        if paso <= 100:
            barra_fg.config(width=int(ancho_barra * (paso / 100)))
            if paso == 30: lbl_estado.config(text="Cargando las 22 ciudades y aldeas...")
            elif paso == 65: lbl_estado.config(text="Reuniendo a los 6 Reyes y sus Lores...")
            elif paso == 90: lbl_estado.config(text="Afilando espadas...")
            root.after(20, lambda: animar(paso + 4))
        else:
            lbl_estado.config(text="¡Calradia está lista!", fg="#c9a050")
            tk.Button(
                hueco_boton, text="ADELANTE", bg="#233824", fg="#f3e5ab",
                font=("NotoSerif", 12, "bold"), relief="ridge", bd=2,
                width=18, pady=9,
                command=iniciar_secuencia_puertas
            ).pack(pady=(0, 12))
            tk.Button(
                hueco_boton, text="CÓMO JUGAR", bg="#16263b", fg="#f3e5ab",
                font=("NotoSerif", 11, "bold"), relief="ridge", bd=2,
                width=18, pady=8,
                command=lambda: abrir_guia_paso_a_paso(root, ancho, alto, juego, iniciar_secuencia_puertas)
            ).pack()

    animar(0)

def arrancar_juego():
    programar_notificacion_diaria_19h()
    if not juego.cargar() or not juego.datos.get("creado"):
        mostrar_creacion()
    else:
        global mensaje_evento
        mensaje_evento = f"Partida cargada en {juego.lugar_actual()['ciudad']}."
        dibujar_pantalla()

mostrar_pantalla_carga(arrancar_juego)
root.mainloop()

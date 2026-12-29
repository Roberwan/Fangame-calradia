# guia_juego.py
import tkinter as tk
from escenas_visuales import dibujar_escena

PAGINAS_GUIA = [
    {
        "titulo": "1. EL CONTINENTE DE CALRADIA Y LOS VIAJES",
        "tipo_escena": "CIUDAD",
        "texto": (
            "Calradia está dividida en 6 Reinos rivales y 22 Ciudades, cada una con su propia aldea asociada.\n\n"
            "• VIAJAR: Pulsa 'VIAJAR' en cualquier ciudad para elegir primero el Reino y luego la Ciudad o Aldea exacta adónde marchar.\n"
            "• LOGÍSTICA: Cada día de marcha consume comida de tu inventario. Si te quedas sin víveres, la moral caerá y tus hombres desertarán.\n"
            "• SALARIOS: Cada 7 días pagarás el sueldo semanal a tus soldados y compañeros."
        )
    },
    {
        "titulo": "2. COMERCIO REAL Y EMPRESAS PRODUCTIVAS",
        "tipo_escena": "CIUDAD",
        "texto": (
            "Puedes amasar una fortuna sin necesidad de luchar:\n\n"
            "• RUTAS COMERCIALES: Cada ciudad produce un bien muy barato y paga otro muy caro. Compra barato en una ciudad, viaja a otra donde lo demanden y véndelo con gran margen.\n"
            "• EMPRESAS GREMIALES: Invierte 500 denares en una ciudad para abrir una Tintorería o Herrería que te dará ingresos pasivos cada semana."
        )
    },
    {
        "titulo": "3. ALDEAS, RECLUTAMIENTO, ASCENSOS Y SAQUEOS",
        "tipo_escena": "ALDEA",
        "texto": (
            "Las aldeas son el corazón de tu ejército y tu reputación:\n\n"
            "• RECLUTAR Y ASCENDER: Recluta campesinos voluntarios por 10 denares. Al ganar batallas obtendrán EXP para ascenderlos en la pestaña EJÉRCITO a Infantería, Arqueros o Caballería según la especialidad del reino.\n"
            "• SAQUEAR ALDEAS: Puedes quemar y saquear aldeas enemigas para obtener botín masivo, pero perderás Honor, el reino se volverá hostil y tus compañeros honorables protestarán."
        )
    },
    {
        "titulo": "4. TABERNAS Y LOS 16 COMPAÑEROS ESPECIALES",
        "tipo_escena": "TABERNA",
        "texto": (
            "En las tabernas encontrarás personajes únicos:\n\n"
            "• COMPAÑEROS HÉROES: Existen 16 compañeros con nombres propios (Firentis, Jeremus, Ymira, Artimenner, etc.). Aportan habilidades clave al grupo (Cirugía, Ingeniería, Comercio, Táctica).\n"
            "• INTERACCIÓN Y RIVALIDADES: Toca el nombre de un compañero en EJÉRCITO para hablar de su historia, mejorar su armadura o enviarlo a difundir tu Derecho a Gobernar. ¡Cuidado! Algunos compañeros se odian entre sí y pueden abandonar el grupo."
        )
    },
    {
        "titulo": "5. COMBATE TÁCTICO, TERRENOS Y CIRUGÍA",
        "tipo_escena": "BATALLA",
        "texto": (
            "Las batallas se ganan con cabeza, no solo con números:\n\n"
            "• ÓRDENES TÁCTICAS: Usa MURO DE ESCUDOS contra cargas de caballería; DESCARGA DE ARQUEROS contra enemigos sin escudo; CARGA DE CABALLERÍA contra arqueros; y FLANQUEO para sorprender por la retaguardia.\n"
            "• TERRENO Y CIRUGÍA: Los bosques frenan a los caballos. Gracias a la habilidad CIRUGÍA (tuya o de Jeremus), muchos soldados caídos quedarán solo heridos y se curarán solos con los días."
        )
    },
    {
        "titulo": "6. CASTILLOS, REYES, DAMAS NOBLES Y BODAS",
        "tipo_escena": "CASTILLO",
        "texto": (
            "La política y el linaje abren las puertas del poder:\n\n"
            "• MISIONES DE REYES Y VASALLOS: Entra en el Castillo para aceptar encargos de los 6 Reyes o sus Lores y ganar dinero y relación (consúltala en NOTAS).\n"
            "• CORTEJO Y MATRIMONIO: En cada castillo reside una Dama Noble o hija del Rey. Visítala, dedícale victorias de torneo y recítale poemas (usa Persuasión) hasta pedir su mano y casarte, ganando gran prestigio."
        )
    },
    {
        "titulo": "7. ASEDIOS, VASALLAJE Y TU PROPIO REINO",
        "tipo_escena": "ASEDIO",
        "texto": (
            "Conquista Calradia entera a tu manera:\n\n"
            "• VASALLAJE O REBELIÓN: Jura lealtad a un Rey para recibir feudos, o apoya a un Pretendiente en las tabernas para iniciar una guerra civil.\n"
            "• ASEDIOS E INGENIERÍA: Reúne 25+ soldados para asediar una ciudad. Tu habilidad de INGENIERÍA reduce las horas para construir escaleras y torres.\n"
            "• REY INDEPENDIENTE: Al conquistar una ciudad por tu cuenta fundarás tu propio Reino y podrás nombrar Lores Vasallos a tus compañeros."
        )
    },
    {
        "titulo": "8. PALABRAS DEL CREADOR",
        "tipo_escena": "PULGAR",
        "texto": (
            "Gracias por jugar a mi proyecto.\n\n"
            "Está creado por una sola persona. No quiero que me invites a un café; simplemente disfrútalo."
        )
    }
]

def abrir_guia_paso_a_paso(root, ancho, alto, juego, al_continuar):
    capa = tk.Frame(root, bg="#120e0a")
    capa.place(x=0, y=0, width=ancho, height=alto)
    estado = {"pag": 0}

    barra_inf = tk.Frame(capa, bg="#1c1610", pady=8, padx=6, highlightbackground="#6b5134", highlightthickness=1)
    barra_inf.pack(side="bottom", fill="x")

    frame_c = tk.Frame(capa, bg="#120e0a")
    frame_c.pack(side="top", fill="both", expand=True)
    cv_s = tk.Canvas(frame_c, bg="#120e0a", highlightthickness=0)
    sb = tk.Scrollbar(frame_c, orient="vertical", command=cv_s.yview, width=12)
    cuerpo = tk.Frame(cv_s, bg="#120e0a", padx=10, pady=8)
    cuerpo.bind("<Configure>", lambda e: cv_s.configure(scrollregion=cv_s.bbox("all")))
    cv_s.create_window((0, 0), window=cuerpo, anchor="nw", width=ancho - 24)
    cv_s.configure(yscrollcommand=sb.set)
    cv_s.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")

    def renderizar():
        for w in cuerpo.winfo_children():
            w.destroy()
        cv_s.yview_moveto(0)

        idx = estado["pag"]
        pag = PAGINAS_GUIA[idx]

        tk.Label(
            cuerpo, text=f"~ MANUAL DE CALRADIA ({idx + 1}/{len(PAGINAS_GUIA)}) ~",
            bg="#120e0a", fg="#c9a050", font=("NotoSerif", 10, "bold")
        ).pack(pady=(2, 6))

        # Guardar estado y poner nombre genérico "Calradia" para que no ponga "Praven" en la guía
        lug_act = juego.lugar_actual()
        backup = (
            juego.datos.get("batalla"), juego.datos.get("en_castillo"),
            juego.datos.get("en_taberna"), juego.datos.get("en_aldea"),
            lug_act["ciudad"], lug_act["aldea"], lug_act["aldea_saqueada_dias"]
        )
        lug_act["ciudad"] = "Calradia"
        lug_act["aldea"] = "Aldea de Calradia"
        lug_act["aldea_saqueada_dias"] = 0
        juego.datos["batalla"] = {"terreno": {"nombre": "Llanura Abierta"}, "es_asedio": (pag["tipo_escena"] == "ASEDIO")} if pag["tipo_escena"] in ["BATALLA", "ASEDIO"] else None
        juego.datos["en_castillo"] = (pag["tipo_escena"] == "CASTILLO")
        juego.datos["en_taberna"] = (pag["tipo_escena"] == "TABERNA")
        juego.datos["en_aldea"] = (pag["tipo_escena"] == "ALDEA")

        if pag["tipo_escena"] == "PULGAR":
            w_p = ancho - 36
            cv_p = tk.Canvas(cuerpo, width=w_p, height=430, bg="#120e0a", highlightthickness=1, highlightbackground="#5c442a")
            cv_p.pack(pady=(4, 8))
            cx, cy = w_p // 2, 245
            # Escudo heráldico grande
            cv_p.create_polygon(cx-135, 65, cx+135, 65, cx+135, 265, cx, 395, cx-135, 265, fill="#1c1610", outline="#c9a050", width=4)
            # Muñequera / Guantelete de hierro
            cv_p.create_rectangle(cx-88, cy+16, cx-38, cy+105, fill="#334155", outline="#c9a050", width=3)
            # Palma del puño cerrado
            cv_p.create_rectangle(cx-38, cy-16, cx+58, cy+100, fill="#d97706", outline="#451a03", width=3)
            # Dedos doblados grandes
            for dy in (-12, 16, 44, 72):
                cv_p.create_rectangle(cx+14, cy+dy, cx+68, cy+dy+24, fill="#f59e0b", outline="#451a03", width=3)
            # Pulgar levantado grande
            cv_p.create_polygon(cx-24, cy-16, cx-24, cy-112, cx+14, cy-112, cx+24, cy-16, fill="#f59e0b", outline="#451a03", width=3)
            cv_p.create_oval(cx-24, cy-128, cx+14, cy-94, fill="#f59e0b", outline="#451a03", width=3)
            cv_p.create_text(cx, 30, text="~ ¡BUENA SUERTE EN CALRADIA! ~", fill="#c9a050", font=("NotoSerif", 10, "bold"))
        else:
            dibujar_escena(cuerpo, ancho, juego)

        (juego.datos["batalla"], juego.datos["en_castillo"], juego.datos["en_taberna"],
         juego.datos["en_aldea"], lug_act["ciudad"], lug_act["aldea"], lug_act["aldea_saqueada_dias"]) = backup

        marco = tk.Frame(cuerpo, bg="#5c442a", padx=1, pady=1)
        marco.pack(fill="x", pady=6)
        inner = tk.Frame(marco, bg="#1c1610", padx=12, pady=10)
        inner.pack(fill="x")

        tk.Label(inner, text=pag["titulo"], bg="#1c1610", fg="#c9a050", font=("NotoSerif", 10, "bold"), justify="left", wraplength=ancho - 60).pack(anchor="w", pady=(0, 6))
        for bloque in pag["texto"].splitlines():
            if bloque.strip():
                tk.Label(inner, text=bloque.strip(), bg="#1c1610", fg="#e8dcc5", font=("NotoSerif", 9), justify="left", wraplength=ancho - 62).pack(anchor="w", pady=(0, 34))

        for w in barra_inf.winfo_children():
            w.destroy()

        def ir_atras():
            if estado["pag"] > 0:
                estado["pag"] -= 1
                renderizar()
            else:
                capa.destroy()

        def ir_continuar():
            if estado["pag"] < len(PAGINAS_GUIA) - 1:
                estado["pag"] += 1
                renderizar()
            else:
                capa.destroy()
                al_continuar()

        tk.Button(barra_inf, text="ATRÁS", bg="#2b2118", fg="#f3e5ab", font=("NotoSerif", 9, "bold"), relief="ridge", bd=2, pady=8, command=ir_atras).pack(side="left", fill="x", expand=True, padx=3)
        txt_cont = "SIGUIENTE" if idx < len(PAGINAS_GUIA) - 1 else "CONTINUAR"
        tk.Button(barra_inf, text=txt_cont, bg="#233824", fg="#f3e5ab", font=("NotoSerif", 9, "bold"), relief="ridge", bd=2, pady=8, command=ir_continuar).pack(side="left", fill="x", expand=True, padx=3)
        tk.Button(barra_inf, text="SALIR", bg="#5c1919", fg="#f3e5ab", font=("NotoSerif", 9, "bold"), relief="ridge", bd=2, pady=8, command=capa.destroy).pack(side="left", fill="x", expand=True, padx=3)

    renderizar()

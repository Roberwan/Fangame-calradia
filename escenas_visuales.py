import os
import tkinter as tk

CARPETA_ASSETS = "/storage/emulated/0/warband_calradia/assets"
COLORES_REINO = {
    "Reino de Swadia": "#d9534f", "Reino de los Nords": "#5bc0de",
    "Reino de Vaegir": "#a8a8a8", "Reino de Rhodok": "#5cb85c",
    "Kanato Khergit": "#b37feb", "Sultanato Sarraní": "#f0ad4e"
}
_cache_imgs = {}

def _persona(cv, x, y, ropa, piel="#fcd34d", casco=False, lanza=0, sentado=False, escudo=False):
    cv.create_oval(x-6, y-22, x+6, y-10, fill=piel, outline="#1c1917")
    if casco:
        cv.create_arc(x-7, y-24, x+7, y-12, start=0, extent=180, fill="#94a3b8", outline="#0f172a")
    cv.create_rectangle(x-8, y-10, x+8, y+10, fill=ropa, outline="#1c1917")
    if sentado:
        cv.create_line(x-4, y+10, x+8, y+12, fill="#1e293b", width=4)
        cv.create_line(x+8, y+12, x+8, y+24, fill="#1e293b", width=4)
    else:
        cv.create_line(x-4, y+10, x-6, y+26, fill="#1e293b", width=4)
        cv.create_line(x+4, y+10, x+6, y+26, fill="#1e293b", width=4)
    if escudo:
        cv.create_oval(x-12, y-6, x+2, y+10, fill="#e2e8f0", outline=ropa, width=2)
    if lanza != 0:
        cv.create_line(x+(8*lanza), y+24, x+(16*lanza), y-36, fill="#e2e8f0", width=2)

def dibujar_escena(contenedor, ancho, juego):
    d = juego.datos
    lug = juego.lugar_actual()
    w = ancho - 36
    h = 450

    if d.get("batalla"):
        tipo = "ASEDIO" if d["batalla"].get("es_asedio") else "BATALLA"
    elif d.get("en_castillo"):
        tipo = "CASTILLO"
    elif d.get("en_taberna"):
        tipo = "TABERNA"
    elif d.get("en_aldea"):
        tipo = "ALDEA_SAQ" if lug["aldea_saqueada_dias"] > 0 else "ALDEA"
    else:
        tipo = "CIUDAD"

    cv = tk.Canvas(contenedor, width=w, height=h, bg="#0f172a", highlightthickness=1, highlightbackground="#30363d")
    cv.pack(pady=(4, 8))
    color_f = COLORES_REINO.get(lug["faccion"], "#e3b341")

    if tipo == "CIUDAD":
        cv.create_rectangle(0, 0, w, 250, fill="#172033", outline="")
        for sx, sy in ((30, 35), (85, 25), (145, 48), (w-145, 32), (w-35, 58), (w//2-60, 30)):
            cv.create_oval(sx, sy, sx+3, sy+3, fill="#f8fafc", outline="")
        cv.create_oval(w-95, 35, w-48, 82, fill="#fef08a", outline="#fde047", width=2)
        cv.create_polygon(0, 250, w*0.25, 135, w*0.55, 250, fill="#283548", outline="")
        cv.create_polygon(w*0.35, 250, w*0.72, 125, w, 250, fill="#1e293b", outline="")
        cv.create_rectangle(0, 250, w, h, fill="#27401f", outline="")
        cv.create_polygon(w//2 - 24, 330, w//2 + 24, 330, w//2 + 120, h, w//2 - 120, h, fill="#6b5134", outline="#4a3723")
        for hx in range(60, w-90, 48):
            cv.create_rectangle(hx, 210, hx+36, 240, fill="#78350f", outline="#451a03")
            cv.create_polygon(hx-4, 210, hx+18, 190, hx+40, 210, fill="#9a3412", outline="")
        cv.create_rectangle(40, 235, w-40, 330, fill="#475569", outline="#1e293b", width=2)
        for x in range(40, w-40, 20):
            cv.create_rectangle(x, 223, x+11, 235, fill="#64748b", outline="#1e293b")
        cv.create_rectangle(w//2 - 42, 155, w//2 + 42, 330, fill="#334155", outline="#0f172a", width=2)
        cv.create_polygon(w//2 - 50, 155, w//2, 102, w//2 + 50, 155, fill="#991b1b", outline="#450a0a")
        cv.create_arc(w//2 - 24, 275, w//2 + 24, 380, start=0, extent=180, fill="#1c1917", outline="#0f172a", width=2)
        cv.create_line(w//2, 102, w//2, 62, fill="#f8fafc", width=3)
        cv.create_polygon(w//2, 64, w//2 + 68, 78, w//2, 94, fill=color_f, outline="white")
        # Puestos de mercado, barriles, carretas y multitud de ciudadanos/guardias
        cv.create_rectangle(22, 360, 88, 395, fill="#78350f", outline="#291509", width=2)
        cv.create_polygon(16, 360, 55, 335, 94, 360, fill="#dc2626", outline="#fef08a")
        cv.create_rectangle(w-88, 365, w-22, 400, fill="#78350f", outline="#291509", width=2)
        cv.create_polygon(w-94, 365, w-55, 340, w-16, 365, fill="#2563eb", outline="#fef08a")
        for gx in (w//2 - 36, w//2 + 36, 95, w-95):
            _persona(cv, gx, 315, color_f, casco=True, lanza=1, escudo=True)
        for px, py, col in ((45, 405, "#ca8a04"), (72, 415, "#16a34a"), (w-65, 410, "#9333ea"), (w//2 - 15, 385, "#0284c7"), (w//2 + 22, 405, "#ea580c")):
            _persona(cv, px, py, col)
        cv.create_text(18, 24, text=f"CIUDAD DE {lug['ciudad'].upper()}", anchor="w", fill="white", font=("DroidSerif", 11, "bold"))

    elif tipo in ["ALDEA", "ALDEA_SAQ"]:
        cielo = "#450a0a" if tipo == "ALDEA_SAQ" else "#1e3a5f"
        cv.create_rectangle(0, 0, w, 250, fill=cielo, outline="")
        cv.create_polygon(0, 250, w*0.35, 130, w*0.75, 250, fill="#244027", outline="")
        cv.create_rectangle(0, 250, w, h, fill="#365314", outline="")
        # Cercado de madera, pozo, molino y balas de paja
        for fx in range(15, w-15, 28):
            cv.create_rectangle(fx, 330, fx+5, 355, fill="#78350f", outline="")
        cv.create_line(15, 338, w-15, 338, fill="#92400e", width=3)
        cv.create_rectangle(28, 365, 68, 395, fill="#64748b", outline="#1e293b", width=2)
        cv.create_polygon(22, 345, 48, 325, 74, 345, fill="#78350f", outline="")
        for bx, by in ((w-55, 385), (w-85, 395), (w-68, 370)):
            cv.create_oval(bx-14, by-10, bx+14, by+10, fill="#eab308", outline="#a16207", width=2)
        mx = w - 65
        cv.create_polygon(mx-14, 250, mx-8, 190, mx+8, 190, mx+14, 250, fill="#78350f", outline="#451a03")
        cv.create_line(mx-28, 170, mx+28, 220, fill="#fef3c7", width=3)
        cv.create_line(mx+28, 170, mx-28, 220, fill="#fef3c7", width=3)
        for cx in range(35, w-110, 95):
            cv.create_rectangle(cx, 255, cx+64, 315, fill="#78350f", outline="#451a03", width=2)
            cv.create_polygon(cx-8, 255, cx+32, 218, cx+72, 255, fill="#b45309", outline="#78350f")
            cv.create_rectangle(cx+24, 285, cx+40, 315, fill="#291509", outline="")
            if tipo == "ALDEA_SAQ":
                cv.create_polygon(cx+8, 245, cx+32, 160, cx+56, 245, fill="#f97316", outline="#facc15", width=2)
                cv.create_oval(cx+16, 115, cx+46, 155, fill="#1f2937", outline="")
        if tipo == "ALDEA":
            for px, py, col in ((95, 375, "#ca8a04"), (135, 395, "#15803d"), (185, 380, "#0284c7"), (w-135, 385, "#b45309"), (w//2, 410, "#dc2626")):
                _persona(cv, px, py, col)
        else:
            for px, py in ((95, 385), (155, 405), (w-110, 395)):
                _persona(cv, px, py, "#dc2626", casco=True, lanza=1)
        txt_a = f"{lug['aldea'].upper()} [EN LLAMAS]" if tipo == "ALDEA_SAQ" else lug['aldea'].upper()
        cv.create_text(18, 24, text=txt_a, anchor="w", fill="white", font=("DroidSerif", 11, "bold"))

    elif tipo == "TABERNA":
        cv.create_rectangle(0, 0, w, 255, fill="#29170b", outline="")
        cv.create_rectangle(0, 255, w, h, fill="#3f2312", outline="#1c0f07", width=2)
        for y_suelo in range(280, h, 28):
            cv.create_line(0, y_suelo, w, y_suelo, fill="#291509", width=1)
        cv.create_line(w//2, 0, w//2, 55, fill="#1c1917", width=3)
        cv.create_oval(w//2 - 60, 48, w//2 + 60, 102, fill="#451a03", outline="#f59e0b", width=2)
        for lx in (w//2 - 40, w//2, w//2 + 40):
            cv.create_oval(lx-6, 45, lx+6, 62, fill="#fef08a", outline="#f97316")
        cv.create_rectangle(25, 105, w-25, 185, fill="#1c0f07", outline="#5c3a21", width=2)
        for bx in range(45, w-45, 42):
            cv.create_oval(bx-14, 120, bx+14, 175, fill="#78350f", outline="#451a03", width=2)
        # Tabernero y camarera detrás de la barra + clientes apoyados en la barra
        _persona(cv, w//2 - 25, 200, "#b45309")
        _persona(cv, w//2 + 30, 200, "#dc2626")
        cv.create_rectangle(30, 205, w-30, 255, fill="#5c3a21", outline="#291509", width=3)
        for jx in range(55, w-55, 50):
            cv.create_rectangle(jx, 194, jx+8, 205, fill="#facc15", outline="white")
        _persona(cv, 65, 245, "#0284c7")
        _persona(cv, w - 65, 245, "#16a34a")
        # Tres mesas llenas de sillas, jarras y mercenarios
        for mx, my in ((80, 315), (w - 80, 315), (w//2, 385)):
            cv.create_rectangle(mx-46, my, mx-28, my+45, fill="#451a03", outline="#1c0f07")
            cv.create_rectangle(mx+28, my, mx+46, my+45, fill="#451a03", outline="#1c0f07")
            _persona(cv, mx-34, my+2, "#2563eb", sentado=True)
            _persona(cv, mx+34, my+2, "#9333ea", sentado=True)
            cv.create_oval(mx-26, my-4, mx+26, my+24, fill="#78350f", outline="#291509", width=2)
            cv.create_rectangle(mx-12, my-2, mx-5, my+9, fill="#facc15", outline="white")
            cv.create_rectangle(mx+5, my-2, mx+12, my+9, fill="#facc15", outline="white")
        cv.create_text(w//2, 24, text=f"TABERNA DE {lug['ciudad'].upper()}", fill="#e3b341", font=("DroidSerif", 11, "bold"))

    elif tipo == "CASTILLO":
        cv.create_rectangle(0, 0, w, h, fill="#1c1917", outline="")
        for y_p in range(48, 270, 36):
            cv.create_line(0, y_p, w, y_p, fill="#292524", width=1)
        for vx in (18, w-38):
            cv.create_arc(vx, 80, vx+20, 180, start=0, extent=180, fill="#1d4ed8", outline="#e3b341", width=2)
        cv.create_polygon(45, h, 130, 265, w-130, 265, w-45, h, fill="#7f1d1d", outline="#e3b341", width=3)
        for col_x in (50, w-80):
            cv.create_rectangle(col_x, 42, col_x+28, h-30, fill="#44403c", outline="#292524", width=2)
            cv.create_polygon(col_x+7, 132, col_x+14, 105, col_x+21, 132, fill="#f59e0b", outline="#fef08a")
        cv.create_rectangle(w//2 - 125, 65, w//2 - 82, 205, fill=color_f, outline="#e3b341", width=2)
        cv.create_rectangle(w//2 + 82, 65, w//2 + 125, 205, fill=color_f, outline="#e3b341", width=2)
        cv.create_rectangle(w//2 - 42, 155, w//2 + 42, 270, fill="#5c2d16", outline="#e3b341", width=3)
        _persona(cv, w//2, 215, color_f, sentado=True)
        cv.create_polygon(w//2 - 8, 190, w//2 - 4, 180, w//2, 188, w//2 + 4, 180, w//2 + 8, 190, fill="#facc15", outline="")
        for gx, dir_g in ((w//2 - 66, -1), (w//2 + 66, 1), (w//2 - 96, -1), (w//2 + 96, 1)):
            _persona(cv, gx, 245, "#475569", casco=True, lanza=dir_g, escudo=True)
        for nx, ny, ncol in ((95, 315, "#7c3aed"), (115, 365, "#0284c7"), (100, 410, "#ca8a04"), (w-95, 315, "#16a34a"), (w-115, 365, "#ea580c"), (w-100, 410, "#db2777")):
            _persona(cv, nx, ny, ncol)
        cv.create_text(w//2, 28, text=f"SALA DEL TRONO - {lug['ciudad'].upper()}", fill="#e3b341", font=("DroidSerif", 11, "bold"))

    elif tipo == "ASEDIO":
        cv.create_rectangle(0, 0, w, 255, fill="#1a1216", outline="")
        cv.create_rectangle(0, 255, w, h, fill="#3f362d", outline="")
        # Gran muralla de fortaleza y torreón bajo ataque
        cv.create_rectangle(35, 135, w-35, 295, fill="#475569", outline="#1e293b", width=2)
        for x in range(35, w-35, 22):
            cv.create_rectangle(x, 120, x+12, 135, fill="#64748b", outline="#1e293b")
        cv.create_rectangle(w//2 - 42, 70, w//2 + 42, 295, fill="#334155", outline="#0f172a", width=2)
        cv.create_polygon(w//2 - 50, 70, w//2, 30, w//2 + 50, 70, fill="#7f1d1d", outline="#450a0a")
        # Fuego y humo en el torreón por el bombardeo
        cv.create_polygon(w//2 - 18, 95, w//2, 42, w//2 + 18, 95, fill="#f97316", outline="#facc15", width=2)
        # Defensores en las almenas
        for dx in (75, 135, w-135, w-75):
            _persona(cv, dx, 118, "#dc2626", casco=True)
        # Dos escaleras de asedio apoyadas en la muralla con atacantes subiendo
        for lx in (85, w-115):
            cv.create_line(lx, 295, lx+22, 128, fill="#92400e", width=4)
            cv.create_line(lx+18, 295, lx+40, 128, fill="#92400e", width=4)
            for ry in range(150, 285, 24):
                cv.create_line(lx + (295-ry)*0.13, ry, lx + 18 + (295-ry)*0.13, ry, fill="#b45309", width=2)
            _persona(cv, lx + 16, 225, "#2563eb", casco=True, escudo=True)
            _persona(cv, lx + 24, 175, "#2563eb", casco=True, escudo=True)
        # Catapulta de asedio en primer plano disparando piedra en llamas
        cv.create_rectangle(35, 375, 115, 395, fill="#78350f", outline="#291509", width=2)
        cv.create_oval(42, 388, 62, 408, fill="#292524", outline="#a8a29e", width=2)
        cv.create_oval(88, 388, 108, 408, fill="#292524", outline="#a8a29e", width=2)
        cv.create_line(65, 375, 105, 320, fill="#92400e", width=5)
        cv.create_oval(125, 220, 145, 240, fill="#f97316", outline="#fef08a", width=2)
        # Estandarte del nuevo Reino y soldados de reserva abajo
        cv.create_line(w-55, 395, w-55, 315, fill="#f8fafc", width=3)
        cv.create_polygon(w-55, 317, w-15, 328, w-55, 340, fill="#c9a050", outline="white")
        for sx in (155, 195, w-95):
            _persona(cv, sx, 375, "#2563eb", casco=True, lanza=1, escudo=True)
        cv.create_text(w//2, 22, text="ASEDIO Y CONQUISTA DE FORTALEZA", fill="#ff7b72", font=("NotoSerif", 10, "bold"))

    else:
        ter = d["batalla"]["terreno"]["nombre"]
        cielo = "#1e293b" if "Llanura" in ter else ("#0f291e" if "Bosque" in ter else "#27272a")
        suelo = "#3f6212" if "Llanura" in ter else ("#14532d" if "Bosque" in ter else "#57534e")
        cv.create_rectangle(0, 0, w, 245, fill=cielo, outline="")
        cv.create_polygon(0, 245, w*0.28, 130, w*0.62, 245, fill="#334155", outline="")
        cv.create_polygon(w*0.38, 245, w*0.75, 115, w, 245, fill="#1e293b", outline="")
        cv.create_rectangle(0, 245, w, h, fill=suelo, outline="")

        paso_arbol = 38 if "Bosque" in ter else 75
        for ax in range(20, w - 20, paso_arbol):
            cv.create_rectangle(ax - 3, 220, ax + 3, 250, fill="#451a03", outline="")
            cv.create_polygon(ax - 18, 225, ax, 180, ax + 18, 225, fill="#15803d", outline="#052e16")
            cv.create_polygon(ax - 14, 205, ax, 165, ax + 14, 205, fill="#16a34a", outline="#052e16")

        def dibujar_caballo(x, y, color_bando, mirar_der=True):
            dir_x = 1 if mirar_der else -1
            cv.create_oval(x - 16, y, x + 16, y + 14, fill="#78350f", outline="#291509")
            cv.create_line(x - 11, y + 12, x - 13, y + 28, fill="#451a03", width=3)
            cv.create_line(x + 11, y + 12, x + 13, y + 28, fill="#451a03", width=3)
            cv.create_polygon(x + (10*dir_x), y + 4, x + (22*dir_x), y - 10, x + (16*dir_x), y + 10, fill="#78350f", outline="#291509")
            cv.create_rectangle(x - 5, y - 14, x + 5, y + 2, fill=color_bando, outline="#0f172a")
            cv.create_oval(x - 4, y - 22, x + 4, y - 14, fill="#94a3b8", outline="#0f172a")
            cv.create_line(x, y - 6, x + (34*dir_x), y - 16, fill="#f8fafc", width=2)

        cv.create_line(30, 260, 30, 195, fill="white", width=2)
        cv.create_polygon(30, 196, 62, 204, 30, 214, fill="#2563eb", outline="white")
        cv.create_line(w-30, 260, w-30, 195, fill="white", width=2)
        cv.create_polygon(w-30, 196, w-62, 204, w-30, 214, fill="#dc2626", outline="white")

        for cy in (265, 315, 365):
            dibujar_caballo(48, cy, "#2563eb", True)
            dibujar_caballo(w - 48, cy, "#dc2626", False)
        for sx, sy in ((98, 270), (118, 295), (95, 325), (122, 350), (98, 380), (120, 410)):
            _persona(cv, sx, sy, "#2563eb", casco=True, lanza=1, escudo=True)
        for sx, sy in ((w - 98, 270), (w - 118, 295), (w - 95, 325), (w - 122, 350), (w - 98, 380), (w - 120, 410)):
            _persona(cv, sx, sy, "#dc2626", casco=True, lanza=-1, escudo=True)

        cv.create_text(w//2, 24, text=f"BATALLA: {ter.upper()}", fill="#ff7b72", font=("DroidSerif", 11, "bold"))

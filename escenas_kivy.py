from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Triangle, Line, Ellipse

class EscudoPortada(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.redibujar, size=self.redibujar)

    def redibujar(self, *args):
        self.canvas.clear()
        cx, cy = self.center_x, self.center_y
        w, h = 96, 114
        with self.canvas:
            Color(0.11, 0.08, 0.05, 1)
            Rectangle(pos=(cx - w/2, cy - h*0.08), size=(w, h*0.54))
            Triangle(points=[cx - w/2, cy - h*0.08, cx + w/2, cy - h*0.08, cx, cy - h*0.52])
            Color(0.79, 0.63, 0.31, 1)
            Line(points=[cx - w/2, cy + h*0.46, cx + w/2, cy + h*0.46, cx + w/2, cy - h*0.08, cx, cy - h*0.52, cx - w/2, cy - h*0.08, cx - w/2, cy + h*0.46], width=2.2)
            Color(0.96, 0.94, 0.88, 1)
            Line(points=[cx - 26, cy + 26, cx - 14, cy - 16, cx, cy + 8, cx + 14, cy - 16, cx + 26, cy + 26], width=4.2)

class EscenaJuego(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tipo = "CIUDAD"
        self.titulo = "CIUDAD DE PRAVEN"
        self.bind(pos=self.redibujar, size=self.redibujar)

    def actualizar(self, tipo, titulo=""):
        self.tipo = tipo
        self.titulo = titulo
        self.redibujar()

    def redibujar(self, *args):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        with self.canvas:
            # Fondo según escena
            if self.tipo == "MANUAL_FINAL":
                Color(0.07, 0.055, 0.04, 1)
                Rectangle(pos=(x, y), size=(w, h))
                cx, cy = x + w/2, y + h*0.48
                Color(0.14, 0.10, 0.06, 1)
                Rectangle(pos=(cx - 38, cy - 10), size=(76, 46))
                Triangle(points=[cx - 38, cy - 10, cx + 38, cy - 10, cx, cy - 46])
                Color(0.79, 0.63, 0.31, 1)
                Line(points=[cx - 38, cy + 36, cx + 38, cy + 36, cx + 38, cy - 10, cx, cy - 46, cx - 38, cy - 10, cx - 38, cy + 36], width=2)
                # Pulgar dorado
                Color(0.22, 0.42, 0.68, 1)
                Rectangle(pos=(cx - 18, cy - 14), size=(12, 24))
                Color(0.92, 0.72, 0.24, 1)
                Rectangle(pos=(cx - 6, cy - 14), size=(22, 24))
                Rectangle(pos=(cx - 4, cy + 10), size=(9, 16))
                return

            if self.tipo in ("BATALLA", "ASEDIO"):
                Color(0.24, 0.25, 0.30, 1)
            elif self.tipo == "TABERNA":
                Color(0.18, 0.10, 0.05, 1)
            elif self.tipo == "CASTILLO":
                Color(0.14, 0.12, 0.12, 1)
            elif self.tipo == "ALDEA":
                Color(0.09, 0.28, 0.42, 1)
            else:
                Color(0.07, 0.16, 0.32, 1)
            Rectangle(pos=(x, y), size=(w, h))

            if self.tipo == "CIUDAD":
                # Luna/Sol y montañas verdes
                Color(0.95, 0.85, 0.25, 1)
                Ellipse(pos=(x + w*0.80, y + h*0.72), size=(18, 18))
                Color(0.12, 0.32, 0.14, 1)
                for i in range(6):
                    Triangle(points=[x + w*(i*0.18 - 0.05), y + h*0.24, x + w*(i*0.18 + 0.08), y + h*0.58, x + w*(i*0.18 + 0.22), y + h*0.24])
                # Suelo
                Color(0.16, 0.36, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.25))
                # Muralla marrón con almenas
                Color(0.45, 0.24, 0.10, 1)
                Rectangle(pos=(x + w*0.12, y + h*0.24), size=(w*0.76, h*0.24))
                for i in range(11):
                    Rectangle(pos=(x + w*(0.13 + i*0.068), y + h*0.48), size=(w*0.035, h*0.06))
                # Torres laterales con tejados rojos y torreón central
                for tx in (0.10, 0.82):
                    Color(0.45, 0.24, 0.10, 1)
                    Rectangle(pos=(x + w*tx, y + h*0.24), size=(w*0.08, h*0.40))
                    Color(0.68, 0.14, 0.14, 1)
                    Triangle(points=[x + w*(tx-0.01), y + h*0.64, x + w*(tx+0.09), y + h*0.64, x + w*(tx+0.04), y + h*0.78])
                Color(0.45, 0.24, 0.10, 1)
                Rectangle(pos=(x + w*0.43, y + h*0.24), size=(w*0.14, h*0.50))
                Color(0.68, 0.14, 0.14, 1)
                Triangle(points=[x + w*0.41, y + h*0.74, x + w*0.59, y + h*0.74, x + w*0.50, y + h*0.90])
                Color(0.12, 0.08, 0.05, 1)
                Rectangle(pos=(x + w*0.47, y + h*0.24), size=(w*0.06, h*0.16))
            elif self.tipo == "ALDEA":
                Color(0.14, 0.36, 0.16, 1)
                for i in range(5):
                    Triangle(points=[x + w*(i*0.22 - 0.05), y + h*0.24, x + w*(i*0.22 + 0.10), y + h*0.65, x + w*(i*0.22 + 0.25), y + h*0.24])
                Color(0.24, 0.44, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.26))
                for i in range(6):
                    cx_p = x + w*(0.14 + i*0.14)
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(cx_p - 16, y + h*0.25), size=(32, 20))
                    Color(0.62, 0.38, 0.14, 1)
                    Triangle(points=[cx_p - 20, y + h*0.25 + 20, cx_p + 20, y + h*0.25 + 20, cx_p, y + h*0.25 + 36])
            elif self.tipo == "CASTILLO":
                Color(0.48, 0.10, 0.10, 1)
                Rectangle(pos=(x, y), size=(w, h*0.30))
                # Columnas con antorchas y trono dorado
                for col_x in (0.16, 0.80):
                    Color(0.32, 0.32, 0.35, 1)
                    Rectangle(pos=(x + w*col_x, y + h*0.30), size=(w*0.04, h*0.56))
                    Color(0.95, 0.65, 0.15, 1)
                    Ellipse(pos=(x + w*col_x + 2, y + h*0.62), size=(10, 14))
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.45, y + h*0.30), size=(w*0.10, h*0.34))
            elif self.tipo == "TABERNA":
                Color(0.26, 0.14, 0.07, 1)
                Rectangle(pos=(x, y), size=(w, h*0.34))
                # Barra con jarras y mesas
                Color(0.46, 0.26, 0.12, 1)
                Rectangle(pos=(x + w*0.15, y + h*0.44), size=(w*0.70, 12))
                for j in range(8):
                    Color(0.85, 0.68, 0.20, 1)
                    Rectangle(pos=(x + w*(0.20 + j*0.08), y + h*0.56), size=(6, 8))
                for mx in (0.20, 0.72):
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(x + w*mx, y + h*0.16), size=(42, 10))
            elif self.tipo == "BATALLA":
                Color(0.22, 0.42, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.56))
                # Fila de pinos
                for i in range(11):
                    px = x + w*(0.06 + i*0.088)
                    Color(0.10, 0.28, 0.10, 1)
                    Triangle(points=[px - 10, y + h*0.56, px + 10, y + h*0.56, px, y + h*0.78])
                # Formación vertical aliados vs enemigos
                for r in range(4):
                    ry = y + h*(0.10 + r*0.11)
                    Color(0.18, 0.45, 0.78, 1)
                    Rectangle(pos=(x + w*0.08, ry), size=(14, 10))
                    Color(0.78, 0.18, 0.18, 1)
                    Rectangle(pos=(x + w*0.88, ry), size=(14, 10))
            elif self.tipo == "ASEDIO":
                Color(0.22, 0.34, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.32))
                Color(0.36, 0.36, 0.40, 1)
                Rectangle(pos=(x + w*0.10, y + h*0.32), size=(w*0.80, h*0.34))
                Color(0.26, 0.42, 0.65, 1)
                Rectangle(pos=(x + w*0.46, y + h*0.32), size=(w*0.08, h*0.50))

            Color(0.79, 0.63, 0.31, 1)
            Line(rectangle=(x + 1, y + 1, w - 2, h - 2), width=1.2)

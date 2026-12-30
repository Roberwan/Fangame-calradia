from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Triangle, Line, Ellipse

class EscudoPortada(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.redibujar, size=self.redibujar)

    def redibujar(self, *args):
        self.canvas.clear()
        cx, cy = self.center_x, self.center_y
        w, h = 110, 130
        with self.canvas:
            Color(0.79, 0.63, 0.31, 0.16)
            Ellipse(pos=(cx - w*0.85, cy - h*0.65), size=(w*1.7, h*1.3))
            Color(0.11, 0.08, 0.05, 1)
            Rectangle(pos=(cx - w/2, cy - h*0.08), size=(w, h*0.54))
            Triangle(points=[cx - w/2, cy - h*0.08, cx + w/2, cy - h*0.08, cx, cy - h*0.52])
            Color(0.79, 0.63, 0.31, 1)
            Line(points=[cx - w/2, cy + h*0.46, cx + w/2, cy + h*0.46, cx + w/2, cy - h*0.08, cx, cy - h*0.52, cx - w/2, cy - h*0.08, cx - w/2, cy + h*0.46], width=2.5)
            Color(0.96, 0.94, 0.88, 1)
            Line(points=[cx - 30, cy + 30, cx - 16, cy - 18, cx, cy + 10, cx + 16, cy - 18, cx + 30, cy + 30], width=4.6)

class HojaPorton(Widget):
    def __init__(self, lado="IZQ", **kwargs):
        super().__init__(**kwargs)
        self.lado = lado
        self.bind(pos=self.redibujar, size=self.redibujar)

    def redibujar(self, *args):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        with self.canvas:
            Color(0.20, 0.12, 0.06, 1)
            Rectangle(pos=(x, y), size=(w, h))
            Color(0.12, 0.07, 0.03, 1)
            for i in range(1, 5):
                lx = x + w * (i / 5.0)
                Line(points=[lx, y, lx, y + h], width=1.6)
            for by in (0.18, 0.50, 0.82):
                Color(0.15, 0.16, 0.18, 1)
                Rectangle(pos=(x, y + h * by - 8), size=(w, 16))
                Color(0.79, 0.63, 0.31, 1)
                for rx in (0.15, 0.45, 0.75):
                    Ellipse(pos=(x + w * rx, y + h * by - 3), size=(6, 6))
            Color(0.79, 0.63, 0.31, 1)
            Line(rectangle=(x + 1, y + 1, w - 2, h - 2), width=2.0)
            ax = x + w - 26 if self.lado == "IZQ" else x + 10
            Line(circle=(ax + 8, y + h * 0.50, 11), width=2.4)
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

    def _persona(self, px, py, col_ropa, col_casco=(0.75, 0.75, 0.78, 1), lanza=False, escudo=False):
        Color(*col_ropa)
        Rectangle(pos=(px - 4, py), size=(8, 13))
        Color(*col_casco)
        Ellipse(pos=(px - 3.5, py + 13), size=(7, 7))
        if lanza:
            Color(0.82, 0.76, 0.64, 1)
            Line(points=[px + 5, py, px + 5, py + 24], width=1.2)
        if escudo:
            Color(0.79, 0.63, 0.31, 1)
            Ellipse(pos=(px - 8, py + 3), size=(7, 9))

    def redibujar(self, *args):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        with self.canvas:
            if self.tipo == "MANUAL_FINAL":
                Color(0.07, 0.055, 0.04, 1)
                Rectangle(pos=(x, y), size=(w, h))
                cx, cy = x + w/2, y + h*0.48
                Color(0.14, 0.10, 0.06, 1)
                Rectangle(pos=(cx - 42, cy - 10), size=(84, 50))
                Triangle(points=[cx - 42, cy - 10, cx + 42, cy - 10, cx, cy - 50])
                Color(0.79, 0.63, 0.31, 1)
                Line(points=[cx - 42, cy + 40, cx + 42, cy + 40, cx + 42, cy - 10, cx, cy - 50, cx - 42, cy - 10, cx - 42, cy + 40], width=2.2)
                Color(0.22, 0.42, 0.68, 1)
                Rectangle(pos=(cx - 20, cy - 16), size=(13, 26))
                Color(0.92, 0.72, 0.24, 1)
                Rectangle(pos=(cx - 7, cy - 16), size=(24, 26))
                Rectangle(pos=(cx - 5, cy + 10), size=(10, 18))
                return

            fondos = {
                "BATALLA": (0.24, 0.25, 0.30, 1),
                "ASEDIO": (0.22, 0.20, 0.24, 1),
                "TABERNA": (0.18, 0.10, 0.05, 1),
                "CASTILLO": (0.14, 0.12, 0.12, 1),
                "ALDEA": (0.09, 0.28, 0.42, 1),
                "TORNEO": (0.16, 0.26, 0.42, 1),
                "GREMIO": (0.16, 0.12, 0.08, 1),
                "BODA": (0.24, 0.10, 0.16, 1),
                "REINO_PROPIO": (0.18, 0.14, 0.08, 1),
                "MERCADO_ESC": (0.12, 0.22, 0.34, 1),
            }
            Color(*fondos.get(self.tipo, (0.07, 0.16, 0.32, 1)))
            Rectangle(pos=(x, y), size=(w, h))

            if self.tipo == "CIUDAD":
                Color(0.95, 0.85, 0.25, 1)
                Ellipse(pos=(x + w*0.80, y + h*0.72), size=(18, 18))
                Color(0.12, 0.32, 0.14, 1)
                for i in range(6):
                    Triangle(points=[x + w*(i*0.18 - 0.05), y + h*0.24, x + w*(i*0.18 + 0.08), y + h*0.58, x + w*(i*0.18 + 0.22), y + h*0.24])
                Color(0.16, 0.36, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.25))
                Color(0.45, 0.24, 0.10, 1)
                Rectangle(pos=(x + w*0.12, y + h*0.24), size=(w*0.76, h*0.24))
                for i in range(11):
                    Rectangle(pos=(x + w*(0.13 + i*0.068), y + h*0.48), size=(w*0.035, h*0.06))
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
                self._persona(x + w*0.43, y + h*0.16, (0.72, 0.18, 0.18, 1), lanza=True)
                self._persona(x + w*0.57, y + h*0.16, (0.72, 0.18, 0.18, 1), lanza=True)
            elif self.tipo == "MERCADO_ESC":
                Color(0.32, 0.24, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.28))
                for i, col_t in enumerate([(0.72, 0.16, 0.16, 1), (0.16, 0.48, 0.22, 1), (0.18, 0.36, 0.68, 1)]):
                    px_t = x + w*(0.16 + i*0.28)
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(px_t, y + h*0.24), size=(w*0.18, h*0.22))
                    Color(*col_t)
                    Triangle(points=[px_t - 6, y + h*0.46, px_t + w*0.18 + 6, y + h*0.46, px_t + w*0.09, y + h*0.64])
                    Color(0.85, 0.68, 0.24, 1)
                    Ellipse(pos=(px_t + 8, y + h*0.26), size=(10, 10))
                    Ellipse(pos=(px_t + 22, y + h*0.26), size=(10, 10))
                    self._persona(px_t + w*0.09, y + h*0.14, col_t, (0.85, 0.68, 0.52, 1))
            elif self.tipo == "ALDEA":
                Color(0.14, 0.36, 0.16, 1)
                for i in range(5):
                    Triangle(points=[x + w*(i*0.22 - 0.05), y + h*0.24, x + w*(i*0.22 + 0.10), y + h*0.65, x + w*(i*0.22 + 0.25), y + h*0.24])
                Color(0.24, 0.44, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.26))
                for i in range(5):
                    cx_p = x + w*(0.14 + i*0.17)
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(cx_p - 16, y + h*0.25), size=(32, 20))
                    Color(0.62, 0.38, 0.14, 1)
                    Triangle(points=[cx_p - 20, y + h*0.25 + 20, cx_p + 20, y + h*0.25 + 20, cx_p, y + h*0.25 + 36])
                    self._persona(cx_p + 18, y + h*0.16, (0.45, 0.36, 0.24, 1), (0.85, 0.68, 0.52, 1))
            elif self.tipo == "CASTILLO":
                Color(0.48, 0.10, 0.10, 1)
                Rectangle(pos=(x, y), size=(w, h*0.30))
                for col_x in (0.16, 0.80):
                    Color(0.32, 0.32, 0.35, 1)
                    Rectangle(pos=(x + w*col_x, y + h*0.30), size=(w*0.04, h*0.56))
                    Color(0.95, 0.65, 0.15, 1)
                    Ellipse(pos=(x + w*col_x + 2, y + h*0.62), size=(10, 14))
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.45, y + h*0.30), size=(w*0.10, h*0.34))
                self._persona(x + w*0.50, y + h*0.32, (0.72, 0.14, 0.14, 1), (0.92, 0.76, 0.22, 1))
                self._persona(x + w*0.38, y + h*0.26, (0.25, 0.35, 0.55, 1), lanza=True)
                self._persona(x + w*0.62, y + h*0.26, (0.25, 0.35, 0.55, 1), lanza=True)
            elif self.tipo == "TABERNA":
                Color(0.26, 0.14, 0.07, 1)
                Rectangle(pos=(x, y), size=(w, h*0.34))
                self._persona(x + w*0.50, y + h*0.46, (0.65, 0.55, 0.42, 1), (0.85, 0.68, 0.52, 1))
                Color(0.46, 0.26, 0.12, 1)
                Rectangle(pos=(x + w*0.15, y + h*0.44), size=(w*0.70, 12))
                for j in range(8):
                    Color(0.85, 0.68, 0.20, 1)
                    Rectangle(pos=(x + w*(0.20 + j*0.08), y + h*0.56), size=(6, 8))
                for mx in (0.22, 0.74):
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(x + w*mx - 18, y + h*0.16), size=(38, 10))
                    self._persona(x + w*mx - 24, y + h*0.14, (0.22, 0.38, 0.52, 1), (0.85, 0.68, 0.52, 1))
                    self._persona(x + w*mx + 24, y + h*0.14, (0.52, 0.24, 0.22, 1), (0.85, 0.68, 0.52, 1))
            elif self.tipo == "BATALLA":
                Color(0.22, 0.42, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.56))
                for i in range(11):
                    px = x + w*(0.06 + i*0.088)
                    Color(0.10, 0.28, 0.10, 1)
                    Triangle(points=[px - 10, y + h*0.56, px + 10, y + h*0.56, px, y + h*0.78])
                for r in range(4):
                    ry = y + h*(0.08 + r*0.11)
                    self._persona(x + w*0.14, ry, (0.18, 0.45, 0.78, 1), lanza=True, escudo=True)
                    self._persona(x + w*0.22, ry, (0.18, 0.45, 0.78, 1), lanza=True)
                    self._persona(x + w*0.78, ry, (0.78, 0.18, 0.18, 1), lanza=True, escudo=True)
                    self._persona(x + w*0.86, ry, (0.78, 0.18, 0.18, 1), lanza=True)
            elif self.tipo == "ASEDIO":
                Color(0.22, 0.34, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.32))
                Color(0.36, 0.36, 0.40, 1)
                Rectangle(pos=(x + w*0.10, y + h*0.32), size=(w*0.80, h*0.34))
                Color(0.26, 0.42, 0.65, 1)
                Rectangle(pos=(x + w*0.46, y + h*0.32), size=(w*0.08, h*0.50))
                for fx in (0.24, 0.72):
                    Color(0.95, 0.45, 0.12, 0.9)
                    Ellipse(pos=(x + w*fx, y + h*0.64), size=(16, 22))
                for ax in (0.25, 0.38, 0.62, 0.75):
                    self._persona(x + w*ax, y + h*0.14, (0.18, 0.45, 0.78, 1), lanza=True, escudo=True)
            elif self.tipo == "TORNEO":
                Color(0.76, 0.64, 0.40, 1)
                Rectangle(pos=(x, y), size=(w, h*0.46))
                Color(0.45, 0.24, 0.10, 1)
                Rectangle(pos=(x + w*0.08, y + h*0.46), size=(w*0.84, h*0.22))
                for i, bc in enumerate([(0.72, 0.14, 0.14, 1), (0.16, 0.36, 0.72, 1), (0.16, 0.52, 0.22, 1), (0.79, 0.63, 0.31, 1)]):
                    bx = x + w*(0.16 + i*0.20)
                    Color(*bc)
                    Triangle(points=[bx - 12, y + h*0.68, bx + 12, y + h*0.68, bx, y + h*0.88])
                self._persona(x + w*0.38, y + h*0.16, (0.18, 0.45, 0.78, 1), (0.85, 0.85, 0.88, 1), lanza=True, escudo=True)
                self._persona(x + w*0.62, y + h*0.16, (0.78, 0.18, 0.18, 1), (0.85, 0.85, 0.88, 1), lanza=True, escudo=True)
            elif self.tipo == "GREMIO":
                Color(0.28, 0.22, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.30))
                Color(0.44, 0.26, 0.12, 1)
                Rectangle(pos=(x + w*0.18, y + h*0.30), size=(w*0.64, h*0.44))
                Color(0.65, 0.22, 0.12, 1)
                Triangle(points=[x + w*0.14, y + h*0.74, x + w*0.86, y + h*0.74, x + w*0.50, y + h*0.92])
                Color(0.95, 0.48, 0.12, 1)
                Ellipse(pos=(x + w*0.28, y + h*0.34), size=(18, 22))
                Color(0.79, 0.63, 0.31, 1)
                for bx in (0.56, 0.64, 0.72):
                    Rectangle(pos=(x + w*bx, y + h*0.30), size=(12, 15))
                self._persona(x + w*0.44, y + h*0.18, (0.52, 0.36, 0.18, 1), (0.85, 0.68, 0.52, 1))
            elif self.tipo == "BODA":
                Color(0.58, 0.12, 0.20, 1)
                Rectangle(pos=(x, y), size=(w, h*0.32))
                Color(0.79, 0.63, 0.31, 1)
                Line(circle=(x + w*0.50, y + h*0.58, 24), width=2.4)
                for fx in (0.22, 0.78):
                    Color(0.95, 0.75, 0.25, 1)
                    Ellipse(pos=(x + w*fx, y + h*0.66), size=(12, 16))
                self._persona(x + w*0.44, y + h*0.22, (0.18, 0.32, 0.58, 1), (0.92, 0.76, 0.22, 1))
                self._persona(x + w*0.56, y + h*0.22, (0.92, 0.88, 0.92, 1), (0.92, 0.76, 0.22, 1))
            elif self.tipo == "REINO_PROPIO":
                Color(0.42, 0.12, 0.12, 1)
                Rectangle(pos=(x, y), size=(w, h*0.28))
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.42, y + h*0.28), size=(w*0.16, h*0.44))
                Triangle(points=[x + w*0.40, y + h*0.72, x + w*0.60, y + h*0.72, x + w*0.50, y + h*0.90])
                self._persona(x + w*0.50, y + h*0.32, (0.79, 0.63, 0.31, 1), (0.98, 0.85, 0.25, 1))
                self._persona(x + w*0.30, y + h*0.22, (0.20, 0.42, 0.65, 1), lanza=True, escudo=True)
                self._persona(x + w*0.70, y + h*0.22, (0.20, 0.42, 0.65, 1), lanza=True, escudo=True)

            Color(0.79, 0.63, 0.31, 1)
            Line(rectangle=(x + 1, y + 1, w - 2, h - 2), width=1.2)

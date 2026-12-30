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

    def _cielo(self, x, y, w, h, c_arriba, c_abajo):
        Color(*c_arriba)
        Rectangle(pos=(x, y + h * 0.45), size=(w, h * 0.55))
        Color(*c_abajo)
        Rectangle(pos=(x, y), size=(w, h * 0.50))

    def _nube(self, nx, ny, esc=1.0):
        Color(0.95, 0.94, 0.90, 0.25)
        Ellipse(pos=(nx, ny), size=(28 * esc, 11 * esc))
        Ellipse(pos=(nx + 10 * esc, ny + 3 * esc), size=(24 * esc, 13 * esc))
        Ellipse(pos=(nx + 22 * esc, ny), size=(22 * esc, 10 * esc))

    def _antorcha(self, ax, ay):
        Color(0.32, 0.20, 0.10, 1)
        Rectangle(pos=(ax - 2, ay - 10), size=(4, 10))
        Color(0.98, 0.62, 0.14, 0.24)
        Ellipse(pos=(ax - 12, ay - 6), size=(24, 24))
        Color(0.98, 0.55, 0.12, 0.95)
        Ellipse(pos=(ax - 4, ay), size=(8, 12))
        Color(1.0, 0.90, 0.35, 1)
        Ellipse(pos=(ax - 2, ay + 2), size=(4, 7))

    def _arbol(self, tx, ty, esc=1.0):
        Color(0.28, 0.16, 0.08, 1)
        Rectangle(pos=(tx - 2 * esc, ty), size=(4 * esc, 10 * esc))
        Color(0.10, 0.30, 0.12, 1)
        Triangle(points=[tx - 11 * esc, ty + 8 * esc, tx + 11 * esc, ty + 8 * esc, tx, ty + 24 * esc])
        Color(0.16, 0.40, 0.16, 1)
        Triangle(points=[tx - 9 * esc, ty + 15 * esc, tx + 9 * esc, ty + 15 * esc, tx, ty + 30 * esc])

    def _estandarte(self, ex, ey, col_tela):
        Color(0.55, 0.42, 0.22, 1)
        Line(points=[ex, ey, ex, ey + 28], width=1.5)
        Color(*col_tela)
        Rectangle(pos=(ex + 1, ey + 14), size=(12, 13))
        Triangle(points=[ex + 1, ey + 14, ex + 13, ey + 14, ex + 7, ey + 9])
        Color(0.92, 0.78, 0.32, 1)
        Ellipse(pos=(ex + 5, ey + 18), size=(4, 4))

    def _persona(self, px, py, col_ropa, col_casco=(0.78, 0.78, 0.82, 1), lanza=False, escudo=False):
        Color(0, 0, 0, 0.30)
        Ellipse(pos=(px - 5, py - 2), size=(10, 4))
        Color(*col_ropa)
        Rectangle(pos=(px - 4, py + 2), size=(8, 12))
        Color(0.22, 0.16, 0.10, 1)
        Line(points=[px - 4, py + 6, px + 4, py + 6], width=1.2)
        Color(*col_casco)
        Ellipse(pos=(px - 3.5, py + 14), size=(7, 7))
        if lanza:
            Color(0.84, 0.78, 0.66, 1)
            Line(points=[px + 5, py, px + 5, py + 25], width=1.3)
            Color(0.88, 0.90, 0.94, 1)
            Triangle(points=[px + 3.5, py + 24, px + 6.5, py + 24, px + 5, py + 29])
        if escudo:
            Color(0.79, 0.63, 0.31, 1)
            Ellipse(pos=(px - 8, py + 4), size=(7, 9))
            Color(0.65, 0.16, 0.16, 1)
            Ellipse(pos=(px - 6.5, py + 6), size=(4, 5))

    def _caballo(self, cx, cy, col_cab=(0.38, 0.22, 0.12, 1), col_jinete=(0.20, 0.45, 0.78, 1)):
        Color(0, 0, 0, 0.30)
        Ellipse(pos=(cx - 10, cy - 2), size=(20, 4))
        Color(*col_cab)
        Rectangle(pos=(cx - 8, cy + 5), size=(16, 8))
        Triangle(points=[cx + 5, cy + 11, cx + 11, cy + 11, cx + 10, cy + 19])
        for lx in (-6, -2, 3, 6):
            Line(points=[cx + lx, cy, cx + lx, cy + 6], width=1.4)
        self._persona(cx - 1, cy + 11, col_jinete, lanza=True)
    def redibujar(self, *args):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        with self.canvas:
            if self.tipo == "MANUAL_FINAL":
                Color(0.07, 0.055, 0.04, 1)
                Rectangle(pos=(x, y), size=(w, h))
                cx, cy = x + w/2, y + h*0.48
                Color(0.79, 0.63, 0.31, 0.14)
                Ellipse(pos=(cx - 65, cy - 55), size=(130, 110))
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

            if self.tipo == "CIUDAD":
                self._cielo(x, y, w, h, (0.06, 0.16, 0.34, 1), (0.20, 0.38, 0.58, 1))
                Color(0.98, 0.88, 0.32, 0.25)
                Ellipse(pos=(x + w*0.77, y + h*0.67), size=(28, 28))
                Color(0.98, 0.88, 0.35, 1)
                Ellipse(pos=(x + w*0.80, y + h*0.72), size=(18, 18))
                self._nube(x + w*0.14, y + h*0.78, 1.1)
                self._nube(x + w*0.52, y + h*0.82, 0.9)
                Color(0.12, 0.26, 0.22, 1)
                for i in range(6):
                    Triangle(points=[x + w*(i*0.18 - 0.05), y + h*0.24, x + w*(i*0.18 + 0.08), y + h*0.62, x + w*(i*0.18 + 0.22), y + h*0.24])
                Color(0.16, 0.38, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.25))
                Color(0.46, 0.38, 0.26, 1)
                Triangle(points=[x + w*0.44, y + h*0.24, x + w*0.56, y + h*0.24, x + w*0.64, y, x + w*0.36, y])
                Color(0.42, 0.26, 0.14, 1)
                Rectangle(pos=(x + w*0.12, y + h*0.24), size=(w*0.76, h*0.24))
                for i in range(11):
                    Rectangle(pos=(x + w*(0.13 + i*0.068), y + h*0.48), size=(w*0.035, h*0.06))
                for tx in (0.10, 0.82):
                    Color(0.42, 0.26, 0.14, 1)
                    Rectangle(pos=(x + w*tx, y + h*0.24), size=(w*0.08, h*0.40))
                    Color(0.68, 0.14, 0.14, 1)
                    Triangle(points=[x + w*(tx-0.01), y + h*0.64, x + w*(tx+0.09), y + h*0.64, x + w*(tx+0.04), y + h*0.78])
                Color(0.42, 0.26, 0.14, 1)
                Rectangle(pos=(x + w*0.43, y + h*0.24), size=(w*0.14, h*0.50))
                Color(0.68, 0.14, 0.14, 1)
                Triangle(points=[x + w*0.41, y + h*0.74, x + w*0.59, y + h*0.74, x + w*0.50, y + h*0.90])
                Color(0.12, 0.08, 0.05, 1)
                Rectangle(pos=(x + w*0.47, y + h*0.24), size=(w*0.06, h*0.16))
                self._estandarte(x + w*0.35, y + h*0.48, (0.74, 0.16, 0.16, 1))
                self._estandarte(x + w*0.63, y + h*0.48, (0.74, 0.16, 0.16, 1))
                self._arbol(x + w*0.05, y + h*0.16, 0.9)
                self._arbol(x + w*0.95, y + h*0.16, 0.9)
                self._persona(x + w*0.42, y + h*0.12, (0.72, 0.18, 0.18, 1), lanza=True, escudo=True)
                self._persona(x + w*0.58, y + h*0.12, (0.72, 0.18, 0.18, 1), lanza=True, escudo=True)
                self._caballo(x + w*0.24, y + h*0.08, (0.34, 0.20, 0.10, 1), (0.22, 0.42, 0.72, 1))
            elif self.tipo == "MERCADO_ESC":
                self._cielo(x, y, w, h, (0.14, 0.28, 0.48, 1), (0.28, 0.46, 0.64, 1))
                self._nube(x + w*0.20, y + h*0.80, 1.0)
                Color(0.36, 0.28, 0.20, 1)
                Rectangle(pos=(x, y), size=(w, h*0.28))
                for i, col_t in enumerate([(0.72, 0.16, 0.16, 1), (0.16, 0.48, 0.22, 1), (0.18, 0.36, 0.68, 1)]):
                    px_t = x + w*(0.10 + i*0.30)
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(px_t, y + h*0.24), size=(w*0.22, h*0.22))
                    Color(*col_t)
                    Triangle(points=[px_t - 6, y + h*0.46, px_t + w*0.22 + 6, y + h*0.46, px_t + w*0.11, y + h*0.66])
                    for gx, gc in enumerate([(0.85, 0.68, 0.24, 1), (0.78, 0.22, 0.18, 1), (0.24, 0.62, 0.28, 1)]):
                        Color(*gc)
                        Ellipse(pos=(px_t + 6 + gx*14, y + h*0.26), size=(10, 10))
                    self._persona(px_t + w*0.11, y + h*0.12, col_t, (0.85, 0.68, 0.52, 1))
                self._persona(x + w*0.50, y + h*0.06, (0.55, 0.42, 0.24, 1), (0.85, 0.68, 0.52, 1))
            elif self.tipo == "ALDEA":
                self._cielo(x, y, w, h, (0.12, 0.32, 0.52, 1), (0.32, 0.54, 0.70, 1))
                self._nube(x + w*0.18, y + h*0.80, 1.1)
                self._nube(x + w*0.65, y + h*0.76, 0.85)
                Color(0.14, 0.36, 0.16, 1)
                for i in range(5):
                    Triangle(points=[x + w*(i*0.22 - 0.05), y + h*0.24, x + w*(i*0.22 + 0.10), y + h*0.65, x + w*(i*0.22 + 0.25), y + h*0.24])
                Color(0.24, 0.46, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.26))
                for i in range(4):
                    cx_p = x + w*(0.16 + i*0.22)
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(cx_p - 16, y + h*0.25), size=(32, 20))
                    Color(0.66, 0.44, 0.16, 1)
                    Triangle(points=[cx_p - 20, y + h*0.25 + 20, cx_p + 20, y + h*0.25 + 20, cx_p, y + h*0.25 + 36])
                    Color(0.18, 0.12, 0.08, 1)
                    Rectangle(pos=(cx_p - 4, y + h*0.25), size=(8, 12))
                    self._persona(cx_p + 18, y + h*0.12, (0.45, 0.36, 0.24, 1), (0.85, 0.68, 0.52, 1))
                self._arbol(x + w*0.05, y + h*0.18, 1.0)
                self._arbol(x + w*0.94, y + h*0.18, 1.0)
            elif self.tipo == "CASTILLO":
                self._cielo(x, y, w, h, (0.12, 0.10, 0.12, 1), (0.20, 0.16, 0.18, 1))
                Color(0.52, 0.10, 0.10, 1)
                Rectangle(pos=(x, y), size=(w, h*0.30))
                Color(0.79, 0.63, 0.31, 0.45)
                Line(points=[x, y + h*0.30, x + w, y + h*0.30], width=1.4)
                for col_x in (0.14, 0.30, 0.70, 0.86):
                    Color(0.32, 0.32, 0.36, 1)
                    Rectangle(pos=(x + w*col_x - 6, y + h*0.30), size=(12, h*0.58))
                    self._antorcha(x + w*col_x, y + h*0.64)
                self._estandarte(x + w*0.22, y + h*0.54, (0.72, 0.14, 0.14, 1))
                self._estandarte(x + w*0.78, y + h*0.54, (0.18, 0.36, 0.68, 1))
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.44, y + h*0.30), size=(w*0.12, h*0.36))
                Triangle(points=[x + w*0.43, y + h*0.66, x + w*0.57, y + h*0.66, x + w*0.50, y + h*0.82])
                self._persona(x + w*0.50, y + h*0.32, (0.72, 0.14, 0.14, 1), (0.95, 0.80, 0.24, 1))
                self._persona(x + w*0.36, y + h*0.22, (0.25, 0.35, 0.55, 1), lanza=True, escudo=True)
                self._persona(x + w*0.64, y + h*0.22, (0.25, 0.35, 0.55, 1), lanza=True, escudo=True)
            elif self.tipo == "TABERNA":
                self._cielo(x, y, w, h, (0.14, 0.08, 0.04, 1), (0.22, 0.13, 0.07, 1))
                self._antorcha(x + w*0.12, y + h*0.72)
                self._antorcha(x + w*0.88, y + h*0.72)
                Color(0.28, 0.15, 0.08, 1)
                Rectangle(pos=(x, y), size=(w, h*0.34))
                self._persona(x + w*0.50, y + h*0.46, (0.65, 0.55, 0.42, 1), (0.85, 0.68, 0.52, 1))
                Color(0.46, 0.26, 0.12, 1)
                Rectangle(pos=(x + w*0.15, y + h*0.44), size=(w*0.70, 12))
                for j in range(8):
                    Color(0.85, 0.68, 0.20, 1)
                    Rectangle(pos=(x + w*(0.20 + j*0.08), y + h*0.56), size=(6, 8))
                for bx in (0.06, 0.90):
                    Color(0.38, 0.22, 0.10, 1)
                    Ellipse(pos=(x + w*bx, y + h*0.34), size=(16, 22))
                for mx in (0.24, 0.74):
                    Color(0.46, 0.26, 0.12, 1)
                    Rectangle(pos=(x + w*mx - 18, y + h*0.16), size=(38, 10))
                    self._persona(x + w*mx - 24, y + h*0.12, (0.22, 0.38, 0.52, 1), (0.85, 0.68, 0.52, 1))
                    self._persona(x + w*mx + 24, y + h*0.12, (0.52, 0.24, 0.22, 1), (0.85, 0.68, 0.52, 1))
            elif self.tipo == "BATALLA":
                self._cielo(x, y, w, h, (0.22, 0.24, 0.30, 1), (0.36, 0.34, 0.38, 1))
                self._nube(x + w*0.25, y + h*0.80, 1.2)
                Color(0.20, 0.40, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.56))
                for i in range(11):
                    self._arbol(x + w*(0.06 + i*0.088), y + h*0.54, 0.85)
                self._estandarte(x + w*0.10, y + h*0.46, (0.18, 0.45, 0.78, 1))
                self._estandarte(x + w*0.88, y + h*0.46, (0.78, 0.18, 0.18, 1))
                for r in range(3):
                    ry = y + h*(0.08 + r*0.13)
                    self._persona(x + w*0.16, ry, (0.18, 0.45, 0.78, 1), lanza=True, escudo=True)
                    self._persona(x + w*0.25, ry, (0.18, 0.45, 0.78, 1), lanza=True)
                    self._persona(x + w*0.75, ry, (0.78, 0.18, 0.18, 1), lanza=True, escudo=True)
                    self._persona(x + w*0.84, ry, (0.78, 0.18, 0.18, 1), lanza=True)
                self._caballo(x + w*0.36, y + h*0.18, (0.36, 0.22, 0.12, 1), (0.18, 0.45, 0.78, 1))
                self._caballo(x + w*0.64, y + h*0.18, (0.22, 0.22, 0.24, 1), (0.78, 0.18, 0.18, 1))

            elif self.tipo == "ASEDIO":
                self._cielo(x, y, w, h, (0.20, 0.16, 0.22, 1), (0.38, 0.24, 0.20, 1))
                Color(0.22, 0.34, 0.18, 1)
                Rectangle(pos=(x, y), size=(w, h*0.32))
                Color(0.36, 0.36, 0.40, 1)
                Rectangle(pos=(x + w*0.10, y + h*0.32), size=(w*0.80, h*0.36))
                for i in range(12):
                    Rectangle(pos=(x + w*(0.11 + i*0.066), y + h*0.68), size=(w*0.032, h*0.06))
                Color(0.32, 0.20, 0.10, 1)
                Rectangle(pos=(x + w*0.44, y + h*0.32), size=(w*0.12, h*0.54))
                Color(0.26, 0.42, 0.65, 1)
                Rectangle(pos=(x + w*0.46, y + h*0.80), size=(w*0.08, h*0.08))
                for fx in (0.22, 0.74):
                    Color(0.95, 0.45, 0.12, 0.35)
                    Ellipse(pos=(x + w*fx - 6, y + h*0.60), size=(28, 32))
                    Color(0.98, 0.52, 0.14, 0.95)
                    Ellipse(pos=(x + w*fx, y + h*0.64), size=(16, 22))
                for ax in (0.20, 0.34, 0.66, 0.80):
                    self._persona(x + w*ax, y + h*0.12, (0.18, 0.45, 0.78, 1), lanza=True, escudo=True)
            elif self.tipo == "TORNEO":
                self._cielo(x, y, w, h, (0.14, 0.28, 0.48, 1), (0.28, 0.48, 0.68, 1))
                self._nube(x + w*0.22, y + h*0.82, 1.0)
                Color(0.76, 0.64, 0.40, 1)
                Rectangle(pos=(x, y), size=(w, h*0.46))
                Color(0.45, 0.24, 0.10, 1)
                Rectangle(pos=(x + w*0.08, y + h*0.46), size=(w*0.84, h*0.22))
                for i, bc in enumerate([(0.72, 0.14, 0.14, 1), (0.16, 0.36, 0.72, 1), (0.16, 0.52, 0.22, 1), (0.79, 0.63, 0.31, 1)]):
                    bx = x + w*(0.16 + i*0.20)
                    Color(*bc)
                    Triangle(points=[bx - 14, y + h*0.68, bx + 14, y + h*0.68, bx, y + h*0.90])
                self._persona(x + w*0.36, y + h*0.14, (0.18, 0.45, 0.78, 1), (0.85, 0.85, 0.88, 1), lanza=True, escudo=True)
                self._persona(x + w*0.64, y + h*0.14, (0.78, 0.18, 0.18, 1), (0.85, 0.85, 0.88, 1), lanza=True, escudo=True)
                self._caballo(x + w*0.20, y + h*0.08, (0.88, 0.86, 0.82, 1), (0.18, 0.45, 0.78, 1))
                self._caballo(x + w*0.80, y + h*0.08, (0.24, 0.18, 0.14, 1), (0.78, 0.18, 0.18, 1))
            elif self.tipo == "GREMIO":
                self._cielo(x, y, w, h, (0.14, 0.10, 0.08, 1), (0.24, 0.18, 0.12, 1))
                Color(0.28, 0.22, 0.16, 1)
                Rectangle(pos=(x, y), size=(w, h*0.30))
                Color(0.44, 0.26, 0.12, 1)
                Rectangle(pos=(x + w*0.16, y + h*0.30), size=(w*0.68, h*0.44))
                Color(0.65, 0.22, 0.12, 1)
                Triangle(points=[x + w*0.12, y + h*0.74, x + w*0.88, y + h*0.74, x + w*0.50, y + h*0.92])
                Color(0.95, 0.48, 0.12, 0.30)
                Ellipse(pos=(x + w*0.24, y + h*0.30), size=(26, 30))
                Color(0.95, 0.48, 0.12, 1)
                Ellipse(pos=(x + w*0.28, y + h*0.34), size=(18, 22))
                Color(0.79, 0.63, 0.31, 1)
                for bx in (0.56, 0.64, 0.72):
                    Rectangle(pos=(x + w*bx, y + h*0.30), size=(12, 15))
                self._persona(x + w*0.44, y + h*0.14, (0.52, 0.36, 0.18, 1), (0.85, 0.68, 0.52, 1))
                self._persona(x + w*0.62, y + h*0.12, (0.24, 0.38, 0.54, 1), (0.85, 0.68, 0.52, 1))
            elif self.tipo == "BODA":
                self._cielo(x, y, w, h, (0.22, 0.08, 0.16, 1), (0.34, 0.14, 0.24, 1))
                Color(0.58, 0.12, 0.20, 1)
                Rectangle(pos=(x, y), size=(w, h*0.32))
                Color(0.79, 0.63, 0.31, 1)
                Line(circle=(x + w*0.50, y + h*0.58, 24), width=2.4)
                Line(circle=(x + w*0.50, y + h*0.58, 29), width=1.1)
                self._antorcha(x + w*0.20, y + h*0.64)
                self._antorcha(x + w*0.80, y + h*0.64)
                self._estandarte(x + w*0.32, y + h*0.46, (0.79, 0.63, 0.31, 1))
                self._estandarte(x + w*0.68, y + h*0.46, (0.79, 0.63, 0.31, 1))
                self._persona(x + w*0.44, y + h*0.18, (0.18, 0.32, 0.58, 1), (0.92, 0.76, 0.22, 1))
                self._persona(x + w*0.56, y + h*0.18, (0.94, 0.90, 0.94, 1), (0.92, 0.76, 0.22, 1))
            elif self.tipo == "REINO_PROPIO":
                self._cielo(x, y, w, h, (0.18, 0.14, 0.08, 1), (0.28, 0.20, 0.12, 1))
                Color(0.42, 0.12, 0.12, 1)
                Rectangle(pos=(x, y), size=(w, h*0.28))
                self._antorcha(x + w*0.18, y + h*0.64)
                self._antorcha(x + w*0.82, y + h*0.64)
                self._estandarte(x + w*0.28, y + h*0.48, (0.79, 0.63, 0.31, 1))
                self._estandarte(x + w*0.72, y + h*0.48, (0.79, 0.63, 0.31, 1))
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.42, y + h*0.28), size=(w*0.16, h*0.44))
                Triangle(points=[x + w*0.40, y + h*0.72, x + w*0.60, y + h*0.72, x + w*0.50, y + h*0.90])
                self._persona(x + w*0.50, y + h*0.32, (0.79, 0.63, 0.31, 1), (0.98, 0.85, 0.25, 1))
                self._persona(x + w*0.30, y + h*0.18, (0.20, 0.42, 0.65, 1), lanza=True, escudo=True)
                self._persona(x + w*0.70, y + h*0.18, (0.20, 0.42, 0.65, 1), lanza=True, escudo=True)

            Color(0.79, 0.63, 0.31, 1)
            Line(rectangle=(x + 1, y + 1, w - 2, h - 2), width=1.2)

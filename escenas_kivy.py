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
        t = self.tipo
        with self.canvas:
            if t == "CIUDAD":
                self._cielo(x, y, w, h, (0.14, 0.25, 0.44, 1), (0.38, 0.56, 0.72, 1))
                self._nube(x + w*0.12, y + h*0.74, 1.1); self._nube(x + w*0.62, y + h*0.68, 0.9)
                Color(0.20, 0.34, 0.16, 1); Rectangle(pos=(x, y), size=(w, h*0.36))
                Color(0.36, 0.34, 0.31, 1); Rectangle(pos=(x + w*0.06, y + h*0.28), size=(w*0.88, h*0.34))
                Color(0.46, 0.43, 0.38, 1); Rectangle(pos=(x + w*0.22, y + h*0.30), size=(w*0.24, h*0.44))
                Rectangle(pos=(x + w*0.58, y + h*0.30), size=(w*0.22, h*0.38))
                for tx in (0.12, 0.26, 0.50, 0.74, 0.88):
                    Color(0.55, 0.52, 0.46, 1); Rectangle(pos=(x + w*tx, y + h*0.60), size=(w*0.05, h*0.08))
                Color(0.14, 0.09, 0.05, 1); Rectangle(pos=(x + w*0.42, y + h*0.28), size=(w*0.16, h*0.22))
                self._estandarte(x + w*0.32, y + h*0.74, (0.76, 0.56, 0.14, 1))
                self._arbol(x + w*0.09, y + h*0.16, 0.9); self._arbol(x + w*0.86, y + h*0.14, 1.0)
                self._persona(x + w*0.34, y + h*0.14, (0.22, 0.44, 0.75, 1), lanza=True, escudo=True)
                self._persona(x + w*0.62, y + h*0.15, (0.72, 0.22, 0.18, 1), lanza=True)
            elif t == "MERCADO_ESC":
                self._cielo(x, y, w, h, (0.28, 0.36, 0.48, 1), (0.64, 0.52, 0.36, 1))
                Color(0.45, 0.35, 0.24, 1); Rectangle(pos=(x, y), size=(w, h*0.42))
                for sx, col in ((0.08, (0.78, 0.22, 0.18, 1)), (0.40, (0.22, 0.52, 0.78, 1)), (0.70, (0.82, 0.62, 0.18, 1))):
                    Color(0.32, 0.19, 0.09, 1); Rectangle(pos=(x + w*sx, y + h*0.34), size=(w*0.24, h*0.12))
                    Color(*col); Triangle(points=[x + w*(sx-0.02), y + h*0.46, x + w*(sx+0.26), y + h*0.46, x + w*(sx+0.12), y + h*0.64])
                self._persona(x + w*0.20, y + h*0.20, (0.75, 0.65, 0.35, 1))
                self._persona(x + w*0.52, y + h*0.22, (0.24, 0.52, 0.34, 1), escudo=True)
                self._persona(x + w*0.82, y + h*0.18, (0.55, 0.25, 0.22, 1))
            elif t == "ARMERO":
                self._cielo(x, y, w, h, (0.14, 0.11, 0.09, 1), (0.26, 0.17, 0.11, 1))
                Color(0.22, 0.18, 0.15, 1); Rectangle(pos=(x, y), size=(w, h*0.40))
                self._antorcha(x + w*0.14, y + h*0.66); self._antorcha(x + w*0.86, y + h*0.66)
                Color(0.95, 0.45, 0.10, 0.35); Ellipse(pos=(x + w*0.40, y + h*0.28), size=(w*0.20, h*0.30))
                Color(0.18, 0.19, 0.22, 1); Rectangle(pos=(x + w*0.44, y + h*0.34), size=(w*0.12, h*0.09))
                Color(0.76, 0.78, 0.82, 1); Line(points=[x + w*0.18, y + h*0.58, x + w*0.18, y + h*0.84], width=3.5)
                Line(points=[x + w*0.30, y + h*0.58, x + w*0.30, y + h*0.84], width=3.5)
                Color(0.79, 0.63, 0.31, 1); Ellipse(pos=(x + w*0.66, y + h*0.56), size=(w*0.14, h*0.24))
                self._persona(x + w*0.35, y + h*0.22, (0.52, 0.22, 0.18, 1))
            elif t == "GREMIO":
                self._cielo(x, y, w, h, (0.16, 0.20, 0.28, 1), (0.34, 0.32, 0.28, 1))
                Color(0.28, 0.24, 0.20, 1); Rectangle(pos=(x, y), size=(w, h*0.42))
                Color(0.45, 0.29, 0.14, 1); Rectangle(pos=(x + w*0.18, y + h*0.36), size=(w*0.64, h*0.10))
                Color(0.86, 0.70, 0.25, 1); Ellipse(pos=(x + w*0.30, y + h*0.46), size=(w*0.12, h*0.08))
                Rectangle(pos=(x + w*0.52, y + h*0.46), size=(w*0.18, h*0.10))
                self._persona(x + w*0.25, y + h*0.24, (0.28, 0.42, 0.65, 1))
                self._persona(x + w*0.72, y + h*0.24, (0.62, 0.34, 0.18, 1))
            elif t == "TORNEO":
                self._cielo(x, y, w, h, (0.22, 0.36, 0.56, 1), (0.68, 0.56, 0.34, 1))
                Color(0.68, 0.54, 0.30, 1); Rectangle(pos=(x, y), size=(w, h*0.48))
                Color(0.32, 0.22, 0.14, 1); Rectangle(pos=(x, y + h*0.46), size=(w, h*0.16))
                for ex in (0.12, 0.36, 0.64, 0.88):
                    self._estandarte(x + w*ex, y + h*0.62, (0.78, 0.20, 0.18, 1))
                self._caballo(x + w*0.30, y + h*0.18, (0.32, 0.18, 0.10, 1), (0.20, 0.46, 0.78, 1))
                self._caballo(x + w*0.70, y + h*0.18, (0.18, 0.16, 0.16, 1), (0.78, 0.22, 0.18, 1))
            elif t == "TABERNA":
                self._cielo(x, y, w, h, (0.12, 0.08, 0.05, 1), (0.28, 0.16, 0.08, 1))
                Color(0.22, 0.12, 0.06, 1); Rectangle(pos=(x, y), size=(w, h*0.45))
                self._antorcha(x + w*0.15, y + h*0.68); self._antorcha(x + w*0.85, y + h*0.68)
                Color(0.45, 0.26, 0.12, 1); Rectangle(pos=(x + w*0.22, y + h*0.34), size=(w*0.56, h*0.14))
                Color(0.78, 0.54, 0.18, 1); Rectangle(pos=(x + w*0.34, y + h*0.48), size=(w*0.07, h*0.09))
                Rectangle(pos=(x + w*0.60, y + h*0.48), size=(w*0.07, h*0.09))
                self._persona(x + w*0.28, y + h*0.20, (0.62, 0.48, 0.26, 1))
                self._persona(x + w*0.72, y + h*0.20, (0.32, 0.52, 0.42, 1))
            elif t == "CASTILLO":
                self._cielo(x, y, w, h, (0.12, 0.18, 0.32, 1), (0.35, 0.42, 0.54, 1))
                Color(0.18, 0.30, 0.15, 1); Rectangle(pos=(x, y), size=(w, h*0.34))
                Color(0.32, 0.31, 0.30, 1); Rectangle(pos=(x + w*0.18, y + h*0.30), size=(w*0.64, h*0.46))
                Rectangle(pos=(x + w*0.36, y + h*0.55), size=(w*0.28, h*0.28))
                self._estandarte(x + w*0.48, y + h*0.83, (0.78, 0.62, 0.18, 1))
                self._persona(x + w*0.32, y + h*0.16, (0.65, 0.18, 0.18, 1), lanza=True, escudo=True)
                self._persona(x + w*0.68, y + h*0.16, (0.24, 0.42, 0.72, 1), lanza=True, escudo=True)
            elif t == "MAZMORRA":
                self._cielo(x, y, w, h, (0.07, 0.08, 0.10, 1), (0.16, 0.17, 0.19, 1))
                Color(0.18, 0.18, 0.20, 1); Rectangle(pos=(x, y), size=(w, h*0.38))
                self._antorcha(x + w*0.16, y + h*0.62); self._antorcha(x + w*0.84, y + h*0.62)
                Color(0.52, 0.54, 0.58, 1)
                for rx in (0.32, 0.41, 0.50, 0.59, 0.68):
                    Rectangle(pos=(x + w*rx, y + h*0.25), size=(w*0.03, h*0.52))
                self._persona(x + w*0.50, y + h*0.24, (0.72, 0.62, 0.32, 1))
            elif t == "BODA":
                self._cielo(x, y, w, h, (0.28, 0.14, 0.24, 1), (0.64, 0.36, 0.44, 1))
                Color(0.55, 0.14, 0.18, 1); Rectangle(pos=(x, y), size=(w, h*0.42))
                self._antorcha(x + w*0.18, y + h*0.66); self._antorcha(x + w*0.82, y + h*0.66)
                Color(0.88, 0.72, 0.26, 1); Line(circle=(x + w*0.50, y + h*0.68, min(w, h)*0.22), width=2.4)
                self._persona(x + w*0.43, y + h*0.24, (0.22, 0.42, 0.75, 1))
                self._persona(x + w*0.57, y + h*0.24, (0.94, 0.90, 0.92, 1))
            elif t == "ALDEA":
                self._cielo(x, y, w, h, (0.24, 0.42, 0.64, 1), (0.58, 0.74, 0.84, 1))
                self._nube(x + w*0.20, y + h*0.76, 1.0); self._nube(x + w*0.68, y + h*0.72, 0.85)
                Color(0.24, 0.44, 0.18, 1); Rectangle(pos=(x, y), size=(w, h*0.46))
                for hx in (0.16, 0.56):
                    Color(0.46, 0.30, 0.16, 1); Rectangle(pos=(x + w*hx, y + h*0.36), size=(w*0.22, h*0.18))
                    Color(0.76, 0.58, 0.22, 1); Triangle(points=[x + w*(hx-0.03), y + h*0.54, x + w*(hx+0.25), y + h*0.54, x + w*(hx+0.11), y + h*0.68])
                self._arbol(x + w*0.08, y + h*0.22, 1.0); self._arbol(x + w*0.90, y + h*0.20, 1.1)
                self._persona(x + w*0.46, y + h*0.20, (0.48, 0.38, 0.24, 1))
            elif t == "ENCUENTRO_MAPA":
                self._cielo(x, y, w, h, (0.18, 0.30, 0.48, 1), (0.48, 0.58, 0.68, 1))
                Color(0.28, 0.40, 0.20, 1); Rectangle(pos=(x, y), size=(w, h*0.46))
                Color(0.56, 0.44, 0.28, 1); Triangle(points=[x + w*0.34, y, x + w*0.66, y, x + w*0.56, y + h*0.46, x + w*0.44, y + h*0.46])
                self._arbol(x + w*0.12, y + h*0.24, 1.1); self._arbol(x + w*0.86, y + h*0.22, 1.0)
                self._caballo(x + w*0.32, y + h*0.16, (0.36, 0.22, 0.12, 1), (0.20, 0.46, 0.78, 1))
                self._caballo(x + w*0.68, y + h*0.16, (0.22, 0.20, 0.20, 1), (0.76, 0.24, 0.20, 1))
            elif t == "BATALLA":
                self._cielo(x, y, w, h, (0.26, 0.18, 0.18, 1), (0.54, 0.34, 0.26, 1))
                Color(0.24, 0.34, 0.16, 1); Rectangle(pos=(x, y), size=(w, h*0.48))
                self._estandarte(x + w*0.14, y + h*0.46, (0.20, 0.46, 0.78, 1))
                self._estandarte(x + w*0.86, y + h*0.46, (0.78, 0.20, 0.18, 1))
                for px in (0.18, 0.30, 0.42):
                    self._persona(x + w*px, y + h*0.16, (0.20, 0.46, 0.78, 1), lanza=True, escudo=True)
                for px in (0.58, 0.70, 0.82):
                    self._persona(x + w*px, y + h*0.16, (0.78, 0.20, 0.18, 1), lanza=True, escudo=True)
            elif t == "ASEDIO":
                self._cielo(x, y, w, h, (0.20, 0.14, 0.16, 1), (0.48, 0.26, 0.20, 1))
                Color(0.22, 0.30, 0.15, 1); Rectangle(pos=(x, y), size=(w, h*0.36))
                Color(0.36, 0.34, 0.32, 1); Rectangle(pos=(x + w*0.14, y + h*0.32), size=(w*0.72, h*0.44))
                Color(0.52, 0.32, 0.14, 1); Line(points=[x + w*0.34, y + h*0.18, x + w*0.42, y + h*0.76], width=2.8)
                Line(points=[x + w*0.66, y + h*0.18, x + w*0.58, y + h*0.76], width=2.8)
                self._antorcha(x + w*0.24, y + h*0.76); self._antorcha(x + w*0.76, y + h*0.76)
                self._persona(x + w*0.26, y + h*0.14, (0.20, 0.46, 0.78, 1), lanza=True, escudo=True)
                self._persona(x + w*0.74, y + h*0.14, (0.20, 0.46, 0.78, 1), lanza=True, escudo=True)
            elif t == "REINO_PROPIO":
                self._cielo(x, y, w, h, (0.18, 0.14, 0.10, 1), (0.42, 0.30, 0.16, 1))
                Color(0.44, 0.12, 0.14, 1); Rectangle(pos=(x, y), size=(w, h*0.40))
                Color(0.84, 0.66, 0.22, 1); Rectangle(pos=(x + w*0.42, y + h*0.36), size=(w*0.16, h*0.36))
                self._estandarte(x + w*0.24, y + h*0.52, (0.84, 0.66, 0.22, 1))
                self._estandarte(x + w*0.76, y + h*0.52, (0.84, 0.66, 0.22, 1))
                self._persona(x + w*0.50, y + h*0.22, (0.84, 0.66, 0.22, 1), escudo=True)
            else:
                self._cielo(x, y, w, h, (0.12, 0.10, 0.08, 1), (0.26, 0.20, 0.14, 1))
                Color(0.79, 0.63, 0.31, 0.85); Line(circle=(x + w*0.50, y + h*0.52, min(w, h)*0.30), width=2.2)
                self._estandarte(x + w*0.26, y + h*0.34, (0.76, 0.22, 0.18, 1))
                self._estandarte(x + w*0.74, y + h*0.34, (0.22, 0.46, 0.78, 1))
                self._persona(x + w*0.50, y + h*0.24, (0.84, 0.66, 0.22, 1), lanza=True, escudo=True)

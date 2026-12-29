from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Triangle, Line, Ellipse

COLORES_FACCION = {
    "Reino de Swadia": (0.85, 0.42, 0.12, 1),
    "Reino de Vaegirs": (0.72, 0.76, 0.80, 1),
    "Kanato Khergita": (0.58, 0.34, 0.68, 1),
    "Reino de los Nórdicos": (0.18, 0.48, 0.72, 1),
    "Reino de Rhodoks": (0.20, 0.56, 0.24, 1),
    "Sultanato Sarraní": (0.86, 0.72, 0.18, 1),
    "Reino del Jugador": (0.79, 0.63, 0.31, 1)
}

class EscudoPortada(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.redibujar, size=self.redibujar)

    def redibujar(self, *args):
        self.canvas.clear()
        cx, cy = self.center_x, self.center_y
        w = min(self.width * 0.44, 165)
        h = min(self.height * 0.80, 195)
        with self.canvas:
            Color(0.79, 0.63, 0.31, 0.22)
            Ellipse(pos=(cx - w*0.80, cy - h*0.68), size=(w*1.6, h*1.36))
            # Espadas cruzadas detrás del escudo
            Color(0.72, 0.75, 0.78, 1)
            Line(points=[cx - w*0.65, cy - h*0.48, cx + w*0.65, cy + h*0.52], width=3.2)
            Line(points=[cx + w*0.65, cy - h*0.48, cx - w*0.65, cy + h*0.52], width=3.2)
            Color(0.79, 0.63, 0.31, 1)
            Line(points=[cx - w*0.58, cy - h*0.35, cx - w*0.45, cy - h*0.48], width=3.0)
            Line(points=[cx + w*0.58, cy - h*0.35, cx + w*0.45, cy - h*0.48], width=3.0)
            # Cuerpo del escudo
            Color(0.12, 0.09, 0.06, 1)
            Rectangle(pos=(cx - w/2, cy - h*0.1), size=(w, h*0.55))
            Triangle(points=[cx - w/2, cy - h*0.1, cx + w/2, cy - h*0.1, cx, cy - h*0.55])
            # Cuarteles heráldicos
            Color(0.48, 0.10, 0.10, 1)
            Rectangle(pos=(cx - w/2 + 4, cy + h*0.18), size=(w/2 - 4, h*0.25))
            Color(0.12, 0.24, 0.42, 1)
            Rectangle(pos=(cx, cy + h*0.18), size=(w/2 - 4, h*0.25))
            # Borde y cruz de oro
            Color(0.84, 0.68, 0.34, 1)
            Line(points=[cx - w/2, cy + h*0.45, cx + w/2, cy + h*0.45, cx + w/2, cy - h*0.1, cx, cy - h*0.55, cx - w/2, cy - h*0.1, cx - w/2, cy + h*0.45], width=2.4)
            Line(points=[cx, cy + h*0.44, cx, cy - h*0.53], width=2.2)
            Line(points=[cx - w/2 + 2, cy + h*0.18, cx + w/2 - 2, cy + h*0.18], width=2.2)

class EscenaJuego(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tipo = "CIUDAD"
        self.faccion = "Reino de Swadia"
        self.bind(pos=self.redibujar, size=self.redibujar)

    def actualizar(self, tipo, faccion="Reino de Swadia"):
        self.tipo = tipo
        self.faccion = faccion
        self.redibujar()

    def redibujar(self, *args):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        col_fac = COLORES_FACCION.get(self.faccion, (0.79, 0.63, 0.31, 1))
        with self.canvas:
            # 1. Cielo
            if self.tipo in ("BATALLA", "ASEDIO"):
                Color(0.28, 0.10, 0.08, 1)
            elif self.tipo == "TABERNA":
                Color(0.13, 0.08, 0.05, 1)
            elif self.tipo == "CASTILLO":
                Color(0.14, 0.13, 0.18, 1)
            else:
                Color(0.11, 0.18, 0.26, 1)
            Rectangle(pos=(x, y), size=(w, h))

            # Sol/Luna y montañas en exteriores
            if self.tipo in ("CIUDAD", "ALDEA", "BATALLA", "ASEDIO"):
                Color(0.95, 0.85, 0.55, 0.85) if self.tipo in ("CIUDAD", "ALDEA") else Color(0.88, 0.32, 0.22, 0.8)
                Ellipse(pos=(x + w*0.80, y + h*0.68), size=(22, 22))
                Color(0.15, 0.17, 0.21, 1)
                Triangle(points=[x, y + h*0.32, x + w*0.28, y + h*0.64, x + w*0.55, y + h*0.32])
                Triangle(points=[x + w*0.42, y + h*0.32, x + w*0.74, y + h*0.68, x + w, y + h*0.32])

            # 2. Terreno
            if self.tipo == "TABERNA":
                Color(0.24, 0.15, 0.09, 1)
            elif self.tipo == "CASTILLO":
                Color(0.20, 0.19, 0.22, 1)
            elif self.tipo == "ALDEA":
                Color(0.16, 0.28, 0.14, 1)
            else:
                Color(0.19, 0.23, 0.15, 1)
            Rectangle(pos=(x, y), size=(w, h * 0.34))

            # 3. Elementos de cada escena
            if self.tipo == "CIUDAD":
                Color(0.32, 0.30, 0.27, 1)
                Rectangle(pos=(x + w*0.10, y + h*0.32), size=(w*0.80, h*0.36))
                for i in range(7):
                    Rectangle(pos=(x + w*(0.12 + i*0.112), y + h*0.68), size=(w*0.06, h*0.09))
                # Portón de madera
                Color(0.22, 0.14, 0.07, 1)
                Rectangle(pos=(x + w*0.45, y + h*0.32), size=(w*0.10, h*0.22))
                # Torreón y estandarte con color de la facción
                Color(0.26, 0.24, 0.22, 1)
                Rectangle(pos=(x + w*0.42, y + h*0.54), size=(w*0.16, h*0.30))
                Color(*col_fac)
                Triangle(points=[x + w*0.50, y + h*0.86, x + w*0.64, y + h*0.80, x + w*0.50, y + h*0.74])
            elif self.tipo == "ALDEA":
                for cx_off in (0.20, 0.48, 0.76):
                    Color(0.38, 0.27, 0.18, 1)
                    Rectangle(pos=(x + w*cx_off - 24, y + h*0.33), size=(48, 28))
                    Color(0.58, 0.40, 0.18, 1)
                    Triangle(points=[x + w*cx_off - 30, y + h*0.33 + 28, x + w*cx_off + 30, y + h*0.33 + 28, x + w*cx_off, y + h*0.33 + 52])
                # Árboles
                for tx in (0.08, 0.34, 0.63, 0.90):
                    Color(0.28, 0.18, 0.10, 1)
                    Rectangle(pos=(x + w*tx - 3, y + h*0.33), size=(6, 18))
                    Color(0.14, 0.36, 0.14, 1)
                    Ellipse(pos=(x + w*tx - 14, y + h*0.33 + 14), size=(28, 28))
            elif self.tipo in ("BATALLA", "ASEDIO"):
                for i in range(5):
                    Color(0.18, 0.42, 0.70, 1)
                    Ellipse(pos=(x + w*(0.10 + i*0.055), y + h*0.22), size=(16, 22))
                    Color(0.80, 0.80, 0.82, 1)
                    Line(points=[x + w*(0.11 + i*0.055), y + h*0.22, x + w*(0.14 + i*0.055), y + h*0.50], width=1.4)
                    Color(0.72, 0.16, 0.16, 1)
                    Ellipse(pos=(x + w*(0.62 + i*0.055), y + h*0.22), size=(16, 22))
                    Color(0.80, 0.80, 0.82, 1)
                    Line(points=[x + w*(0.63 + i*0.055), y + h*0.22, x + w*(0.60 + i*0.055), y + h*0.50], width=1.4)
            elif self.tipo == "CASTILLO":
                # Alfombra real y trono dorado
                Color(0.55, 0.10, 0.12, 1)
                Triangle(points=[x + w*0.32, y, x + w*0.68, y, x + w*0.54, y + h*0.34])
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.44, y + h*0.34), size=(w*0.12, h*0.44))
                Color(*col_fac)
                Rectangle(pos=(x + w*0.22, y + h*0.42), size=(w*0.08, h*0.36))
                Rectangle(pos=(x + w*0.70, y + h*0.42), size=(w*0.08, h*0.36))
            elif self.tipo == "TABERNA":
                # Chimenea encendida y mesas de madera
                Color(0.30, 0.26, 0.24, 1)
                Rectangle(pos=(x + w*0.40, y + h*0.34), size=(w*0.20, h*0.44))
                Color(0.95, 0.55, 0.15, 0.9)
                Ellipse(pos=(x + w*0.46, y + h*0.36), size=(26, 32))
                Color(0.36, 0.22, 0.11, 1)
                Rectangle(pos=(x + w*0.14, y + h*0.20), size=(54, 14))
                Rectangle(pos=(x + w*0.72, y + h*0.20), size=(54, 14))

            # Marco dorado doble
            Color(0.79, 0.63, 0.31, 1)
            Line(rectangle=(x + 1, y + 1, w - 2, h - 2), width=1.5)

from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Triangle, Line, Ellipse
from kivy.animation import Animation

class EscudoPortada(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.redibujar, size=self.redibujar)

    def redibujar(self, *args):
        self.canvas.clear()
        cx, cy = self.center_x, self.center_y
        w = min(self.width * 0.42, 160)
        h = min(self.height * 0.78, 190)
        with self.canvas:
            # Aura dorada exterior
            Color(0.79, 0.63, 0.31, 0.25)
            Ellipse(pos=(cx - w*0.75, cy - h*0.65), size=(w*1.5, h*1.3))
            # Cuerpo del escudo
            Color(0.14, 0.10, 0.07, 1)
            Rectangle(pos=(cx - w/2, cy - h*0.1), size=(w, h*0.55))
            Triangle(points=[cx - w/2, cy - h*0.1, cx + w/2, cy - h*0.1, cx, cy - h*0.55])
            # Cuarteles carmesí y azul real
            Color(0.45, 0.10, 0.10, 1)
            Rectangle(pos=(cx - w/2 + 4, cy + h*0.18), size=(w/2 - 4, h*0.25))
            Color(0.12, 0.22, 0.38, 1)
            Rectangle(pos=(cx, cy + h*0.18), size=(w/2 - 4, h*0.25))
            # Borde y cruz heráldica de oro
            Color(0.82, 0.66, 0.33, 1)
            Line(points=[cx - w/2, cy + h*0.45, cx + w/2, cy + h*0.45, cx + w/2, cy - h*0.1, cx, cy - h*0.55, cx - w/2, cy - h*0.1, cx - w/2, cy + h*0.45], width=2.2)
            Line(points=[cx, cy + h*0.44, cx, cy - h*0.53], width=2)
            Line(points=[cx - w/2 + 2, cy + h*0.18, cx + w/2 - 2, cy + h*0.18], width=2)

class EscenaJuego(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tipo = "CIUDAD"
        self.bind(pos=self.redibujar, size=self.redibujar)

    def actualizar(self, tipo):
        self.tipo = tipo
        self.redibujar()

    def redibujar(self, *args):
        self.canvas.clear()
        x, y, w, h = self.x, self.y, self.width, self.height
        with self.canvas:
            # Cielo según escena
            if self.tipo in ("BATALLA", "ASEDIO"):
                Color(0.24, 0.09, 0.08, 1)
            elif self.tipo == "TABERNA":
                Color(0.14, 0.09, 0.06, 1)
            elif self.tipo == "CASTILLO":
                Color(0.13, 0.12, 0.16, 1)
            else:
                Color(0.11, 0.16, 0.22, 1)
            Rectangle(pos=(x, y), size=(w, h))

            # Suelo / terreno
            if self.tipo == "TABERNA":
                Color(0.22, 0.14, 0.08, 1)
            elif self.tipo == "CASTILLO":
                Color(0.18, 0.17, 0.20, 1)
            elif self.tipo == "ALDEA":
                Color(0.16, 0.25, 0.13, 1)
            else:
                Color(0.18, 0.20, 0.14, 1)
            Rectangle(pos=(x, y), size=(w, h * 0.34))

            if self.tipo == "CIUDAD":
                Color(0.28, 0.26, 0.23, 1)
                Rectangle(pos=(x + w*0.12, y + h*0.32), size=(w*0.76, h*0.36))
                for i in range(6):
                    Rectangle(pos=(x + w*(0.14 + i*0.125), y + h*0.68), size=(w*0.07, h*0.09))
                # Torre central y estandarte dorado
                Rectangle(pos=(x + w*0.42, y + h*0.32), size=(w*0.16, h*0.52))
                Color(0.79, 0.63, 0.31, 1)
                Triangle(points=[x + w*0.50, y + h*0.84, x + w*0.62, y + h*0.79, x + w*0.50, y + h*0.74])
            elif self.tipo == "ALDEA":
                for cx_off in (0.22, 0.50, 0.76):
                    Color(0.36, 0.26, 0.17, 1)
                    Rectangle(pos=(x + w*cx_off - 24, y + h*0.33), size=(48, 30))
                    Color(0.52, 0.34, 0.16, 1)
                    Triangle(points=[x + w*cx_off - 30, y + h*0.33 + 30, x + w*cx_off + 30, y + h*0.33 + 30, x + w*cx_off, y + h*0.33 + 54])
            elif self.tipo in ("BATALLA", "ASEDIO"):
                # Escudos aliados (izquierda) vs enemigos (derecha)
                for i in range(4):
                    Color(0.18, 0.38, 0.62, 1)
                    Ellipse(pos=(x + w*(0.12 + i*0.06), y + h*0.24), size=(18, 24))
                    Color(0.68, 0.16, 0.16, 1)
                    Ellipse(pos=(x + w*(0.66 + i*0.06), y + h*0.24), size=(18, 24))
                Color(0.85, 0.78, 0.60, 1)
                Line(points=[x + w*0.22, y + h*0.42, x + w*0.50, y + h*0.58, x + w*0.76, y + h*0.38], width=1.4)
            elif self.tipo == "CASTILLO":
                Color(0.79, 0.63, 0.31, 1)
                Rectangle(pos=(x + w*0.44, y + h*0.34), size=(w*0.12, h*0.42))
                Color(0.55, 0.12, 0.12, 1)
                Rectangle(pos=(x + w*0.46, y + h*0.34), size=(w*0.08, h*0.34))
            elif self.tipo == "TABERNA":
                Color(0.95, 0.58, 0.18, 0.85)
                Ellipse(pos=(x + w*0.46, y + h*0.36), size=(28, 36))

            # Marco dorado fino alrededor de la escena
            Color(0.79, 0.63, 0.31, 1)
            Line(rectangle=(x + 1, y + 1, w - 2, h - 2), width=1.3)

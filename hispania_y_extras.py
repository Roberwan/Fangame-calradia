CIUDADES_HISPANIA = [
    {"ciudad": "Toledo", "aldea": "Illescas", "faccion": "Reino de Hispania", "barato": "Hierro", "caro": "Seda", "guarnicion": 26},
    {"ciudad": "Burgos", "aldea": "Covarrubias", "faccion": "Reino de Hispania", "barato": "Lana", "caro": "Especias", "guarnicion": 24},
    {"ciudad": "Málaga", "aldea": "Ronda", "faccion": "Reino de Hispania", "barato": "Pescado", "caro": "Herramientas", "guarnicion": 25},
]

CASTILLOS_HISPANIA = [
    {"castillo": "Castillo de Calatrava", "aldeas": ["Almagro", "Daimiel"]},
    {"castillo": "Castillo de Belmonte", "aldeas": ["Mota del Cuervo", "Osa de la Vega"]},
    {"castillo": "Castillo de Loarre", "aldeas": ["Ayerbe", "Bolea"]},
    {"castillo": "Castillo de Gibralfaro", "aldeas": ["Antequera", "Vélez-Málaga"]},
]

TROPAS_HISPANIA = {
    "Aldeano (Hispania)": {"cat": "reclutas", "costo": 10, "exp": 20, "opciones": ["Miliciano Hispano"]},
    "Miliciano Hispano": {"cat": "infanteria", "costo": 25, "exp": 45, "opciones": ["Almogávar", "Piquero de Tercio", "Ballestero Hispano", "Jinete de Jineta"]},
    "Almogávar": {"cat": "infanteria", "costo": 50, "exp": 85, "opciones": []},
    "Piquero de Tercio": {"cat": "infanteria", "costo": 60, "exp": 95, "opciones": []},
    "Ballestero Hispano": {"cat": "arqueros", "costo": 50, "exp": 85, "opciones": []},
    "Jinete de Jineta": {"cat": "caballeria", "costo": 70, "exp": 110, "opciones": ["Caballero de Calatrava"]},
    "Caballero de Calatrava": {"cat": "caballeria", "costo": 115, "exp": 160, "opciones": []},
}

LORES_HISPANIA = {
    "Toledo": "Rey Alfonso",
    "Burgos": "Conde Rodrigo de Vivar",
    "Málaga": "Duque Álvaro de Luna",
}

DAMAS_HISPANIA = {
    "Toledo": "Doña Isabel",
    "Burgos": "Doña Jimena",
    "Málaga": "Doña Urraca",
}

COMPANERO_GONZALO = {
    "nombre": "Gonzalo",
    "rol": "Maestre de Tercio",
    "costo": 320,
    "bono_skill": "tactica",
    "bono_val": 2,
    "historia": "Veterano de las fronteras de Toledo y Málaga, experto en formaciones de picas y acero templado.",
    "arma": "Espada Toledana",
    "armadura": "Cota de Malla Reforzada",
    "caballo": "Corcel Andaluz",
}
ESTANDARTES_DB = [
    "León Rampante de Oro (+5 Moral)",
    "Águila Bicéfala Imperial (+5 Moral)",
    "Cruz de Calatrava Carmesí (+5 Moral)",
    "Lobo Invernal de Plata (+5 Moral)",
    "Halcón de las Estepas (+5 Moral)",
    "Sol Dorado del Desierto (+5 Moral)",
]

PRETENDIENTES_DB = {
    "Reino de Swadia": "Lady Isolla de Suno",
    "Reino de los Nords": "Lethwin el Lejano",
    "Reino de Vaegir": "Príncipe Valdym el Bastardo",
    "Reino de Rhodok": "Lord Kastor de Veluca",
    "Kanato Khergit": "Dustum Khan",
    "Sultanato Sarraní": "Arwa la Perlada",
    "Reino de Hispania": "Infante Don Pelayo",
}

RECOMPENSAS_CABEZAS = [
    {"objetivo": "Gorgor el Sanguinario (Jefe Bandido)", "oro": 260, "fama": 18},
    {"objetivo": "Krag el Corsario del Norte", "oro": 310, "fama": 22},
    {"objetivo": "Malik el Saqueador de Dunas", "oro": 290, "fama": 20},
    {"objetivo": "Vargas el Renegado de Sierra Morena", "oro": 340, "fama": 25},
]

LIBROS_REFERENCIA = {
    "Tratado de Cirugía de Toledo": ("cirugia", 1, 320),
    "Manual de Ingeniería de Asedio": ("ingenieria", 1, 340),
    "Crónicas del Arte de la Guerra": ("tactica", 1, 350),
}

CLIMAS_CALRADIA = [
    {"nombre": "Despejado", "mult_arq": 1.0, "desc": "Cielo despejado y buena visibilidad."},
    {"nombre": "Lluvia Intensa", "mult_arq": 0.75, "desc": "Lluvia intensa (-25% puntería de arqueros)."},
    {"nombre": "Ventisca del Norte", "mult_arq": 0.70, "desc": "Nieve y viento (-30% arqueros)."},
    {"nombre": "Tormenta de Arena", "mult_arq": 0.72, "desc": "Polvo en el aire (-28% visibilidad)."},
]

CALIDADES_ARMERO = [
    ("Oxidado/Desgastado", 0.65, -2),
    ("Estándar", 1.0, 0),
    ("Obra Maestra Templada", 1.75, 4),
]

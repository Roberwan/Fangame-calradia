import random

LORES_POR_CIUDAD = {
    "Praven": "Rey Harlaus", "Suno": "Conde Klargus", "Uxkhal": "Conde Delinard", "Dhirim": "Conde Haringoth",
    "Sargoth": "Rey Ragnar", "Tihr": "Jarl Olaf", "Wercheg": "Jarl Harald",
    "Reyvadin": "Rey Yaroglek", "Curaw": "Boyardo Vuldrat", "Khudan": "Boyardo Naldera", "Rivacheg": "Boyardo Meriga",
    "Jelkala": "Rey Graveth", "Veluca": "Conde Matheas", "Yalen": "Conde Tribidan",
    "Tulga": "Sanjar Khan", "Halmar": "Asugan Noyan", "Narra": "Urumuda Noyan", "Ichamur": "Tonju Noyan",
    "Shariz": "Sultán Hakim", "Durquba": "Emir Nuwas", "Ahmerrad": "Emir Atis", "Bariyye": "Emir Lakhem"
}

DAMAS_POR_CIUDAD = {
    "Praven": "Lady Isolla (Hija de la Corte Swadiana)", "Suno": "Lady Tibal (Hija del Conde Klargus)",
    "Uxkhal": "Lady Elys (Sobrina del Rey Harlaus)", "Dhirim": "Lady Johanna",
    "Sargoth": "Lady Gudrun (Hija del Rey Ragnar)", "Tihr": "Lady Herjolf", "Wercheg": "Lady Thera",
    "Reyvadin": "Lady Tamara (Hija del Rey Yaroglek)", "Curaw": "Lady Katia", "Khudan": "Lady Nelag", "Rivacheg": "Lady Valka",
    "Jelkala": "Lady Brina (Hija del Rey Graveth)", "Veluca": "Lady Aneth", "Yalen": "Lady Gwenael",
    "Tulga": "Lady Yasmin (Hija de Sanjar Khan)", "Halmar": "Lady Chedina", "Narra": "Lady Dulua", "Ichamur": "Lady Mahraz",
    "Shariz": "Lady Sur (Hija del Sultán Hakim)", "Durquba": "Lady Ruha", "Ahmerrad": "Lady Zandina", "Bariyye": "Lady Qaleta"
}

REYES = ["Rey Harlaus", "Rey Ragnar", "Rey Yaroglek", "Rey Graveth", "Sanjar Khan", "Sultán Hakim"]

PRETENDIENTES = [
    {"nombre": "Lady Isolla de Suno", "faccion": "Reino de Swadia"},
    {"nombre": "Lethwin Horizonte Lejano", "faccion": "Reino de los Nords"},
    {"nombre": "Príncipe Valdym el Bastardo", "faccion": "Reino de Vaegir"},
    {"nombre": "Lord Kastor de Veluca", "faccion": "Reino de Rhodok"},
    {"nombre": "Dustum Khan", "faccion": "Kanato Khergit"},
    {"nombre": "Arwa la Perlada", "faccion": "Sultanato Sarraní"},
]

def generar_mision_lord(lord_nombre, ciudad_nombre, aldea_nombre, faccion):
    if lord_nombre in REYES:
        tipos_rey = [
            {"tipo": "CAZAR_BANDIDOS", "emisor": lord_nombre, "faccion": faccion,
             "titulo": f"Orden Real de {lord_nombre}: Purgar caminos de {ciudad_nombre}",
             "desc": f"{lord_nombre} te encomienda destruir una partida enemiga cerca de {ciudad_nombre} (420 denares +15 Relación).",
             "recompensa_oro": 420, "recompensa_rel": 15, "completada": False},
            {"tipo": "ENTREGAR_TROPAS", "emisor": lord_nombre, "faccion": faccion,
             "titulo": f"Leva Real de {lord_nombre}: Entregar 5 soldados entrenados",
             "desc": f"{lord_nombre} necesita refuerzos (5 soldados entrenados) para su campaña (350 denares +12 Relación).",
             "recompensa_oro": 350, "recompensa_rel": 12, "completada": False},
            {"tipo": "MENSAJE_DIPLOMATICO", "emisor": lord_nombre, "faccion": faccion,
             "titulo": f"Edicto Real de {lord_nombre}",
             "desc": f"Lleva el sello real de {lord_nombre} a otra ciudad de Calradia (240 denares +10 Relación).",
             "recompensa_oro": 240, "recompensa_rel": 10, "completada": False}
        ]
        return random.choice(tipos_rey)

    tipos_vasallo = [
        {"tipo": "CAZAR_BANDIDOS", "emisor": lord_nombre, "faccion": faccion,
         "titulo": f"Encargo de {lord_nombre}: Limpiar {ciudad_nombre}",
         "desc": f"{lord_nombre} paga 180 denares por derrotar saqueadores en la zona (+8 Relación).",
         "recompensa_oro": 180, "recompensa_rel": 8, "completada": False},
        {"tipo": "RECAUDAR_IMPUESTOS", "emisor": lord_nombre, "faccion": faccion,
         "titulo": f"Recaudar impuestos en {aldea_nombre} para {lord_nombre}",
         "desc": f"Ve a {aldea_nombre} y cobra los impuestos del señor (te quedas 90 denares +6 Relación).",
         "recompensa_oro": 90, "recompensa_rel": 6, "completada": False},
        {"tipo": "MENSAJE_DIPLOMATICO", "emisor": lord_nombre, "faccion": faccion,
         "titulo": f"Carta privada de {lord_nombre}",
         "desc": f"Viaja a otra ciudad para entregar una carta confidencial de {lord_nombre} (150 denares +7 Relación).",
         "recompensa_oro": 150, "recompensa_rel": 7, "completada": False}
    ]
    return random.choice(tipos_vasallo)

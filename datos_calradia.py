# datos_calradia.py
CREACION_PADRE = {
    "Un noble empobrecido": {
        "desc": "Creciste entre historias de honor. Empiezas con estandarte propio y respeto noble.",
        "stats": {"fuerza": 1, "agilidad": 0, "inteligencia": 1, "carisma": 2},
        "skills": {"liderazgo": 2, "tactica": 1, "persuasion": 1},
        "denares": 120, "renombre": 100, "honor": 5, "noble": True
    },
    "Un mercader ambulante": {
        "desc": "Recorriste caravanas aprendiendo el valor de cada denar y las rutas comerciales.",
        "stats": {"fuerza": 0, "agilidad": 0, "inteligencia": 2, "carisma": 2},
        "skills": {"comercio": 3, "liderazgo": 1, "orientacion": 1},
        "denares": 450, "renombre": 20, "honor": 0, "noble": False
    },
    "Un guerrero veterano": {
        "desc": "Tu padre te enseñó a sostener una espada antes de aprender a leer.",
        "stats": {"fuerza": 2, "agilidad": 1, "inteligencia": 0, "carisma": 1},
        "skills": {"golpe_contundente": 2, "tactica": 1, "liderazgo": 1},
        "denares": 160, "renombre": 35, "honor": 2, "noble": False
    },
    "Un cazador furtivo": {
        "desc": "Viviste oculto en los bosques rastreando presas y evitando a los guardabosques.",
        "stats": {"fuerza": 1, "agilidad": 2, "inteligencia": 1, "carisma": 0},
        "skills": {"rastreo": 3, "orientacion": 2, "saqueo": 1},
        "denares": 130, "renombre": 15, "honor": -1, "noble": False
    },
    "Un nómada de la estepa": {
        "desc": "Naciste sobre una silla de montar en las llanuras abiertas del este.",
        "stats": {"fuerza": 1, "agilidad": 2, "inteligencia": 0, "carisma": 1},
        "skills": {"orientacion": 2, "saqueo": 2, "tactica": 1},
        "denares": 150, "renombre": 20, "honor": 0, "noble": False
    },
    "Un ladrón": {
        "desc": "Te criaste en los callejones oscuros tomando lo que necesitabas para sobrevivir.",
        "stats": {"fuerza": 0, "agilidad": 3, "inteligencia": 1, "carisma": 0},
        "skills": {"saqueo": 3, "persuasion": 1, "rastreo": 1},
        "denares": 190, "renombre": 10, "honor": -5, "noble": False
    }
}

CREACION_INFANCIA = {
    "Paje en la corte de un noble": {"stats": {"carisma": 1, "fuerza": 1}, "skills": {"persuasion": 1, "liderazgo": 1}},
    "Aprendiz de herrero / artesano": {"stats": {"fuerza": 1, "inteligencia": 1}, "skills": {"ingenieria": 2, "comercio": 1}},
    "Ayudante en una tienda": {"stats": {"inteligencia": 1, "carisma": 1}, "skills": {"comercio": 2, "orientacion": 1}},
    "Chico de la calle": {"stats": {"agilidad": 2}, "skills": {"saqueo": 2, "rastreo": 1}},
    "Niño de la estepa": {"stats": {"fuerza": 1, "agilidad": 1}, "skills": {"orientacion": 2, "golpe_contundente": 1}}
}

CREACION_JUVENTUD = {
    "Escudero / Dama de compañía": {"stats": {"fuerza": 1, "carisma": 1}, "skills": {"liderazgo": 1, "golpe_contundente": 1, "persuasion": 1}},
    "Herrero": {"stats": {"fuerza": 2}, "skills": {"ingenieria": 2, "tactica": 1}},
    "Estudiante universitario": {"stats": {"inteligencia": 2}, "skills": {"cirugia": 3, "ingenieria": 1, "persuasion": 1}},
    "Trovador": {"stats": {"carisma": 2}, "skills": {"persuasion": 3, "liderazgo": 1}},
    "Buhonero / Mercader": {"stats": {"inteligencia": 1, "carisma": 1}, "skills": {"comercio": 2, "orientacion": 1}},
    "Cazador furtivo": {"stats": {"agilidad": 2}, "skills": {"rastreo": 2, "saqueo": 1}}
}

CREACION_MOTIVO = {
    "Venganza personal": {"stats": {"fuerza": 2}, "skills": {"golpe_contundente": 2}},
    "Ansia de poder y riqueza": {"stats": {"agilidad": 1, "carisma": 1}, "skills": {"saqueo": 1, "comercio": 1}},
    "Pérdida de un ser querido": {"stats": {"carisma": 2}, "skills": {"liderazgo": 1, "cirugia": 1}},
    "Expulsado de mi hogar": {"stats": {"fuerza": 1, "inteligencia": 1}, "skills": {"tactica": 1, "orientacion": 1}},
    "Ganas de aventura": {"stats": {"fuerza": 1, "agilidad": 1, "inteligencia": 1, "carisma": 1}, "skills": {"orientacion": 1}}
}

FACCIONES = {
    "Reino de Swadia": {"rey": "Rey Harlaus", "tropa_esp": "caballeria"},
    "Reino de los Nords": {"rey": "Rey Ragnar", "tropa_esp": "infanteria"},
    "Reino de Vaegir": {"rey": "Rey Yaroglek", "tropa_esp": "arqueros"},
    "Reino de Rhodok": {"rey": "Rey Graveth", "tropa_esp": "infanteria"},
    "Kanato Khergit": {"rey": "Sanjar Khan", "tropa_esp": "caballeria"},
    "Sultanato Sarraní": {"rey": "Sultán Hakim", "tropa_esp": "caballeria"},
}

LUGARES_INICIALES = [
    {"nombre": "Praven", "faccion": "Reino de Swadia", "aldea": "Aldea de Azgad", "barato": "Cerveza", "caro": "Hierro"},
    {"nombre": "Suno", "faccion": "Reino de Swadia", "aldea": "Aldea de Ruluns", "barato": "Aceite", "caro": "Especias"},
    {"nombre": "Uxkhal", "faccion": "Reino de Swadia", "aldea": "Aldea de Nomar", "barato": "Grano", "caro": "Seda"},
    {"nombre": "Dhirim", "faccion": "Reino de Swadia", "aldea": "Aldea de Amere", "barato": "Grano", "caro": "Sal"},
    {"nombre": "Sargoth", "faccion": "Reino de los Nords", "aldea": "Aldea de Kulum", "barato": "Lino", "caro": "Vino"},
    {"nombre": "Tihr", "faccion": "Reino de los Nords", "aldea": "Aldea de Haen", "barato": "Sal", "caro": "Aceite"},
    {"nombre": "Wercheg", "faccion": "Reino de los Nords", "aldea": "Aldea de Ruvar", "barato": "Sal", "caro": "Terciopelo"},
    {"nombre": "Reyvadin", "faccion": "Reino de Vaegir", "aldea": "Aldea de Uslum", "barato": "Lana", "caro": "Especias"},
    {"nombre": "Curaw", "faccion": "Reino de Vaegir", "aldea": "Aldea de Rebache", "barato": "Hierro", "caro": "Vino"},
    {"nombre": "Khudan", "faccion": "Reino de Vaegir", "aldea": "Aldea de Karindi", "barato": "Pieles", "caro": "Aceite"},
    {"nombre": "Rivacheg", "faccion": "Reino de Vaegir", "aldea": "Aldea de Fisdnar", "barato": "Seda", "caro": "Hierro"},
    {"nombre": "Jelkala", "faccion": "Reino de Rhodok", "aldea": "Aldea de Chelez", "barato": "Terciopelo", "caro": "Hierro"},
    {"nombre": "Veluca", "faccion": "Reino de Rhodok", "aldea": "Aldea de Fedner", "barato": "Vino", "caro": "Pieles"},
    {"nombre": "Yalen", "faccion": "Reino de Rhodok", "aldea": "Aldea de Ilvia", "barato": "Vino", "caro": "Sal"},
    {"nombre": "Tulga", "faccion": "Kanato Khergit", "aldea": "Aldea de Dusturil", "barato": "Especias", "caro": "Cerveza"},
    {"nombre": "Halmar", "faccion": "Kanato Khergit", "aldea": "Aldea de Peshmi", "barato": "Sal", "caro": "Terciopelo"},
    {"nombre": "Narra", "faccion": "Kanato Khergit", "aldea": "Aldea de Kedelke", "barato": "Lana", "caro": "Vino"},
    {"nombre": "Ichamur", "faccion": "Kanato Khergit", "aldea": "Aldea de Ada Kulun", "barato": "Pieles", "caro": "Hierro"},
    {"nombre": "Shariz", "faccion": "Sultanato Sarraní", "aldea": "Aldea de Ayn Assuadi", "barato": "Aceite", "caro": "Pieles"},
    {"nombre": "Durquba", "faccion": "Sultanato Sarraní", "aldea": "Aldea de Sekhtem", "barato": "Hierro", "caro": "Cerveza"},
    {"nombre": "Ahmerrad", "faccion": "Sultanato Sarraní", "aldea": "Aldea de Mawiti", "barato": "Hierro", "caro": "Seda"},
    {"nombre": "Bariyye", "faccion": "Sultanato Sarraní", "aldea": "Aldea de Iqbayl", "barato": "Sal", "caro": "Lana"},
]

PRECIOS_BASE = {
    "Grano": 30, "Cerveza": 50, "Sal": 80, "Lana": 90,
    "Hierro": 140, "Lino": 150, "Vino": 180, "Aceite": 220,
    "Pieles": 260, "Seda": 380, "Especias": 480, "Terciopelo": 650
}

COMPANEROS_DB = [
    {"nombre": "Jeremus", "rol": "Cirujano", "skill": "cirugia", "bonus": 3, "costo": 0, "odia": "Artimenner"},
    {"nombre": "Bunduk", "rol": "Ballestero", "skill": "tactica", "bonus": 2, "costo": 200, "odia": "Lezalit"},
    {"nombre": "Ymira", "rol": "Mercader", "skill": "comercio", "bonus": 3, "costo": 0, "odia": "Matheld"},
    {"nombre": "Alayen", "rol": "Caballero", "skill": "liderazgo", "bonus": 2, "costo": 300, "odia": "Marnid"},
    {"nombre": "Baheshtur", "rol": "Arquero a caballo", "skill": "orientacion", "bonus": 2, "costo": 400, "odia": "Katrin"},
    {"nombre": "Borcha", "rol": "Rastreador", "skill": "rastreo", "bonus": 3, "costo": 300, "odia": "Deshavi"},
    {"nombre": "Deshavi", "rol": "Exploradora", "skill": "rastreo", "bonus": 3, "costo": 0, "odia": "Borcha"},
    {"nombre": "Firentis", "rol": "Guerrero", "skill": "golpe_contundente", "bonus": 2, "costo": 0, "odia": "Nizar"},
    {"nombre": "Katrin", "rol": "Intendente", "skill": "comercio", "bonus": 2, "costo": 100, "odia": "Firentis"},
    {"nombre": "Klethi", "rol": "Saqueadora", "skill": "saqueo", "bonus": 3, "costo": 200, "odia": "Borcha"},
    {"nombre": "Lezalit", "rol": "Instructor", "skill": "tactica", "bonus": 3, "costo": 400, "odia": "Ymira"},
    {"nombre": "Marnid", "rol": "Comerciante", "skill": "comercio", "bonus": 3, "costo": 0, "odia": "Baheshtur"},
    {"nombre": "Matheld", "rol": "Escudera Nord", "skill": "liderazgo", "bonus": 2, "costo": 500, "odia": "Jeremus"},
    {"nombre": "Nizar", "rol": "Trovador", "skill": "persuasion", "bonus": 3, "costo": 300, "odia": "Firentis"},
    {"nombre": "Rolf", "rol": "Bandido Noble", "skill": "tactica", "bonus": 2, "costo": 300, "odia": "Bunduk"},
    {"nombre": "Artimenner", "rol": "Ingeniero", "skill": "ingenieria", "bonus": 4, "costo": 300, "odia": "Jeremus"},
]

ARBOL_TROPAS = {
    "Aldeano (Swadia)": {"reino": "Reino de Swadia", "cat": "reclutas", "costo": 10, "exp": 10, "opciones": ["Recluta Swadiano"]},
    "Aldeano (Nords)": {"reino": "Reino de los Nords", "cat": "reclutas", "costo": 10, "exp": 10, "opciones": ["Recluta Nord"]},
    "Aldeano (Vaegir)": {"reino": "Reino de Vaegir", "cat": "reclutas", "costo": 10, "exp": 10, "opciones": ["Recluta Vaegir"]},
    "Aldeano (Rhodok)": {"reino": "Reino de Rhodok", "cat": "reclutas", "costo": 10, "exp": 10, "opciones": ["Tribal Rhodok"]},
    "Aldeano (Khergit)": {"reino": "Kanato Khergit", "cat": "reclutas", "costo": 10, "exp": 10, "opciones": ["Tribal Khergit"]},
    "Aldeano (Sarraní)": {"reino": "Sultanato Sarraní", "cat": "reclutas", "costo": 10, "exp": 10, "opciones": ["Recluta Sarraní"]},

    "Recluta Swadiano": {"reino": "Reino de Swadia", "cat": "reclutas", "costo": 20, "exp": 20, "opciones": ["Miliciano Swadiano", "Escudero Swadiano"]},
    "Miliciano Swadiano": {"reino": "Reino de Swadia", "cat": "infanteria", "costo": 45, "exp": 40, "opciones": ["Sargento Swadiano", "Ballestero Swadiano"]},
    "Escudero Swadiano": {"reino": "Reino de Swadia", "cat": "caballeria", "costo": 70, "exp": 55, "opciones": ["Caballero Swadiano"]},
    "Sargento Swadiano": {"reino": "Reino de Swadia", "cat": "infanteria", "costo": 0, "exp": 0, "opciones": []},
    "Ballestero Swadiano": {"reino": "Reino de Swadia", "cat": "arqueros", "costo": 0, "exp": 0, "opciones": []},
    "Caballero Swadiano": {"reino": "Reino de Swadia", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},

    "Recluta Nord": {"reino": "Reino de los Nords", "cat": "reclutas", "costo": 20, "exp": 20, "opciones": ["Guerrero Nord", "Cazador Nord"]},
    "Guerrero Nord": {"reino": "Reino de los Nords", "cat": "infanteria", "costo": 55, "exp": 45, "opciones": ["Huscarle Nord"]},
    "Cazador Nord": {"reino": "Reino de los Nords", "cat": "arqueros", "costo": 45, "exp": 40, "opciones": ["Arquero Veterano Nord"]},
    "Huscarle Nord": {"reino": "Reino de los Nords", "cat": "infanteria", "costo": 0, "exp": 0, "opciones": []},
    "Arquero Veterano Nord": {"reino": "Reino de los Nords", "cat": "arqueros", "costo": 0, "exp": 0, "opciones": []},

    "Recluta Vaegir": {"reino": "Reino de Vaegir", "cat": "reclutas", "costo": 20, "exp": 20, "opciones": ["Infante Vaegir", "Arquero Vaegir"]},
    "Infante Vaegir": {"reino": "Reino de Vaegir", "cat": "infanteria", "costo": 55, "exp": 45, "opciones": ["Guardia Vaegir", "Caballero Vaegir"]},
    "Arquero Vaegir": {"reino": "Reino de Vaegir", "cat": "arqueros", "costo": 50, "exp": 40, "opciones": ["Tirador Vaegir"]},
    "Guardia Vaegir": {"reino": "Reino de Vaegir", "cat": "infanteria", "costo": 0, "exp": 0, "opciones": []},
    "Tirador Vaegir": {"reino": "Reino de Vaegir", "cat": "arqueros", "costo": 0, "exp": 0, "opciones": []},
    "Caballero Vaegir": {"reino": "Reino de Vaegir", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},
    "Tribal Rhodok": {"reino": "Reino de Rhodok", "cat": "reclutas", "costo": 20, "exp": 20, "opciones": ["Lancero Rhodok", "Ballestero Rhodok"]},
    "Lancero Rhodok": {"reino": "Reino de Rhodok", "cat": "infanteria", "costo": 50, "exp": 45, "opciones": ["Sargento Rhodok"]},
    "Ballestero Rhodok": {"reino": "Reino de Rhodok", "cat": "arqueros", "costo": 55, "exp": 45, "opciones": ["Francotirador Rhodok"]},
    "Sargento Rhodok": {"reino": "Reino de Rhodok", "cat": "infanteria", "costo": 0, "exp": 0, "opciones": []},
    "Francotirador Rhodok": {"reino": "Reino de Rhodok", "cat": "arqueros", "costo": 0, "exp": 0, "opciones": []},

    "Tribal Khergit": {"reino": "Kanato Khergit", "cat": "reclutas", "costo": 25, "exp": 20, "opciones": ["Escaramuzador Khergit", "Jinete Khergit"]},
    "Escaramuzador Khergit": {"reino": "Kanato Khergit", "cat": "caballeria", "costo": 55, "exp": 45, "opciones": ["Arquero a Caballo Khergit"]},
    "Jinete Khergit": {"reino": "Kanato Khergit", "cat": "caballeria", "costo": 65, "exp": 50, "opciones": ["Lancero Khergit"]},
    "Arquero a Caballo Khergit": {"reino": "Kanato Khergit", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},
    "Lancero Khergit": {"reino": "Kanato Khergit", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},

    "Recluta Sarraní": {"reino": "Sultanato Sarraní", "cat": "reclutas", "costo": 20, "exp": 20, "opciones": ["Soldado Sarraní", "Arquero Sarraní"]},
    "Soldado Sarraní": {"reino": "Sultanato Sarraní", "cat": "infanteria", "costo": 55, "exp": 45, "opciones": ["Guardia Sarraní", "Mameluco Sarraní"]},
    "Arquero Sarraní": {"reino": "Sultanato Sarraní", "cat": "arqueros", "costo": 50, "exp": 40, "opciones": ["Maestro Arquero Sarraní"]},
    "Guardia Sarraní": {"reino": "Sultanato Sarraní", "cat": "infanteria", "costo": 0, "exp": 0, "opciones": []},
    "Maestro Arquero Sarraní": {"reino": "Sultanato Sarraní", "cat": "arqueros", "costo": 0, "exp": 0, "opciones": []},
    "Mameluco Sarraní": {"reino": "Sultanato Sarraní", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},

    "Espadachín Mercenario": {"reino": "Mercenarios", "cat": "infanteria", "costo": 60, "exp": 45, "opciones": ["Espada Contratada"]},
    "Ballestero Mercenario": {"reino": "Mercenarios", "cat": "arqueros", "costo": 60, "exp": 45, "opciones": ["Ballestero Veterano Mercenario"]},
    "Caballería Mercenaria": {"reino": "Mercenarios", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},
    "Espada Contratada": {"reino": "Mercenarios", "cat": "infanteria", "costo": 0, "exp": 0, "opciones": []},
    "Ballestero Veterano Mercenario": {"reino": "Mercenarios", "cat": "arqueros", "costo": 0, "exp": 0, "opciones": []},
    "Cazarrecompensas": {"reino": "Mercenarios", "cat": "caballeria", "costo": 55, "exp": 40, "opciones": ["Jefe Esclavista"]},
    "Jefe Esclavista": {"reino": "Mercenarios", "cat": "caballeria", "costo": 0, "exp": 0, "opciones": []},
}

RECLUTA_POR_REINO = {
    "Reino de Swadia": "Aldeano (Swadia)",
    "Reino de los Nords": "Aldeano (Nords)",
    "Reino de Vaegir": "Aldeano (Vaegir)",
    "Reino de Rhodok": "Aldeano (Rhodok)",
    "Kanato Khergit": "Aldeano (Khergit)",
    "Sultanato Sarraní": "Aldeano (Sarraní)",
}
EQUIPO_CATALOGO = {
    "Espada Corta": {"slot": "arma", "bono": 2, "precio": 90},
    "Espada Bastarda": {"slot": "arma", "bono": 4, "precio": 220},
    "Gran Hacha de Guerra": {"slot": "arma", "bono": 6, "precio": 380},
    "Mandoble Maestro": {"slot": "arma", "bono": 8, "precio": 620},
    "Escudo Redondo": {"slot": "escudo", "bono": 2, "precio": 80},
    "Escudo de Lágrima": {"slot": "escudo", "bono": 4, "precio": 190},
    "Escudo Pavés Pesado": {"slot": "escudo", "bono": 6, "precio": 340},
    "Cota de Malla": {"slot": "armadura", "bono": 4, "precio": 260},
    "Armadura de Placas": {"slot": "armadura", "bono": 7, "precio": 580},
    "Coraza Real Dorada": {"slot": "armadura", "bono": 10, "precio": 950},
    "Caballo de Silla": {"slot": "montura", "bono": 2, "precio": 140},
    "Corcel de Guerra": {"slot": "montura", "bono": 5, "precio": 420},
    "Destrero Blindado": {"slot": "montura", "bono": 8, "precio": 780},
}

BOTIN_POSIBLE = [
    "Espada Corta", "Escudo Redondo", "Espada Bastarda",
    "Escudo de Lágrima", "Cota de Malla", "Caballo de Silla",
    "Gran Hacha de Guerra", "Escudo Pavés Pesado", "Armadura de Placas", "Corcel de Guerra"
]

COMPANERO_MAYO = {
    "nombre": "Mayo",
    "rol": "Coloso a Dos Manos",
    "costo": 0,
    "skill": "fuerza",
    "armas": ["Gran Hacha de Guerra", "Mandoble Maestro y Cota de Malla", "Hacha Colosal y Placas", "Hacha Legendaria de Calradia"],
    "rival": "Ninguno (Hermano de armas)",
    "frases": [
        "¡Hombre, Titi! Ya estaba tardando en verte por aquí. Dame algo pesado para partir escudos.",
        "Tranquilo, Titi, mientras yo siga en pie con mi hacha a dos manos, nadie va a tocar tu guardia.",
        "¡Así me gusta, Titi! Con este hierro nuevo no va a quedar ni el apuntador delante de nosotros."
    ]
}

FICHAS_COMPANEROS = {
    "Jeremus": {"skill": "cirugia", "armas": "Bastón de combate y túnica", "rival": "Artimenner / Matheld"},
    "Artimenner": {"skill": "ingenieria", "armas": "Espada corta, ballesta y escudo", "rival": "Jeremus / Klethi"},
    "Ymira": {"skill": "comercio", "armas": "Daga y escudo ligero", "rival": "Matheld / Lezalit"},
    "Borcha": {"skill": "tactica", "armas": "Arco corto, flechas y hacha", "rival": "Deshavi / Klethi"},
    "Deshavi": {"skill": "tactica", "armas": "Arco de caza y bastón", "rival": "Borcha / Rolf"},
    "Klethi": {"skill": "saqueo", "armas": "Cuchillos arrojadizos y daga", "rival": "Artimenner / Borcha"},
    "Lezalit": {"skill": "liderazgo", "armas": "Espada arming y cota de malla", "rival": "Ymira / Bunduk"},
    "Bunduk": {"skill": "tactica", "armas": "Ballesta pesada y pico de guerra", "rival": "Lezalit / Rolf"},
    "Firentis": {"skill": "liderazgo", "armas": "Espada larga, escudo y corcel", "rival": "Nizar / Katrin"},
    "Alayen": {"skill": "liderazgo", "armas": "Espada bastarda y lanza", "rival": "Marnid / Nizar"},
    "Matheld": {"skill": "liderazgo", "armas": "Hacha de guerra Nord y escudo", "rival": "Jeremus / Ymira"},
    "Baheshtur": {"skill": "tactica", "armas": "Arco Khergit, sable y corcel", "rival": "Katrin / Marnid"},
    "Rolf": {"skill": "cirugia", "armas": "Espada pesada y cuchillos", "rival": "Bunduk / Deshavi"},
    "Nizar": {"skill": "liderazgo", "armas": "Cimitarra, lanza y corcel", "rival": "Firentis / Alayen"},
    "Marnid": {"skill": "comercio", "armas": "Ballesta ligera y espada corta", "rival": "Alayen / Baheshtur"},
    "Katrin": {"skill": "comercio", "armas": "Espada corta y escudo redondo", "rival": "Firentis / Baheshtur"},
}

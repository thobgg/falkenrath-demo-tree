"""Tabellen für die spanische Fassung des Demo-Stammbaums: Familie Navarro aus Toledo (Stufe 1, nicht veröffentlicht).

Namen, Orte, Berufe, Konfession und Todesursachen sind übersetzt. Texte, Quellenmuster und die amerikanischen
Zusätze kommen aus der englischen Fassung (BASIS = 'en'). Enrique Navarro, Ana Robles, Guillermo, Carlos Navarro,
Dolores Vidal, Toledo, católico und carpintero stammen aus dem spanischen Film 1 (wtvideo/texte/es/film1.drehbuch).

Vereinfachungen: Jede Person trägt nur einen Nachnamen, wie im Film, nicht die in Spanien üblichen zwei. Alle sind
katholisch; den Gegensatz zum Paderborner Zweig gibt es nicht. Seit dem Dekret vom 9.2.1875 hat die kirchliche
Heirat bürgerliche Wirkung und wird ins Registro Civil eingetragen, daher wie in England nur eine Heirat. Spanien war
in beiden Weltkriegen neutral: Enrique dient 1916–1918 in Melilla, sein Bruder Guillermo stirbt dort am 27.10.1918
an der Grippe, der Gefallene von 1943 stirbt bei einem Unfall in Toledo. Sigüenza mit den Salinen von Imón steht für
Lüneburg. Der Auswandererhafen A Coruña ist nicht gegen Quellen geprüft.
"""

BASIS = "en"
DATEI = "navarro"
SPRACHE = "Spanish"
KOPFNOTIZ = ("Árbol de demostración de la familia Navarro.\n"
             "Derivado del árbol alemán de la familia Falkenrath, versión {version}. Personas y fechas inventadas. "
             "Datos e imágenes: CC0. Versión de trabajo, parte de las notas sigue en inglés.")
HEIRAT_ZUSAMMENLEGEN = True

NACHNAMEN = {
    "Falkenrath": "Navarro", "Rosskamp": "Robles", "Wichmann": "Vidal",
    "Mohwinkel": "Molina", "Oberlin": "Ortega", "Meyer": "Medina", "Wrede": "Rueda", "Oetzmann": "Ocaña",
    "Schulze": "Sánchez", "Ilgner": "Iglesias", "Krümmel": "Crespo", "Brammer": "Bravo", "Hagedorn": "Herrera",
    "Eggers": "Esteban", "Cordes": "Cortés", "Schnehage": "Serrano", "Riebesell": "Ribera", "Stegen": "Santos",
    "Harms": "Hernández", "Garbers": "García", "Ohlhoff": "Olmedo", "Lüders": "López", "Kleine": "Calvo",
    "Voss": "Vázquez", "Rathmann": "Ramos", "Wittkopf": "Villalba", "Behnke": "Benítez", "Marquardt": "Márquez",
    "Winkelmann": "Vicente", "Wulf": "Lobo", "Hinrichs": "Hidalgo", "Pohlmann": "Pozo", "Plate": "Prieto",
    "Hartmann": "Arroyo", "Müller": "Molinero", "Jürgens": "Jiménez", "Drewes": "Durán", "Meinecke": "Méndez",
    "Bruns": "Blanco", "Ebeling": "Escobar", "Marwede": "Marín", "Behrens": "Bermejo", "Brandes": "Bueno",
    "Gerdau": "Gil", "Rüther": "Ruiz", "Burmester": "Burgos", "Wiebe": "Vega", "Ahlers": "Aguado",
    "Timmermann": "Carpio", "Reese": "Rey", "Rabe": "Cuervo", "Dammann": "Díaz", "Wöhler": "Velasco",
    "Soltmann": "Salinas", "Bock": "Cabrera", "Peters": "Pérez", "Kass": "Casas", "Bartels": "Bartolomé",
    "Meyerhof": "Moreno", "Bostelmann": "Bosque", "Lange": "Lozano", "Tödter": "Toledano", "Kahle": "Calderón",
    "Gaede": "Gómez", "Klingebiel": "Clemente", "Kröger": "Cruz", "Hoops": "Hoyos", "Heitmann": "Heredia",
    "Sandvoss": "Sanz", "Neumann": "Nieto", "Thielbar": "Tejada", "Kruse": "Cruces", "Sandmann": "Sandoval",
    "Reinecke": "Reyes", "Lüdemann": "Luna", "Steinbach": "Peña", "Brinkmann": "Bermúdez",
    "Schröder": "Sastre", "Peemöller": "Pardo", "Niebuhr": "Nieves", "Könecke": "Conde", "Lühmann": "Lucena",
    # bleiben: Einwanderer und Amerikaner
    "Wolniak": "Wolniak", "Li": "Li", "Miller": "Miller", "Keller": "Keller", "Lindgren": "Lindgren",
    # nur bei Paten und Zeugen ohne Datensatz
    "Ahrens": "Arenas", "Bockelmann": "Bocanegra", "Bohlmann": "Bolaños", "Cohrs": "Corral", "Dierks": "Domínguez",
    "Dralle": "Delgado", "Füller": "Fuentes", "Heuer": "Hurtado", "Hogrefe": "Hoz", "Hoppe": "Hornero",
    "Kleeschulte": "Carrasco", "Lütkehaus": "Lucas", "Rüsing": "Rosales", "Schäfers": "Pastor", "Stöver": "Soto",
    "Söhl": "Sola", "Thies": "Tirado", "Tölle": "Toro", "Vollmer": "Valle", "Wiese": "Prado", "Wolters": "Valero",
}

VORNAMEN = {
    # Männer
    "Heinrich": "Enrique", "Johann": "Juan", "Friedrich": "Federico", "Wilhelm": "Guillermo", "Ernst": "Esteban",
    "Christoph": "Cristóbal", "Jürgen": "Julián", "Hans": "Ignacio", "Georg": "Jorge", "Hermann": "Fermín",
    "Ludwig": "Luis", "Carl": "Carlos", "August": "Agustín", "Hinrich": "Isidro", "Jonas": "Jonás",
    "Herbert": "Heriberto", "Otto": "Octavio", "Peter": "Pedro", "Günter": "Gonzalo", "Kurt": "Conrado",
    "Heinz": "Ramiro", "Christian": "Cristian", "Joachim": "Joaquín", "Wolfgang": "Lorenzo", "Michael": "Michael",
    "Werner": "Valentín", "Karl": "Carmelo", "Walter": "Vicente", "Gustav": "Gustavo", "Franz": "Francisco",
    "Anton": "Antonio", "Rudolf": "Rodolfo", "Frank": "Frank", "Paul": "Pablo", "Claus": "Nicolás",
    "Richard": "Ricardo", "Bernhard": "Bernardo", "Erich": "Eusebio", "Rainer": "Ramón", "Klaus": "Claudio",
    "Tobias": "Tobías", "Lukas": "Lucas", "Emil": "Emilio", "Tomasz": "Tomasz", "Leon": "Leo", "Florian": "Álvaro",
    "Bernd": "Benito", "Rolf": "Rodrigo", "Sven": "Sergio", "Holger": "Óscar", "Dirk": "Diego", "Dieter": "David",
    "Horst": "Horacio", "Manfred": "Manuel", "Robert": "Robert", "Albert": "Alberto", "Ernest": "Ernest",
    "Jacob": "Jacob", "Fritz": "Fede", "Gerhard": "Gerardo", "Helmut": "Hilario", "Ben": "Bruno",
    "Sebastian": "Sebastián", "Finn": "Hugo", "Jan": "Javier", "Torsten": "Tomás", "Wei": "Wei",
    "Andreas": "Andrés", "Joseph": "José", "Martin": "Martín",
    # Frauen
    "Anna": "Ana", "Sophie": "Sofía", "Dorothee": "Dorotea", "Catharine": "Catalina", "Wilhelmine": "Guillermina",
    "Charlotte": "Carlota", "Ilse": "Inés", "Louise": "Luisa", "Caroline": "Carolina", "Catharina": "Casilda",
    "Petra": "Petra", "Dorothea": "Dolores", "Marie": "Mariana", "Maria": "María", "Elisabeth": "Isabel",
    "Johanne": "Juana", "Ursula": "Úrsula", "Emma": "Emma", "Auguste": "Agustina", "Margarethe": "Margarita",
    "Hildegard": "Gregoria", "Elfriede": "Elvira", "Frieda": "Felisa", "Henriette": "Enriqueta", "Erna": "Esperanza",
    "Lea": "Laura", "Karin": "Carmen", "Renate": "Remedios", "Minna": "Manuela", "Friederike": "Federica",
    "Magdalena": "Magdalena", "Käthe": "Consuelo", "Gisela": "Gloria", "Hanna": "Rosario", "Julia": "Julia",
    "Gerda": "Pilar", "Irmgard": "Irene", "Gertrud": "Gertrudis", "Elise": "Elisa", "Martha": "Marta",
    "Luise": "Lucía", "Ilsabe": "Isabela", "Emilie": "Emilia", "Sabine": "Silvia", "Lina": "Rosa",
    "Helga": "Elena", "Nicole": "Nuria", "Mira": "Miriam", "Ida": "Adela", "Lena": "Lorena", "Nele": "Nerea",
    "Katja": "Cristina", "Emily": "Emily", "Ute": "Begoña", "Anke": "Ainhoa", "Susan": "Susan", "Andrea": "Andrea",
    "Hannelore": "Leonor", "Margarete": "Mercedes", "Ingrid": "Inmaculada", "Helen": "Helen", "Dorothy": "Dorothy",
    "Berta": "Berta", "Mathilde": "Matilde", "Birgit": "Beatriz", "Pauline": "Paulina", "Else": "Asunción",
    "Ruth": "Ruth", "Clara": "Clara", "Franziska": "Francisca", "Bertha": "Benita", "Hedwig": "Eduvigis",
    "Anneliese": "Amparo", "Katrin": "Montserrat", "Brigitte": "Brígida", "Sarah": "Sara", "Engel": "Ángela",
    "Margaretha": "Rita",
}

# Ort im Baum -> (Ort spanisch, Breite, Länge); Koordinaten von OpenStreetMap (Nominatim), Dezember 2026.
# Zweite Stufe wie im Film die Comunidad autónoma.
ORTE = {
    "Celle, Niedersachsen, Deutschland": ("Toledo, Castilla-La Mancha, España", 39.8559, -4.0243),
    "Eschede, Celle, Niedersachsen, Deutschland": ("Bargas, Castilla-La Mancha, España", 39.9393, -4.0202),
    "Beedenbostel, Celle, Niedersachsen, Deutschland": ("Olías del Rey, Castilla-La Mancha, España", 39.9447, -3.9873),
    "Hermannsburg, Celle, Niedersachsen, Deutschland": ("Sonseca, Castilla-La Mancha, España", 39.6798, -3.9776),
    "Wietze, Celle, Niedersachsen, Deutschland": ("Nambroca, Castilla-La Mancha, España", 39.7978, -3.9445),
    "Unterlüß, Celle, Niedersachsen, Deutschland": ("Burguillos de Toledo, Castilla-La Mancha, España", 39.7983, -3.9915),
    "Bergen, Celle, Niedersachsen, Deutschland": ("Mocejón, Castilla-La Mancha, España", 39.9382, -3.9168),
    "Winsen (Aller), Celle, Niedersachsen, Deutschland": ("Polán, Castilla-La Mancha, España", 39.7889, -4.1667),
    "Lüneburg, Niedersachsen, Deutschland": ("Sigüenza, Castilla-La Mancha, España", 41.0680, -2.6406),
    "Amelinghausen, Lüneburg, Niedersachsen, Deutschland": ("Imón, Castilla-La Mancha, España", 41.1613, -2.7343),
    "Dahlenburg, Lüneburg, Niedersachsen, Deutschland": ("Atienza, Castilla-La Mancha, España", 41.1992, -2.8702),
    "Uelzen, Niedersachsen, Deutschland": ("Talavera de la Reina, Castilla-La Mancha, España", 39.9522, -4.8902),
    "Bad Bevensen, Uelzen, Niedersachsen, Deutschland": ("Oropesa, Castilla-La Mancha, España", 39.9172, -5.1748),
    "Bienenbüttel, Uelzen, Niedersachsen, Deutschland": ("El Puente del Arzobispo, Castilla-La Mancha, España", 39.8020, -5.1711),
    "Ebstorf, Uelzen, Niedersachsen, Deutschland": ("Guadalupe, Extremadura, España", 39.4520, -5.3274),
    "Suderburg, Uelzen, Niedersachsen, Deutschland": ("Calera y Chozas, Castilla-La Mancha, España", 39.8815, -4.9786),
    "Hankensbüttel, Gifhorn, Niedersachsen, Deutschland": ("Illescas, Castilla-La Mancha, España", 40.1248, -3.8493),
    "Soltau, Heidekreis, Niedersachsen, Deutschland": ("Ávila, Castilla y León, España", 40.6572, -4.6627),
    "Hannover, Niedersachsen, Deutschland": ("Madrid, Comunidad de Madrid, España", 40.4168, -3.7035),
    "Braunschweig, Niedersachsen, Deutschland": ("Valladolid, Castilla y León, España", 41.6200, -4.7260),
    "Hamburg, Deutschland": ("Barcelona, Cataluña, España", 41.3826, 2.1771),
    "Bremen, Deutschland": ("A Coruña, Galicia, España", 43.3455, -8.4139),
    "Bremerhaven, Deutschland": ("A Coruña, Galicia, España", 43.3455, -8.4139),
    "Paderborn, Nordrhein-Westfalen, Deutschland": ("Cuenca, Castilla-La Mancha, España", 40.0661, -2.1314),
    "Delbrück, Paderborn, Nordrhein-Westfalen, Deutschland": ("Huete, Castilla-La Mancha, España", 40.1440, -2.6913),
    "Salzkotten, Paderborn, Nordrhein-Westfalen, Deutschland": ("Tarancón, Castilla-La Mancha, España", 40.0086, -3.0102),
    # nur I70 (gestorben 27.10.1918) und I21 (Dienst 1916–1918): Garnison Melilla
    "Cambrai, Nord, Frankreich": ("Melilla, España", 35.2919, -2.9409),
    "Langemark, Westflandern, Belgien": ("Melilla, España", 35.2919, -2.9409),
    # nur I24 (12.7.1943): Unfall in Toledo
    "Orjol, Russland": ("Toledo, Castilla-La Mancha, España", 39.8559, -4.0243),
    "Milwaukee, Wisconsin, USA": ("Milwaukee, Wisconsin, Estados Unidos", 43.0389, -87.9065),
    "Suzhou, Jiangsu, China": ("Suzhou, Jiangsu, China", 31.2989, 120.5853),
}
GEBAEUDE = {
    "Hof Nr. 1 (Mühle)": "El Molino", "Haus Nr. 7 (Schmiede)": "La Fragua",
    "Hof Nr. 3": "Casa de labor de la Iglesia", "Haus Nr. 12 (Häuslingshaus)": "Casa del jornalero",
}

BERUFE = {
    "Näherin": "costurera", "Landwirt": "labrador", "Dienstmagd": "criada", "Schmied": "herrero",
    "Verkäuferin": "dependienta", "Kaufmann": "comerciante", "Müller": "molinero", "Anbauer": "pegujalero",
    "Tischler": "carpintero", "Hofbesitzer": "propietario", "Handwerksmeister": "maestro artesano",
    "Lehrerin": "maestra", "Zimmermann": "carpintero de armar", "Informatiker": "informático",
    "Kontoristin": "oficinista", "Böttcher": "tonelero", "Halbhöfner": "aparcero", "Krüger": "mesonero",
    "Krankenschwester": "enfermera", "Sattler": "guarnicionero", "Kötner": "yuntero", "Elektriker": "electricista",
    "Salinenarbeiter": "trabajador de las salinas", "Salzsieder": "salinero",
    "Schuhmacher": "zapatero", "Holzhauer": "leñador", "Tagelöhner": "jornalero",
    "Bahnarbeiter": "peón ferroviario", "Ingenieur": "ingeniero", "Elektroniker": "técnico electrónico",
    "Lehrer": "maestro", "Gastwirt": "tabernero", "Häusling": "mozo de labranza", "Maurer": "albañil",
    "Leinweber": "tejedor", "Brinksitzer": "bracero", "Maschinenschlosser": "ajustador",
    "Erzieherin": "educadora infantil", "Teacher": "Teacher", "Schlosser": "cerrajero", "Stellmacher": "carretero",
    "Förster": "guarda forestal", "Schäfer": "pastor", "Vollhöfner": "labrador hacendado", "Kraftfahrer": "camionero",
    "Verwaltungsangestellter": "funcionario municipal", "Bahnbeamter": "empleado de ferrocarril",
    "Bauingenieur": "ingeniero de caminos", "Buchhändlerin": "librera", "Ärztin": "médica",
    "Zimmerer": "carpintero de armar", "Studentin": "estudiante", "Bibliothekarin": "bibliotecaria",
    "Kfz-Meister": "maestro mecánico", "Steuerfachangestellte": "asesora fiscal",
    "Dachdeckermeister": "maestro techador", "Nurse": "Nurse", "Floristin": "florista", "Konditorin": "pastelera",
    "Tischlermeister": "maestro carpintero", "Schneiderin": "modista", "Hausfrau": "sus labores",
    "Zollbeamter": "funcionario de aduanas", "Polizist": "policía municipal",
    "Bäckereifachverkäuferin": "dependienta de panadería", "Konditormeister": "maestro pastelero",
    "Buchhalterin": "contable", "Fernmeldegehilfin": "telefonista", "Schriftsetzer": "cajista",
    "Werkzeugmacher": "matricero", "Engineer": "Engineer", "Eisenbahner": "ferroviario",
    "Bäckermeister": "maestro panadero", "Landmaschinenhändler": "vendedor de maquinaria agrícola",
    "Zimmermannslehrling": "aprendiz de carpintero", "Postschaffner": "cartero",
    "Postbeamter": "funcionario de correos", "Machinist": "Machinist", "Brewery worker": "Brewery worker",
    "Hebamme": "comadrona", "Zimmermann, später Bauunternehmer": "carpintero de armar, después contratista de obras",
    "Zimmergeselle": "oficial carpintero", "Häusling und Tagelöhner": "mozo de labranza y jornalero",
    "Apothekerin": "farmacéutica", "Bürokauffrau": "administrativa",
    # nur bei Paten und Zeugen
    "Ackermann": "gañán", "Lokomotivführer": "maquinista",
}
STAND = {"Ehefrau": "esposa", "Jungfer": "doncella", "Haustochter": "hija de familia"}

RELIGION = {"evangelisch-lutherisch": ("católico", "católica"), "römisch-katholisch": ("católico", "católica")}

TODESURSACHEN = {
    "Lungenentzündung": "pulmonía", "Schlaganfall": "ictus", "Krebs": "cáncer", "Altersschwäche": "senectud",
    "Wassersucht": "hidropesía", "Herzinfarkt": "infarto", "Entkräftung": "debilidad", "Schlagfluss": "apoplejía",
    "Herzversagen": "insuficiencia cardíaca", "Nervenfieber": "fiebre tifoidea", "Scharlach": "escarlatina",
    "Tuberkulose": "tuberculosis", "Brustfieber": "pleuresía", "Herzschwäche": "debilidad cardíaca",
    "Keuchhusten": "tos ferina", "Masern": "sarampión", "Schwindsucht": "tisis", "Diphtherie": "difteria",
    "Brechdurchfall": "diarrea", "Auszehrung": "consunción", "Krämpfe": "convulsiones",
    "Lebensschwäche": "debilidad congénita", "gefallen": "muerto en campaña", "Folgen der Geburt": "sobreparto",
    "ertrunken": "ahogado", "Luftangriff": "accidente",
}
# Spanien war in beiden Weltkriegen neutral
PERSONEN = {"I70": {"DEAT.CAUS": "gripe"}, "I24": {"DEAT.CAUS": "accidente"}}

PATEN = {"Paten": "Padrinos", "Trauzeugen": "Testigos"}
ZU = "{beruf} en {ort}"
EHEFRAU_DES = "esposa de {name}, {beruf}"
BILDTITEL = "{name}, retrato"

FEST = {
    "Militär": "Militar", "(Pate)": "(padrino)", "(Patin)": "(madrina)",
}
# Ereignisse, deren englischer Text nicht zu Spanien passt
TEXTE = {
    "Kriegsdienst im Infanterie-Regiment 77": "Servicio militar en Melilla",
    "Reserve-Infanterie-Regiment 78": "Servicio militar en Melilla",
    "Mit der „Fulda“ des Norddeutschen Lloyd": "Desde A Coruña",
    "Ankunft mit der MS „Gripsholm“": "Llegada por Nueva York",
}

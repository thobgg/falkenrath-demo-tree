"""Tabellen für die spanische Fassung des Demo-Stammbaums: Familie Navarro aus Toledo (Stufe 2, nicht veröffentlicht).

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
    "Militärdienst": "Servicio militar", "Militär": "Militar", "(Pate)": "(padrino)", "(Patin)": "(madrina)",
}
# Ereignisse, deren englischer Text nicht zu Spanien passt
# Quellentitel: Pfarrbücher (libros sacramentales) und Registro Civil (seit 1871)
KIRCHENBUCH = "Parroquia de {ort}, {rc}{art} {zeit}"
STANDESAMT = "Registro Civil de {ort}, {art} {zeit}"
BUCHART = {"Taufen": "bautismos", "Trauungen": "matrimonios", "Begräbnisse": "defunciones", "Mischbuch": "libro mixto",
           "Konfirmationen": "confirmaciones", "Geburten": "nacimientos", "Heiraten": "matrimonios", "Tode": "defunciones"}
KONFESSION = {"ev.": "", "kath.": ""}

# Stufe 3: Autoren und Archive (Quellenliste im Film 2)
STELLEN = {
    "Ev.-luth. Kirchengemeinde {ort}": "Parroquia de {ort}",
    "Kath. Pfarrgemeinde {ort}": "Parroquia de {ort}",
    "Ev.-luth. Pfarramt {ort}": "Despacho parroquial de {ort}",
    "Standesamt {ort}": "Registro Civil de {ort}",
    "Kirchenbuchamt {ort}": "Archivo Diocesano, {ort}",
    "Kreisarchiv {ort}": "Archivo Comarcal de {ort}",
    "Pfarrarchiv {ort}": "Archivo parroquial de {ort}",
    "Stadtarchiv {ort}": "Archivo Municipal de {ort}",
}
ZUSATZ_TEXTE = {"Milwaukee County court records (invented)": "Archivo judicial del condado de Milwaukee (inventado)"}

TEXTE = {
    "Kriegsdienst im Infanterie-Regiment 77": "Servicio militar en Melilla",
    "Reserve-Infanterie-Regiment 78": "Servicio militar en Melilla",
    "Mit der „Fulda“ des Norddeutschen Lloyd": "Desde A Coruña",
    "Ankunft mit der MS „Gripsholm“": "Llegada por Nueva York",
    # Stufe 2: Texte, die im Film 2 lesbar sind (wtvideo/uebergabe/film2-baumtexte.md), und Notizen der Personen
    'Familienbibel Falkenrath': 'Biblia de la familia {f:Falkenrath}',
    'Familie Falkenrath': 'Familia {f:Falkenrath}',
    'Familienbesitz Falkenrath': 'Archivo de la familia {f:Falkenrath}',
    'Bibel, Hannover: Privilegierte Bibelanstalt, 1861 (Druck); Einträge handschriftlich': 'Biblia, Madrid, 1861 (impresa); anotaciones manuscritas',
    'Handschriftliche Einträge auf den Vorsatzblättern, begonnen 1862.': 'Anotaciones manuscritas en las guardas, comenzadas en 1862.',
    'Einträge wurden teils Jahre später nachgetragen; Daten mit Kirchenbuch/Standesamt abgleichen.': 'Algunas anotaciones se añadieron años después; cotejar las fechas con el libro parroquial y el Registro Civil.',
    'Pate in Abwesenheit (lebt seit 1888 in Milwaukee); bei der Taufe vertreten.': 'Padrino ausente (vive en Milwaukee desde 1888); representado en el bautismo.',
    'Schwester des Vaters': 'Hermana del padre',
    'Die Mutter der Kinder ist unbekannt, eine Heirat ist nicht belegt.': 'La madre de los hijos es desconocida; no consta ningún matrimonio.',
    'Leibniz Universität Hannover, Diplom 2010': 'Universidad Politécnica de Madrid, ingeniero de caminos 2010',
    'Hochzeit von Heinrich und Anna, 1924': 'Boda de {v:Heinrich} y {v:Anna}, 1924',
    'Clara reiste 1891 allein über Bremerhaven nach; getraut wurde in der deutschen Gemeinde St. Johannes.': '{v:Clara} lo siguió sola en 1891 por {o:Bremerhaven}; se casaron en Milwaukee.',
    'Erste Ehe von Wilhelm Falkenrath.': 'Primer matrimonio de {n:Wilhelm Falkenrath}.',
    'Kriegstrauung während eines Fronturlaubs.': 'Boda durante un permiso del servicio militar.',
    'Als Kind und Lehrling in der Mühle der Eltern.': 'De niño y de aprendiz en el molino de sus padres.',
    'Geselle in der Schmiede des Schwagers.': 'Oficial en la herrería de su cuñado.',
    'Holzhauer, zur Miete.': 'Leñador, de alquiler.',
    'Häusling, zur Miete.': 'Jornalero, de alquiler.',
    'Witwe, führte die Mühle mit einem Mühlenknecht fort.': 'Viuda; siguió con el molino con un mozo de molino.',
    'Hof 1861 gekauft.': 'Labranza comprada en 1861.',
    'Mühle 1865 gekauft.': 'Molino comprado en 1865.',
    'Müller; Mühle 1790 übernommen.': 'Molinero; se hizo cargo del molino en 1790.',
    'Nahm die Schmiede des Großvaters wieder in Betrieb.': 'Volvió a poner en marcha la herrería de su abuelo.',
    'Schmiede zur Heirat erworben.': 'Herrería adquirida al casarse.',
    'Übernahm den Hof nach dem Tod des Vaters.': 'Se hizo cargo de la labranza tras la muerte de su padre.',
    'Schmiede mit Wohnhaus': 'Herrería con vivienda',
    'Wassermühle mit Wohnhaus': 'Molino de agua con vivienda',
    'Vollhof': 'Labranza',
    'Vollhof mit 48 Morgen Acker und Wiesen': 'Labranza con 12 hectáreas de cultivo y prado',
    'Werkstatt und Wohnhaus Am Heiligen Kreuz': 'Taller y vivienda junto a la catedral',
    'Zog als Geselle von Eschede in die Stadt': 'Se trasladó como oficial de {o:Eschede} a la ciudad',
    'Blieb als jüngster Sohn in Eschede und übernahm die Anbauerstelle seines Vaters.': 'Se quedó en {o:Eschede} como hijo menor y se hizo cargo de la pequeña labranza de su padre.',
    'Blieb unverheiratet und lebte bis zuletzt im Elternhaus an der Ilmenau.': 'Permaneció soltero y vivió hasta el final en la casa paterna junto al Tajo.',
    'Bruder von Catharine Rosskamp geb. Behnke: Jonas stammt über zwei Linien von ihren Eltern ab (Ahnenschwund).': 'Hermano de {n:Catharine Rosskamp}, de soltera {f:Behnke}: {v:Jonas} desciende de sus padres por dos líneas (implexo).',
    'Ertrank beim Flößen auf der Aller. Unverheiratet.': 'Se ahogó en el Tajo. Soltero.',
    'Führte die Bäckerei Krümmel nach dem Tod des Schwiegervaters unter eigenem Namen weiter.': 'Tras la muerte de su suegro siguió con la panadería {f:Krümmel} con su propio nombre.',
    'Gefallen bei Orjol. Die Ehe blieb kinderlos.': 'Murió en un accidente en Toledo. El matrimonio no tuvo hijos.',
    'Gefallen zwei Wochen vor dem Waffenstillstand. Sein Bruder Heinrich hat die Nachricht nie verwunden.': 'Murió de gripe dos semanas antes del armisticio. Su hermano {v:Heinrich} nunca superó la noticia.',
    'Ging als Neunzehnjähriger nach Amerika und holte 1891 seine Verlobte nach.\nSein Bauunternehmen in Milwaukee bestand bis 1938.': 'Se fue a América a los diecinueve años y en 1891 hizo venir a su prometida.\nSu empresa constructora en Milwaukee existió hasta 1938.',
    'In der Familie „Ernie“. Blieb unverheiratet.': 'En la familia lo llamaban "Ernie". Permaneció soltero.',
    'Kam als junges Mädchen aus dem Paderborner Land als Dienstmagd nach Lüneburg; katholisch getauft, evangelisch getraut.': 'Llegó de joven desde la comarca de {o:Paderborn} a {o:Lüneburg} para servir como criada.',
    'Kam bei einem Luftangriff in den letzten Kriegstagen ums Leben.': 'Murió en un accidente en abril de 1945.',
    'Mit ihm beginnen die Einträge in der Familienbibel.': 'Con él comienzan las anotaciones de la Biblia familiar.',
    'Starb wenige Stunden nach der Geburt ihres Sohnes Dieter.': 'Murió pocas horas después del nacimiento de su hijo {v:Dieter}.',
    'Unverheiratet. Führte über Jahrzehnte die Familienchronik, aus der viele Angaben dieses Stammbaums stammen.': 'Soltera. Llevó durante décadas la crónica familiar, de la que proceden muchos datos de este árbol.',
    'Unverheiratet. Holte, so die Familienchronik, „halb Celle auf die Welt“.': 'Soltera. Según la crónica familiar, "trajo al mundo a medio {o:Celle}".',
    'Wanderte 1952 nach Amerika aus und kam zunächst bei Walter Falkenrath unter, dem Vetter seines Vaters,\ndessen Familie seit 1888 in Milwaukee lebte.': 'Emigró a América en 1952 y se alojó primero en casa de {n:Walter Falkenrath}, primo de su padre,\ncuya familia vivía en Milwaukee desde 1888.',
    'Ältester bekannter Träger des Namens. Seine Frau wird in den Taufeinträgen der Kinder nicht genannt.': 'El portador más antiguo conocido del apellido. Su mujer no se nombra en las partidas de bautismo de los hijos.',
    'Übernahm 1931 das Gasthaus „Zum Allerkrug“ seines Vaters.': 'En 1931 se hizo cargo de la posada de su padre.',
    'Übernahm 1956 die Tischlerei seines Vaters.\nIn der Familie erzählt man, er habe jede Schublade im Haus selbst gebaut.': 'En 1956 se hizo cargo de la carpintería de su padre.\nEn la familia cuentan que hizo él mismo cada cajón de la casa.',
    'Urkundensammlung Familie Falkenrath': 'Documentos de la familia {f:Falkenrath}',
    'verschiedene Standesämter und Pfarrämter': 'Varios registros civiles y parroquias',
    'Stammbuch mit Eintragungen von Heirat, Geburten der Kinder und kirchlicher Trauung.': 'Libro de familia con el matrimonio y los nacimientos de los hijos.',
    # Stufe 3: Archive
    'Diözesanarchiv Paderborn (erfunden)': 'Archivo Diocesano de {o:Paderborn} (inventado)',
    'Personenstandsarchiv Hamburg (erfunden)': 'Archivo del Registro Civil de {o:Hamburg} (inventado)',
    'KirchenbuchDigital (erfundenes Online-Archiv)': 'LibrosParroquialesEnLinea (archivo en línea inventado)',
    'Heimatverein Eschede, Archiv': 'Asociación de historia local de {o:Eschede}, archivo',
}

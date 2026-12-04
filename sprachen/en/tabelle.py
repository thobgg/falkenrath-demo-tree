"""Tabellen für die englische Fassung des Demo-Stammbaums: Familie Hartley aus Shropshire.

Die Familie Falkenrath aus der Lüneburger Heide wird zur Familie Hartley von der walisischen Grenze. Kennungen,
Daten und Verwandtschaften bleiben; Namen, Orte, Berufe, Quellen und Texte werden ersetzt. Die Namen Hartley,
Henry, Charles, William, Mary Webb und Dorothy Fenn sowie Ludlow stammen aus dem englischen Einführungsfilm.

In TEXTE stehen Platzhalter: {n:Hans Jürgen Stöver} wird der übersetzte Name, {v:Heinrich} ein Vorname,
{f:Falkenrath} ein Nachname, {o:Celle} der Ortsname, {b:Schmied} der Beruf.
"""

DATEI = "hartley"
SPRACHE = "English"
KOPFNOTIZ = ("Demo family tree of the Hartley family.\n"
             "Derived from the German demo tree of the Falkenrath family, version {version}. "
             "All persons and dates are invented. Data and pictures: CC0.")

NACHNAMEN = {
    "Falkenrath": "Hartley", "Rosskamp": "Webb", "Wichmann": "Fenn",
    "Mohwinkel": "Morris", "Oberlin": "Overton", "Meyer": "Meredith", "Wrede": "Wright", "Oetzmann": "Oakley",
    "Schulze": "Sheldon", "Ilgner": "Ingram", "Krümmel": "Crump", "Brammer": "Bromley", "Hagedorn": "Hawthorn",
    "Eggers": "Edwards", "Cordes": "Corfield", "Schnehage": "Snead", "Riebesell": "Ridley", "Stegen": "Stokes",
    "Harms": "Harris", "Garbers": "Gardner", "Ohlhoff": "Oldfield", "Lüders": "Lloyd", "Kleine": "Kellett",
    "Voss": "Vaughan", "Rathmann": "Radnor", "Wittkopf": "Whitcombe", "Behnke": "Benbow", "Marquardt": "Marston",
    "Winkelmann": "Wilding", "Wulf": "Wolfe", "Hinrichs": "Hinton", "Pohlmann": "Poole", "Plate": "Platt",
    "Hartmann": "Hammond", "Müller": "Mills", "Jürgens": "Jennings", "Drewes": "Drew", "Meinecke": "Mainwaring",
    "Bruns": "Brown", "Ebeling": "Evans", "Marwede": "Marlow", "Behrens": "Bennett", "Brandes": "Brand",
    "Gerdau": "Gittins", "Rüther": "Rigby", "Burmester": "Burgess", "Wiebe": "Wickstead", "Ahlers": "Allen",
    "Timmermann": "Timmins", "Reese": "Rees", "Rabe": "Raven", "Dammann": "Davies", "Wöhler": "Woolley",
    "Soltmann": "Salter", "Bock": "Buck", "Peters": "Peters", "Kass": "Cass", "Bartels": "Bartlett",
    "Meyerhof": "Meyrick", "Bostelmann": "Boswell", "Lange": "Long", "Tödter": "Tudor", "Kahle": "Cale",
    "Gaede": "Gough", "Klingebiel": "Clinton", "Kröger": "Croft", "Hoops": "Hopkins", "Heitmann": "Heath",
    "Sandvoss": "Sandford", "Neumann": "Newman", "Thielbar": "Thurlow", "Kruse": "Crewe", "Sandmann": "Sanders",
    "Reinecke": "Reynolds", "Lüdemann": "Ludlam", "Steinbach": "Stanbrook", "Brinkmann": "Bamber",
    "Schröder": "Sherwood", "Peemöller": "Pemberton", "Niebuhr": "Newbury", "Könecke": "Kenyon", "Lühmann": "Lowe",
    # bleiben: Einwanderer und Amerikaner
    "Wolniak": "Wolniak", "Li": "Li", "Miller": "Miller", "Keller": "Keller", "Lindgren": "Lindgren",
    # nur bei Paten und Zeugen ohne Datensatz
    "Ahrens": "Arnold", "Bockelmann": "Bickerton", "Bohlmann": "Bolton", "Cohrs": "Cole", "Dierks": "Dicken",
    "Dralle": "Drury", "Füller": "Fuller", "Heuer": "Hayward", "Hogrefe": "Hodges", "Hoppe": "Hope",
    "Kleeschulte": "Catterall", "Lütkehaus": "Leeming", "Rüsing": "Rishton", "Schäfers": "Shepherd",
    "Stöver": "Stockton", "Söhl": "Sale", "Thies": "Tisdale", "Tölle": "Tootell", "Vollmer": "Vernon",
    "Wiese": "Weaver", "Wolters": "Walters",
}

VORNAMEN = {
    # Männer
    "Heinrich": "Henry", "Johann": "John", "Friedrich": "Frederick", "Wilhelm": "William", "Ernst": "Ernest",
    "Christoph": "Christopher", "Jürgen": "Edward", "Hans": "James", "Georg": "George", "Hermann": "Humphrey",
    "Ludwig": "Lewis", "Carl": "Charles", "August": "Arthur", "Hinrich": "Harry", "Jonas": "Jonathan",
    "Herbert": "Herbert", "Otto": "Owen", "Peter": "Peter", "Günter": "Gordon", "Kurt": "Kenneth", "Heinz": "Harold",
    "Christian": "Christian", "Joachim": "Josiah", "Wolfgang": "Roger", "Michael": "Michael", "Werner": "Vernon",
    "Karl": "Cecil", "Walter": "Walter", "Gustav": "Gilbert", "Franz": "Francis", "Anton": "Anthony",
    "Rudolf": "Ralph", "Frank": "Frank", "Paul": "Paul", "Claus": "Nicholas", "Richard": "Richard",
    "Bernhard": "Bernard", "Erich": "Eric", "Rainer": "Raymond", "Klaus": "Colin", "Tobias": "Toby", "Lukas": "Luke",
    "Emil": "Elliot", "Tomasz": "Tomasz", "Leon": "Leo", "Florian": "Fraser", "Bernd": "Barry", "Rolf": "Roland",
    "Sven": "Sean", "Holger": "Howard", "Dirk": "Derek", "Dieter": "Dennis", "Horst": "Horace", "Manfred": "Malcolm",
    "Robert": "Robert", "Albert": "Albert", "Ernest": "Ernest", "Jacob": "Jacob", "Fritz": "Fred",
    "Gerhard": "Gerald", "Helmut": "Hubert", "Ben": "Ben", "Sebastian": "Sebastian", "Finn": "Finn", "Jan": "Ian",
    "Torsten": "Trevor", "Wei": "Wei", "Andreas": "Andrew", "Joseph": "Joseph", "Martin": "Martin",
    # Frauen
    "Anna": "Mary", "Sophie": "Sophia", "Dorothee": "Dorcas", "Catharine": "Catherine", "Wilhelmine": "Winifred",
    "Charlotte": "Charlotte", "Ilse": "Isabel", "Louise": "Louisa", "Caroline": "Caroline", "Catharina": "Katherine",
    "Petra": "Patricia", "Dorothea": "Dorothy", "Marie": "Marian", "Maria": "Ann", "Elisabeth": "Elizabeth",
    "Johanne": "Jane", "Ursula": "Ursula", "Emma": "Emma", "Auguste": "Augusta", "Margarethe": "Margaret",
    "Hildegard": "Hilda", "Elfriede": "Freda", "Frieda": "Florence", "Henriette": "Harriet", "Erna": "Edna",
    "Lea": "Leah", "Karin": "Karen", "Renate": "Rosemary", "Minna": "Minnie", "Friederike": "Frederica",
    "Magdalena": "Magdalen", "Käthe": "Kathleen", "Gisela": "Gillian", "Hanna": "Hannah", "Julia": "Julia",
    "Gerda": "Gwen", "Irmgard": "Irene", "Gertrud": "Gertrude", "Elise": "Eliza", "Martha": "Martha",
    "Luise": "Lucy", "Ilsabe": "Isabella", "Emilie": "Emmeline", "Sabine": "Sandra", "Lina": "Lily",
    "Helga": "Heather", "Nicole": "Nicola", "Mira": "Miranda", "Ida": "Ida", "Lena": "Lauren", "Nele": "Nell",
    "Katja": "Katie", "Emily": "Emily", "Ute": "Julie", "Anke": "Amy", "Susan": "Susan", "Andrea": "Andrea",
    "Hannelore": "Eleanor", "Margarete": "Marjorie", "Ingrid": "Ingrid", "Helen": "Helen", "Dorothy": "Dorothy",
    "Berta": "Beatrice", "Mathilde": "Matilda", "Birgit": "Bridget", "Pauline": "Pauline", "Else": "Elsie",
    "Ruth": "Ruth", "Clara": "Clara", "Franziska": "Frances", "Bertha": "Bertha", "Hedwig": "Hester",
    "Anneliese": "Annabel", "Katrin": "Kathryn", "Brigitte": "Brenda", "Sarah": "Sarah", "Engel": "Agnes",
    "Margaretha": "Margery",
}
# gleiche Zielnamen, die gewollt sind: Auswanderer und ihre schon englisch benannten Nachkommen
DOPPELT_ERLAUBT = {"Ernest", "Dorothy"}

# Ort im Baum -> (Ort englisch, Breite, Länge); Koordinaten von OpenStreetMap (Nominatim), Dezember 2026.
# Grafschaften in den historischen Grenzen, wie in der Familienforschung üblich.
ORTE = {
    "Celle, Niedersachsen, Deutschland": ("Ludlow, Shropshire, England", 52.3680, -2.7193),
    "Eschede, Celle, Niedersachsen, Deutschland": ("Stanton Lacy, Shropshire, England", 52.4052, -2.7415),
    "Beedenbostel, Celle, Niedersachsen, Deutschland": ("Bromfield, Shropshire, England", 52.3881, -2.7642),
    "Hermannsburg, Celle, Niedersachsen, Deutschland": ("Clun, Shropshire, England", 52.4212, -3.0301),
    "Wietze, Celle, Niedersachsen, Deutschland": ("Onibury, Shropshire, England", 52.4073, -2.8034),
    "Unterlüß, Celle, Niedersachsen, Deutschland": ("Stokesay, Shropshire, England", 52.4311, -2.8298),
    "Bergen, Celle, Niedersachsen, Deutschland": ("Church Stretton, Shropshire, England", 52.5391, -2.8078),
    "Winsen (Aller), Celle, Niedersachsen, Deutschland": ("Cleobury Mortimer, Shropshire, England", 52.3790, -2.4814),
    "Lüneburg, Niedersachsen, Deutschland": ("Shrewsbury, Shropshire, England", 52.7078, -2.7541),
    "Amelinghausen, Lüneburg, Niedersachsen, Deutschland": ("Pontesbury, Shropshire, England", 52.6504, -2.8803),
    "Dahlenburg, Lüneburg, Niedersachsen, Deutschland": ("Wem, Shropshire, England", 52.8556, -2.7241),
    "Uelzen, Niedersachsen, Deutschland": ("Leominster, Herefordshire, England", 52.2274, -2.7375),
    "Bad Bevensen, Uelzen, Niedersachsen, Deutschland": ("Kington, Herefordshire, England", 52.2029, -3.0289),
    "Bienenbüttel, Uelzen, Niedersachsen, Deutschland": ("Leintwardine, Herefordshire, England", 52.3619, -2.8758),
    "Ebstorf, Uelzen, Niedersachsen, Deutschland": ("Pembridge, Herefordshire, England", 52.2186, -2.8929),
    "Suderburg, Uelzen, Niedersachsen, Deutschland": ("Weobley, Herefordshire, England", 52.1591, -2.8725),
    "Hankensbüttel, Gifhorn, Niedersachsen, Deutschland": ("Tenbury Wells, Worcestershire, England", 52.3085, -2.5974),
    "Soltau, Heidekreis, Niedersachsen, Deutschland": ("Knighton, Radnorshire, Wales", 52.3444, -3.0496),
    "Hannover, Niedersachsen, Deutschland": ("Birmingham, Warwickshire, England", 52.4949, -1.8518),
    "Braunschweig, Niedersachsen, Deutschland": ("Wolverhampton, Staffordshire, England", 52.5848, -2.1276),
    "Hamburg, Deutschland": ("Manchester, Lancashire, England", 53.4425, -2.2325),
    "Bremen, Deutschland": ("Liverpool, Lancashire, England", 53.3933, -2.9166),
    "Bremerhaven, Deutschland": ("Liverpool, Lancashire, England", 53.3933, -2.9166),
    "Paderborn, Nordrhein-Westfalen, Deutschland": ("Preston, Lancashire, England", 53.7593, -2.6993),
    "Delbrück, Paderborn, Nordrhein-Westfalen, Deutschland": ("Garstang, Lancashire, England", 53.9016, -2.7735),
    "Salzkotten, Paderborn, Nordrhein-Westfalen, Deutschland": ("Kirkham, Lancashire, England", 53.7827, -2.8715),
    "Cambrai, Nord, Frankreich": ("Cambrai, Nord, France", 50.1758, 3.2346),
    "Langemark, Westflandern, Belgien": ("Langemark, West Flanders, Belgium", 50.9135, 2.9184),
    # 12.7.1943: im Baum gefallen bei Orjol, hier bei der Landung der Briten auf Sizilien
    "Orjol, Russland": ("Syracuse, Sicily, Italy", 37.0316, 15.2124),
    "Milwaukee, Wisconsin, USA": None,          # bleibt mit Koordinaten
    "Suzhou, Jiangsu, China": None,
}
# Gebäude in Bienenbüttel: Name davor, Koordinaten um denselben Betrag verschoben wie der Ort
GEBAEUDE = {
    "Hof Nr. 1 (Mühle)": "Leintwardine Mill", "Haus Nr. 7 (Schmiede)": "The Forge",
    "Hof Nr. 3": "Church Farm", "Haus Nr. 12 (Häuslingshaus)": "Church Farm Cottage",
}

BERUFE = {
    "Näherin": "seamstress", "Landwirt": "farmer", "Dienstmagd": "domestic servant", "Schmied": "blacksmith",
    "Verkäuferin": "shop assistant", "Kaufmann": "merchant", "Müller": "miller", "Anbauer": "smallholder",
    "Tischler": "carpenter", "Hofbesitzer": "yeoman farmer", "Handwerksmeister": "master craftsman",
    "Lehrerin": "teacher", "Zimmermann": "joiner", "Informatiker": "software developer", "Kontoristin": "clerk",
    "Böttcher": "cooper", "Halbhöfner": "husbandman", "Krüger": "innkeeper", "Krankenschwester": "nurse",
    "Sattler": "saddler", "Kötner": "cottager", "Elektriker": "electrician",
    # Lüneburg lebte vom Salz, Shrewsbury von der Mälzerei
    "Salinenarbeiter": "malthouse labourer", "Salzsieder": "maltster",
    "Schuhmacher": "shoemaker", "Holzhauer": "woodcutter", "Tagelöhner": "day labourer",
    "Bahnarbeiter": "railway labourer", "Ingenieur": "engineer", "Elektroniker": "electronics technician",
    "Lehrer": "schoolmaster", "Gastwirt": "publican", "Häusling": "farm labourer", "Maurer": "mason",
    "Leinweber": "weaver", "Brinksitzer": "squatter", "Maschinenschlosser": "fitter", "Erzieherin": "nursery nurse",
    "Teacher": "Teacher", "Schlosser": "locksmith", "Stellmacher": "wheelwright", "Förster": "forester",
    "Schäfer": "shepherd", "Vollhöfner": "yeoman", "Kraftfahrer": "lorry driver",
    "Verwaltungsangestellter": "local government officer", "Bahnbeamter": "railway clerk",
    "Bauingenieur": "civil engineer", "Buchhändlerin": "bookseller", "Ärztin": "physician", "Zimmerer": "joiner",
    "Studentin": "student", "Bibliothekarin": "librarian", "Kfz-Meister": "master motor mechanic",
    "Steuerfachangestellte": "accounts clerk", "Dachdeckermeister": "master roofer", "Nurse": "Nurse",
    "Floristin": "florist", "Konditorin": "confectioner", "Tischlermeister": "master carpenter",
    "Schneiderin": "dressmaker", "Hausfrau": "housewife", "Zollbeamter": "customs officer",
    "Polizist": "police constable", "Bäckereifachverkäuferin": "bakery assistant",
    "Konditormeister": "master confectioner", "Buchhalterin": "bookkeeper", "Fernmeldegehilfin": "telephonist",
    "Schriftsetzer": "compositor", "Werkzeugmacher": "toolmaker", "Engineer": "Engineer",
    "Eisenbahner": "railwayman", "Bäckermeister": "master baker",
    "Landmaschinenhändler": "agricultural machinery dealer", "Zimmermannslehrling": "joiner's apprentice",
    "Postschaffner": "postman", "Postbeamter": "post office clerk", "Machinist": "Machinist",
    "Brewery worker": "Brewery worker", "Hebamme": "midwife",
    "Zimmermann, später Bauunternehmer": "joiner, later building contractor", "Zimmergeselle": "journeyman joiner",
    "Häusling und Tagelöhner": "farm labourer and day labourer", "Apothekerin": "pharmacist",
    "Bürokauffrau": "office administrator",
    # nur bei Paten und Zeugen
    "Ackermann": "ploughman", "Lokomotivführer": "engine driver",
}
STAND = {"Ehefrau": "wife", "Jungfer": "spinster", "Haustochter": "daughter at home"}

RELIGION = {"evangelisch-lutherisch": "Church of England", "römisch-katholisch": "Roman Catholic"}

TODESURSACHEN = {
    "Lungenentzündung": "pneumonia", "Schlaganfall": "stroke", "Krebs": "cancer", "Altersschwäche": "old age",
    "Wassersucht": "dropsy", "Herzinfarkt": "heart attack", "Entkräftung": "debility", "Schlagfluss": "apoplexy",
    "Herzversagen": "heart failure", "Nervenfieber": "typhoid fever", "Scharlach": "scarlet fever",
    "Tuberkulose": "tuberculosis", "Brustfieber": "pleurisy", "Herzschwäche": "weak heart",
    "Keuchhusten": "whooping cough", "Masern": "measles", "Schwindsucht": "consumption",
    "Diphtherie": "diphtheria", "Brechdurchfall": "summer diarrhoea", "Auszehrung": "decline",
    "Krämpfe": "convulsions", "Lebensschwäche": "debility from birth", "gefallen": "killed in action",
    "Folgen der Geburt": "childbirth", "ertrunken": "drowned",
    # 18.4.1945: im Baum ein Luftangriff, den es in England zu dieser Zeit nicht mehr gab
    "Luftangriff": "accident",
}

# Fundstellen: Taufe 1811/6 -> Baptism 1811/6
FUNDSTELLE = {"Taufe": "Baptism", "Trauung": "Marriage", "Begräbnis": "Burial",
              "Geburt": "Birth", "Heirat": "Marriage", "Tod": "Death"}
# Quellentitel: KB Celle ev. Taufen 1803-1834 -> PR Ludlow baptisms 1803-1834 (PR = parish register),
#               StA Celle Geburten 1874-1916 -> CR Ludlow births 1874-1916 (CR = civil registration)
KIRCHENBUCH = "PR {ort} {rc}{art} {zeit}"
STANDESAMT = "CR {ort} {art} {zeit}"
BUCHART = {"Taufen": "baptisms", "Trauungen": "marriages", "Begräbnisse": "burials", "Mischbuch": "general register",
           "Konfirmationen": "confirmations", "Geburten": "births", "Heiraten": "marriages", "Tode": "deaths"}
KONFESSION = {"ev.": "", "kath.": "RC "}
KUERZEL = "PR {ort4} {art} {zeit}"
KUERZEL_ART = {"T": "Bap", "Tr": "Mar", "B": "Bur", "M": "Gen"}
SIGNATUR_KB = "PR {ort} No. {nr}"
SIGNATUR_STA = "Register Office {ort}, {art} {zeit}"
SIGNATUR_STA_ART = {"G": "B", "H": "M", "S": "D"}
SIGNATUR_NETZ_ART = {"tau": "bap", "tra": "mar", "beg": "bur", "m": "gen"}
# Körperschaften und Archive mit Ortsnamen
STELLEN = {
    "Ev.-luth. Kirchengemeinde {ort}": "Parish of {ort}",
    "Kath. Pfarrgemeinde {ort}": "Roman Catholic mission of {ort}",
    "Ev.-luth. Pfarramt {ort}": "Vicar of {ort}",
    "Standesamt {ort}": "Register Office {ort}",
    "Kirchenbuchamt {ort}": "County Record Office, {ort}",
    "Kreisarchiv {ort}": "{ort} District Record Office",
    "Pfarrarchiv {ort}": "{ort} parish archive",
    "Stadtarchiv {ort}": "{ort} Town Archive",
}

ANSCHRIFT = {
    "Rathausplatz 1": "1 Market Square", "Kreishaus": "Shire Hall", "Am Kirchhof 6": "6 Church Street",
    "Am Kirchhof 8": "8 Church Street", "Archivstraße 1": "1 Castle Street", "Domplatz 12": "12 Winckley Square",
    "Kirchplatz 4": "4 Church Walk", "Westcellertorstraße 7": "7 Broad Street", "Deutschland": "England",
    "Kirchenbuchamt, Leseraum": "County Record Office, reading room",
}
# nur der vordere Teil der Postleitzahl, damit keine wirkliche Anschrift entsteht
POSTLEITZAHL = {"21335": "SY1", "29221": "SY8", "29525": "HR6", "33098": "PR1", "20095": "M2", "30159": "B1",
                "38100": "WV1"}
# Rufnummern aus dem Bereich, den Ofcom für erfundene Nummern freihält (01632 960xxx)
FEST = {
    "+49 5141 000-120": "+44 1632 960120", "+49 5141 000-440": "+44 1632 960440",
    "archiv@dioezesanarchiv-paderborn.example.org": "archive@preston-diocesan-archive.example.org",
    "kirchenbuchamt@kk-celle.example.org": "recordoffice@ludlow.example.org",
    "stadtarchiv@celle.example.org": "archive@ludlow-town.example.org",
    "https://dioezesanarchiv-paderborn.example.org": "https://preston-diocesan-archive.example.org",
    "https://kirchenbuchamt.kk-celle.example.org": "https://recordoffice.ludlow.example.org",
    "https://kirchenbuchdigital.example.org": "https://parishregistersonline.example.org",
    "https://stadtarchiv.celle.example.org": "https://archive.ludlow-town.example.org",
    "Militärdienst": "Military service", "Kirchenbuch": "Parish register", "Militär": "Military",
    "(Pate)": "(godfather)", "(Patin)": "(godmother)",
}
BILDTITEL = "{name}, portrait"
PATEN = {"Paten": "Godparents", "Trauzeugen": "Witnesses"}
ZU = "{beruf} of {ort}"
EHEFRAU_DES = "wife of the {beruf} {name}"

# In England liegen die Kirchenbücher beim Archiv der Grafschaft, daher Kirchenbuchamt -> County Record Office.
# Bilder mit deutscher Beschriftung, die in der englischen Fassung fehlen
OHNE_BILD = {"tischlerei.jpg"}

# Urkunden als Fundstelle: Geburtsurkunde Bernd Falkenrath, 1955
URKUNDE = {"Geburtsurkunde": "Birth certificate of {name}, {jahr}", "Sterbeurkunde": "Death certificate of {name}, {jahr}",
           "Taufschein": "Baptism certificate of {name}, {jahr}"}
# Heiratsurkunde Falkenrath – Rosskamp, 1924
URKUNDE_PAAR = {"Heiratsurkunde": "Marriage certificate {a} – {b}, {jahr}",
                "Trauschein": "Church marriage certificate {a} – {b}, {jahr}",
                "Familienstammbuch": "Family record book {a} – {b}, {jahr}"}

_REGISTER = "Register still held by the register office; entries are issued as certified copies only."
_GEBURT = ("No. {nr}. Registration district of {{o:{ort}}}, {tag}.\n"
           "Born {geboren} at {{o:{ort}}}: {{v:{kind}}}, {geschlecht}. Father: {{n:{vater}}}, {{b:{beruf}}}. "
           "Mother: {{v:{mutter}}} {{f:{vatername}}}, formerly {{f:{geborene}}}. "
           "Informant: {{n:{vater}}}, father, {{o:{ort}}}.\nRegistered {tag}.")
_HEIRAT = ("No. {nr}. {tag}. Marriage solemnized at the parish church in the parish of {{o:Celle}} in the county of Salop: "
           "{{n:{mann}}}, bachelor, {{b:{beruf}}}, and {{n:{frau}}}, spinster. "
           "Married according to the rites and ceremonies of the Established Church, after banns.\n"
           "In the presence of: {{n:{zeuge1}}} and {{n:{zeuge2}}}.")
_TAUFE = ("{geboren}: born to {{n:{vater}}} of this parish, {{b:{beruf}}}, and his wife {{n:{mutter}}}, a {kind}, "
          "baptized {getauft} and named {{v:{name}}}.\nSponsors: {paten}.")
_TRAUUNG = ("{tag}, after banns thrice published, were married in this church: {{n:{mann}}}, bachelor, {{b:{beruf}}}, "
            "son of {{n:{vater}}} of {{o:{ort}}}, and {{n:{frau}}}, spinster, daughter of {{n:{brautvater}}}.")

TEXTE = {
    # Abschriften aus Kirchenbüchern
    "Den 16ten Oktober ist dem Förster Christian Drewes alhier von seiner Ehefrau Charlotte Harms eine Tochter gebohren und den 23ten Oktober ejusdem getauft worden, genannt Wilhelmine.\nGevattern: Auguste Harms; Wilhelmine Harms.":
        _TAUFE.format(geboren="16 October", vater="Christian Drewes", beruf="Förster", mutter="Charlotte Harms", kind="daughter",
                      getauft="23 October", name="Wilhelmine", paten="{n:Auguste Harms}; {n:Wilhelmine Harms}"),
    "Den 23ten Mai ist dem Förster Hermann Oberlin alhier von seiner Ehefrau Caroline Wulf ein Sohn gebohren und den 29ten Mai ejusdem getauft worden, genannt Johann.\nGevattern: Georg Wulf, Zimmermann; Charlotte Oberlin.":
        _TAUFE.format(geboren="23 May", vater="Hermann Oberlin", beruf="Förster", mutter="Caroline Wulf", kind="son",
                      getauft="29 May", name="Johann", paten="{n:Georg Wulf}, {b:Zimmermann}; {n:Charlotte Oberlin}"),
    "Den 24ten Februar ist dem Schmied Carl Mohwinkel alhier von seiner Ehefrau Friederike Hinrichs ein Sohn gebohren und den 3ten März ejusdem getauft worden, genannt Georg.\nGevattern: Sophie Hinrichs, Dienstmagd.":
        _TAUFE.format(geboren="24 February", vater="Carl Mohwinkel", beruf="Schmied", mutter="Friederike Hinrichs", kind="son",
                      getauft="3 March", name="Georg", paten="{n:Sophie Hinrichs}, {b:Dienstmagd}"),
    "Den 24ten März ist dem Schmied Ernst Wulf alhier von seiner Ehefrau Catharine Voss eine Tochter gebohren und den 1sten April ejusdem getauft worden, genannt Caroline.\nGevattern: Johanne Voss.":
        _TAUFE.format(geboren="24 March", vater="Ernst Wulf", beruf="Schmied", mutter="Catharine Voss", kind="daughter",
                      getauft="1 April", name="Caroline", paten="{n:Johanne Voss}"),
    "Den 18ten December 1828 sind nach dreimaligem Aufgebot in der Kirche copulirt worden: der Junggesell Carl Mohwinkel, Schmied, ehel. Sohn des Friedrich Mohwinkel zu Bienenbüttel, und die Jungfer Friederike Hinrichs, ehel. Tochter des Heinrich Christoph Hinrichs.":
        _TRAUUNG.format(tag="18 December 1828", mann="Carl Mohwinkel", beruf="Schmied", vater="Friedrich Mohwinkel",
                        ort="Bienenbüttel", frau="Friederike Hinrichs", brautvater="Heinrich Christoph Hinrichs"),
    "Den 20sten April 1862 sind nach dreimaligem Aufgebot in der Kirche copulirt worden: der Junggesell Carl Marquardt, Böttcher, ehel. Sohn des Ludwig Marquardt zu Lüneburg, und die Jungfer Louise Müller, ehel. Tochter des Carl Müller.":
        _TRAUUNG.format(tag="20 April 1862", mann="Carl Marquardt", beruf="Böttcher", vater="Ludwig Marquardt",
                        ort="Lüneburg", frau="Louise Müller", brautvater="Carl Müller"),
    "Den 22ten Juni 1873 sind nach dreimaligem Aufgebot in der Kirche copulirt worden: der Junggesell Wilhelm Cordes, Maurer, ehel. Sohn des Hermann Cordes zu Ebstorf, und die Jungfer Charlotte Schnehage, ehel. Tochter des Ludwig Schnehage.":
        _TRAUUNG.format(tag="22 June 1873", mann="Wilhelm Cordes", beruf="Maurer", vater="Hermann Cordes",
                        ort="Ebstorf", frau="Charlotte Schnehage", brautvater="Ludwig Schnehage"),
    "Claus Oberlin, Anbauer alhier, starb den 20sten August, alt 38 Jahre, und wurde den 25ten August christlich zur Erde bestattet.":
        "{n:Claus Oberlin} of this parish, {b:Anbauer}, died 20 August, aged 38 years, and was buried 25 August.",
    "Ludwig Marquardt, Böttcher alhier, starb den 9ten August an Schwindsucht, alt 51 Jahre, und wurde den 14ten August christlich zur Erde bestattet.":
        "{n:Ludwig Marquardt} of this parish, {b:Böttcher}, died 9 August of consumption, aged 51 years, and was buried 14 August.",
    "Maria Anna Brinkmann, Ehefrau des Heinrich Kleine, starb den 1sten Januar an Schlaganfall, alt 81 Jahre, und wurde den 5ten Januar christlich zur Erde bestattet.":
        "{n:Maria Anna Brinkmann}, wife of {n:Heinrich Kleine}, died 1 January of a stroke, aged 81 years, and was buried 5 January.",
    "Anno Domini 1874, die 15 mensis Aprilis baptizata est Anna Maria, nata die 11 Aprilis, filia legitima Franz Kleine et Franziska Rüther conjugum in Paderborn. Patrini: Wilhelm Kleine, Tischler; Franz Anton Kleine, Maurer; Johann Bernhard Rüther, Zimmermann.":
        "Anno Domini 1874, die 15 mensis Aprilis baptizata est {v:Anna} {v:Maria}, nata die 11 Aprilis, filia legitima {n:Franz Kleine} et {n:Franziska Rüther} conjugum in {o:Paderborn}. Patrini: {n:Wilhelm Kleine}, {b:Tischler}; {n:Franz Anton Kleine}, {b:Maurer}; {n:Johann Bernhard Rüther}, {b:Zimmermann}.",
    "Nr. 47. Anna Rosskamp, geboren am 13. August 1901, getauft am 21. August 1901.\nVater: Gastwirt August Rosskamp, Celle. Mutter: Sophie geb. Lüders.\nPaten: Wilhelm Rosskamp, Landwirt; Richard Lüders, Hofbesitzer.":
        "No. 47. {n:Anna Rosskamp}, born 13 August 1901, baptized 21 August 1901.\nFather: {n:August Rosskamp}, {b:Gastwirt}, {o:Celle}. Mother: {v:Sophie}, formerly {f:Lüders}.\nGodparents: {n:Wilhelm Rosskamp}, {b:Landwirt}; {n:Richard Lüders}, {b:Hofbesitzer}.",
    "Nr. 3. Am 12. Oktober 1928 wurden in der Kirche zu Lüneburg nach vorgängiger standesamtlicher Eheschließung getraut: der Bäckermeister Paul Krümmel, Sohn des Gustav Krümmel, und Berta geb. Hagedorn, Tochter des August Hagedorn.\nTrautext: Ruth 1,16.":
        "No. 3. 12 October 1928. Married in the parish church of {o:Lüneburg}, after banns: {n:Paul Krümmel}, {b:Bäckermeister}, son of {n:Gustav Krümmel}, and {n:Berta Hagedorn}, daughter of {n:August Hagedorn}.\nText of the address: Ruth 1:16.",
    # Abschriften aus dem Standesamt, hier in der Form der englischen Register
    "Nr. 10. Uelzen, am 1. März 1875.\nVor dem unterzeichneten Standesbeamten erschien heute, der Persönlichkeit nach bekannt, der Förster Hermann Oberlin, wohnhaft in Uelzen, evangelischer Religion, und zeigte an, daß von der Caroline Wulf, seiner Ehefrau, zu Uelzen in seiner Wohnung am 27. Februar 1875 ein Kind weiblichen Geschlechts geboren worden sei, welches die Vornamen Marie erhalten habe.\nVorgelesen, genehmigt und unterschrieben.":
        _GEBURT.format(nr=10, ort="Uelzen", tag="1 March 1875", geboren="27 February 1875", kind="Marie", geschlecht="girl",
                       vater="Hermann Oberlin", beruf="Förster", mutter="Caroline", vatername="Oberlin", geborene="Wulf"),
    "Nr. 23. Lüneburg, am 13. Oktober 1903.\nVor dem unterzeichneten Standesbeamten erschien heute, der Persönlichkeit nach bekannt, der Salzsieder August Hagedorn, wohnhaft in Lüneburg, evangelischer Religion, und zeigte an, daß von der Anna Maria Kleine, seiner Ehefrau, zu Lüneburg in seiner Wohnung am 11. Oktober 1903 ein Kind männlichen Geschlechts geboren worden sei, welches die Vornamen Hans erhalten habe.\nVorgelesen, genehmigt und unterschrieben.":
        _GEBURT.format(nr=23, ort="Lüneburg", tag="13 October 1903", geboren="11 October 1903", kind="Hans", geschlecht="boy",
                       vater="August Hagedorn", beruf="Salzsieder", mutter="Anna} {v:Maria", vatername="Hagedorn", geborene="Kleine"),
    "Nr. 6. Eschede, am 16. Februar 1936.\nVor dem unterzeichneten Standesbeamten erschien heute, der Persönlichkeit nach bekannt, der Kaufmann Werner Meyer, wohnhaft in Eschede, evangelischer Religion, und zeigte an, daß von der Anneliese Falkenrath, seiner Ehefrau, zu Eschede in seiner Wohnung am 14. Februar 1936 ein Kind männlichen Geschlechts geboren worden sei, welches die Vornamen Herbert erhalten habe.\nVorgelesen, genehmigt und unterschrieben.":
        _GEBURT.format(nr=6, ort="Eschede", tag="16 February 1936", geboren="14 February 1936", kind="Herbert", geschlecht="boy",
                       vater="Werner Meyer", beruf="Kaufmann", mutter="Anneliese", vatername="Meyer", geborene="Falkenrath"),
    "Nr. 112. Celle, am 14. September 1893.\nVor dem unterzeichneten Standesbeamten erschienen heute zum Zwecke der Eheschließung: 1. der Zimmermann Carl Falkenrath, 2. die Dorothea Wichmann. Der Standesbeamte richtete an die Verlobten einzeln und nacheinander die Frage, ob sie erklären, daß sie die Ehe miteinander eingehen wollen. Die Verlobten beantworteten diese Frage bejahend.\nAls Zeugen waren zugezogen: Christian Wichmann und Christian Wiese.":
        _HEIRAT.format(nr=112, tag="14 September 1893", mann="Carl Falkenrath", beruf="Zimmermann", frau="Dorothea Wichmann",
                       zeuge1="Christian Wichmann", zeuge2="Christian Wiese"),
    "Nr. 58. Celle, am 17. Mai 1924.\nVor dem unterzeichneten Standesbeamten erschienen heute zum Zwecke der Eheschließung: 1. der Tischler Heinrich Falkenrath, 2. die Anna Rosskamp. Der Standesbeamte richtete an die Verlobten einzeln und nacheinander die Frage, ob sie erklären, daß sie die Ehe miteinander eingehen wollen. Die Verlobten beantworteten diese Frage bejahend.\nAls Zeugen waren zugezogen: Ludwig Rosskamp und Wilhelm Niebuhr.":
        _HEIRAT.format(nr=58, tag="17 May 1924", mann="Heinrich Falkenrath", beruf="Tischler", frau="Anna Rosskamp",
                       zeuge1="Ludwig Rosskamp", zeuge2="Wilhelm Niebuhr"),
    "Nr. 12. Amelinghausen, am 24. Oktober 1875.\nDer Halbhöfner Hermann Krümmel, 73 Jahre alt, wohnhaft in Amelinghausen, ist am 23. Oktober 1875 in Amelinghausen verstorben. Todesursache: Auszehrung.":
        "No. 12. Registration district of {o:Amelinghausen}, 24 October 1875.\n{n:Hermann Krümmel}, male, 73 years, {b:Halbhöfner}, died 23 October 1875 at {o:Amelinghausen}. Cause of death: decline.",
    "Nr. 9. Lüneburg, am 3. Februar 1937.\nDer Salzsieder August Hagedorn, 66 Jahre alt, wohnhaft in Lüneburg, ist am 2. Februar 1937 in Lüneburg verstorben.":
        "No. 9. Registration district of {o:Lüneburg}, 3 February 1937.\n{n:August Hagedorn}, male, 66 years, {b:Salzsieder}, died 2 February 1937 at {o:Lüneburg}.",
    # Quellen und Archive
    "Deutsche Verlustlisten 1914-1919": "Soldiers Died in the Great War 1914-1919",
    "Preußisches Kriegsministerium": "War Office",
    "Berlin 1914–1919, Beilage zum Armee-Verordnungsblatt": "London: His Majesty's Stationery Office, 1921",
    "Ausgabe 2247, Seite 28511": "Part 55, The King's (Shropshire Light Infantry), page 27",
    "Familienbibel Falkenrath": "{f:Falkenrath} family Bible",
    "Bibel, Hannover: Privilegierte Bibelanstalt, 1861 (Druck); Einträge handschriftlich": "Bible, Oxford: University Press, 1861 (print); entries handwritten",
    "Handschriftliche Einträge auf den Vorsatzblättern, begonnen 1862.": "Handwritten entries on the flyleaves, begun in 1862.",
    "Vorsatzblatt": "Flyleaf", "Vorsatzblatt, erster Eintrag": "Flyleaf, first entry",
    "Vorsatzblatt: „Ernst nach Amerika, Mai 1888“": 'Flyleaf: "{v:Ernst} to America, May 1888"',
    "Urkundensammlung Familie Falkenrath": "{f:Falkenrath} family collection of certificates",
    "Familie Falkenrath": "{f:Falkenrath} family",
    "Familienbesitz Falkenrath": "{f:Falkenrath} family papers",
    "verschiedene Standesämter und Pfarrämter": "various register offices and parishes",
    "Familienüberlieferung, aufgeschrieben von Wilhelm Falkenrath um 1970": "Family tradition, written down by {n:Wilhelm Falkenrath} about 1970",
    "Diözesanarchiv Paderborn (erfunden)": "{o:Paderborn} Diocesan Archive (invented)",
    "Personenstandsarchiv Hamburg (erfunden)": "{o:Hamburg} Civil Registration Archive (invented)",
    "KirchenbuchDigital (erfundenes Online-Archiv)": "ParishRegistersOnline (invented online archive)",
    "Heimatverein Eschede, Archiv": "{o:Eschede} Local History Society, archive",
    "Register wird beim Standesamt fortgeführt (Sperrfrist 110 Jahre); Auskunft nur für Angehörige in gerader Linie.": _REGISTER,
    "Register wird beim Standesamt fortgeführt (Sperrfrist 80 Jahre); Auskunft nur für Angehörige in gerader Linie.": _REGISTER,
    "Register wird beim Standesamt fortgeführt (Sperrfrist 30 Jahre); Auskunft nur für Angehörige in gerader Linie.": _REGISTER,
    "Originaltitel: Liber baptizatorum; Einträge lateinisch.": "Original title: Liber baptizatorum; entries in Latin.",
    "Originaltitel: Liber copulatorum; Einträge lateinisch.": "Original title: Liber copulatorum; entries in Latin.",
    "Originaltitel: Liber defunctorum; Einträge lateinisch.": "Original title: Liber defunctorum; entries in Latin.",
    "Einträge wurden teils Jahre später nachgetragen; Daten mit Kirchenbuch/Standesamt abgleichen.": "Some entries were added years later; compare the dates with the parish register and the civil register.",
    "Gedruckte Quelle; bewusst ohne Archivangabe (Testfall „Quelle ohne Archiv“).": 'Printed source; deliberately without a repository (test case "source without repository").',
    "Noch nicht ausgewertet (Testfall „Quelle ohne Zitat“).": 'Not yet evaluated (test case "source without citation").',
    "Originalurkunden, Trauscheine und Familienstammbücher im Familienbesitz.": "Original certificates and family record books in the family's possession.",
    "Das Pfarrarchiv ist nur nach Voranmeldung zugänglich; die Bände 1–3 wurden 1962 restauriert.": "The parish archive is open by appointment only; volumes 1–3 were restored in 1962.",
    "Digitalisate der Kirchenbücher des Kirchenkreises Uelzen, Zugang mit Benutzerkonto.": "Digital images of the parish registers of the deanery of {o:Uelzen}; access with a user account.",
    "Privatbesitz von Bernd Falkenrath; Einsicht auf Anfrage.": "Privately owned by {n:Bernd Falkenrath}; may be consulted on request.",
    "Sammlung von Hofchroniken; noch nicht ausgewertet (Testfall „Archiv ohne Quelle“).": 'Collection of farm chronicles; not yet evaluated (test case "repository without source").',
    "Stammbuch mit Eintragungen von Heirat, Geburten der Kinder und kirchlicher Trauung.": "Family record book with entries of the marriage and the births of the children.",
    # Anmerkungen an Belegen
    "Beglaubigter Registerauszug 2011 angefordert; stimmt mit der Urkunde überein.": "Certified copy of the entry ordered in 2011; it agrees with the certificate.",
    "Die Familienbibel nennt den 17. November; der Taufeintrag den 19. November. Der Bibeleintrag wurde erst um 1890 nachgetragen, daher gilt das Kirchenbuch.": "The family Bible gives 17 November, the baptism entry 19 November. The Bible entry was only added about 1890, so the parish register is followed.",
    "Eintrag durch Tintenfraß schwer lesbar; Tag unsicher (19. oder 17.).": "Entry hard to read because of ink corrosion; day uncertain (19th or 17th).",
    "Rufname „Fritz“ nicht in der Urkunde; laut Konfirmationsschein und Familie.": 'The name "{v:Fritz}" is not in the certificate; according to the confirmation card and the family.',
    "Als Pate bei der Taufe von Anna Rosskamp.": "As godfather at the baptism of {n:Anna Rosskamp}.",
    "Als Pate bei der Taufe von Carl Falkenrath.": "As godfather at the baptism of {n:Carl Falkenrath}.",
    "Als Patin bei der Taufe von Heinrich Falkenrath.": "As godmother at the baptism of {n:Heinrich Falkenrath}.",
    "Pate in Abwesenheit (lebt seit 1888 in Milwaukee); bei der Taufe vertreten.": "Godfather in absence (living in Milwaukee since 1888); represented at the baptism.",
    "Schwester des Vaters": "Father's sister",
    "Ernst soll nach einem Streit mit dem Vater über den Hof ausgewandert sein.": "{v:Ernst} is said to have emigrated after a quarrel with his father about the farm.",
    # Aufgaben
    "Anfrage an das Kirchenbuchamt Celle gestellt.": "Enquiry sent to the County Record Office, {o:Celle}.",
    "Heirat von Hans Jürgen Falkenrath suchen": "Find the marriage of {n:Hans Jürgen Falkenrath}",
    "Mutter von Johann Heinrich und Anna Margarethe suchen": "Find the mother of {v:Johann} {v:Heinrich} and {v:Anna} {v:Margarethe}",
    "Die Mutter der Kinder von Hans Jürgen Falkenrath ist unbekannt; Taufeinträge in Eschede prüfen.": "The mother of the children of {n:Hans Jürgen Falkenrath} is unknown; check the baptism entries in {o:Eschede}.",
    "Taufbuch Eschede 1795–1805 ist nur im Kirchenbuchamt einsehbar.": "The {o:Eschede} baptism register 1795–1805 can only be consulted at the County Record Office.",
    "Militärpass von Heinrich Falkenrath auswerten": "Evaluate the discharge certificate of {n:Heinrich Falkenrath}",
    "Dienstzeit im Infanterie-Regiment 77 aus dem Militärpass übertragen.": "Copy the service in the King's Shropshire Light Infantry from the discharge certificate.",
    "Dienstzeit 1914–1918 übertragen, Ereignis Kriegsdienst ergänzt.": "Service 1914–1918 copied, event war service added.",
    "Die Mutter der Kinder ist unbekannt, eine Heirat ist nicht belegt.": "The mother of the children is unknown; no marriage is recorded.",
    # Ereignisse und Lebensläufe
    "Kriegsdienst im Infanterie-Regiment 77": "War service in the King's Shropshire Light Infantry",
    "Reserve-Infanterie-Regiment 78": "7th Battalion, King's Shropshire Light Infantry",
    "Mit der „Fulda“ des Norddeutschen Lloyd": "From Liverpool with the Cunard Line",
    "Ankunft mit der MS „Gripsholm“": "Arrived by way of New York",
    "Leibniz Universität Hannover, Diplom 2010": "University of {o:Hannover}, MEng 2010",
    "Hochzeit von Heinrich und Anna, 1924": "Wedding of {v:Heinrich} and {v:Anna}, 1924",
    "Aufstellung von links nach rechts\nhinten: unbekannt, Ludwig Rosskamp, Else Reinecke, Georg Oberlin, Frieda Behnke, Karl Behrens, Hermann Lüders, Martha Cordes\nMitte: Dorothee Lüders, Hinrich Bartels, Wilhelmine Drewes, Johann Oberlin, Wilhelm Niebuhr (Trauzeuge), Walter Rosskamp, Wilhelm Rosskamp, Otto Behnke\nvorn: Johanne Brandes, Carl Falkenrath, Dorothea Wichmann, Heinrich Falkenrath, Anna Rosskamp, August Rosskamp, Sophie Lüders":
        "Positions from left to right\nback: unknown, {n:Ludwig Rosskamp}, {n:Else Reinecke}, {n:Georg Oberlin}, {n:Frieda Behnke}, {n:Karl Behrens}, {n:Hermann Lüders}, {n:Martha Cordes}\nmiddle: {n:Dorothee Lüders}, {n:Hinrich Bartels}, {n:Wilhelmine Drewes}, {n:Johann Oberlin}, {n:Wilhelm Niebuhr} (witness), {n:Walter Rosskamp}, {n:Wilhelm Rosskamp}, {n:Otto Behnke}\nfront: {n:Johanne Brandes}, {n:Carl Falkenrath}, {n:Dorothea Wichmann}, {n:Heinrich Falkenrath}, {n:Anna Rosskamp}, {n:August Rosskamp}, {n:Sophie Lüders}",
    "Clara reiste 1891 allein über Bremerhaven nach; getraut wurde in der deutschen Gemeinde St. Johannes.": "{v:Clara} followed alone via {o:Bremerhaven} in 1891; they were married at St John's Episcopal Church.",
    "Erste Ehe von Wilhelm Falkenrath.": "First marriage of {n:Wilhelm Falkenrath}.",
    "Kriegstrauung während eines Fronturlaubs.": "Wartime wedding during home leave.",
    "Als Kind und Lehrling in der Mühle der Eltern.": "As a child and apprentice at the parents' mill.",
    "Geselle in der Schmiede des Schwagers.": "Journeyman in the brother-in-law's forge.",
    "Holzhauer, zur Miete.": "Woodcutter, tenant.", "Häusling, zur Miete.": "Farm labourer, tenant.",
    "Witwe, führte die Mühle mit einem Mühlenknecht fort.": "Widow; carried on the mill with a miller's man.",
    "Hof 1861 gekauft.": "Farm bought in 1861.", "Mühle 1865 gekauft.": "Mill bought in 1865.",
    "Müller; Mühle 1790 übernommen.": "Miller; took over the mill in 1790.",
    "Nahm die Schmiede des Großvaters wieder in Betrieb.": "Reopened the grandfather's forge.",
    "Schmiede zur Heirat erworben.": "Forge acquired on marriage.",
    "Übernahm den Hof nach dem Tod des Vaters.": "Took over the farm after the father's death.",
    "Schmiede mit Wohnhaus": "Forge with dwelling house", "Wassermühle mit Wohnhaus": "Water mill with dwelling house",
    # 48 hannoversche Morgen sind etwa 12,6 Hektar
    "Vollhof": "Farm", "Vollhof mit 48 Morgen Acker und Wiesen": "Farm with 31 acres of arable and meadow",
    "Werkstatt und Wohnhaus Am Heiligen Kreuz": "Workshop and dwelling house in Corve Street",
    "Zog als Geselle von Eschede in die Stadt": "Moved from {o:Eschede} to the town as a journeyman",
    "Blieb als jüngster Sohn in Eschede und übernahm die Anbauerstelle seines Vaters.": "Stayed in {o:Eschede} as the youngest son and took over his father's smallholding.",
    "Blieb unverheiratet und lebte bis zuletzt im Elternhaus an der Ilmenau.": "Remained unmarried and lived in the parental home by the Severn to the end.",
    "Bruder von Catharine Rosskamp geb. Behnke: Jonas stammt über zwei Linien von ihren Eltern ab (Ahnenschwund).": "Brother of {n:Catharine Rosskamp} née {f:Behnke}: {v:Jonas} descends from their parents through two lines (pedigree collapse).",
    "Ertrank beim Flößen auf der Aller. Unverheiratet.": "Drowned in the Teme. Unmarried.",
    "Führte die Bäckerei Krümmel nach dem Tod des Schwiegervaters unter eigenem Namen weiter.": "Carried on the {f:Krümmel} bakery under his own name after the death of his father-in-law.",
    "Gefallen bei Orjol. Die Ehe blieb kinderlos.": "Killed in action in Sicily. The marriage remained childless.",
    "Gefallen zwei Wochen vor dem Waffenstillstand. Sein Bruder Heinrich hat die Nachricht nie verwunden.": "Killed in action two weeks before the Armistice. His brother {v:Heinrich} never got over the news.",
    "Ging als Neunzehnjähriger nach Amerika und holte 1891 seine Verlobte nach.\nSein Bauunternehmen in Milwaukee bestand bis 1938.": "Went to America at nineteen and sent for his fiancée in 1891.\nHis building firm in Milwaukee existed until 1938.",
    "In der Familie „Ernie“. Blieb unverheiratet.": 'Known in the family as "Ernie". Remained unmarried.',
    "Kam als junges Mädchen aus dem Paderborner Land als Dienstmagd nach Lüneburg; katholisch getauft, evangelisch getraut.": "Came from the {o:Paderborn} area to {o:Lüneburg} as a young girl to work as a domestic servant; baptized a Roman Catholic, married in the Church of England.",
    "Kam bei einem Luftangriff in den letzten Kriegstagen ums Leben.": "Killed in an accident in the last weeks of the war.",
    "Mit ihm beginnen die Einträge in der Familienbibel.": "The entries in the family Bible begin with him.",
    "Starb wenige Stunden nach der Geburt ihres Sohnes Dieter.": "Died a few hours after the birth of her son {v:Dieter}.",
    "Unverheiratet. Führte über Jahrzehnte die Familienchronik, aus der viele Angaben dieses Stammbaums stammen.": "Unmarried. Kept the family chronicle for decades; much of the information in this family tree comes from it.",
    "Unverheiratet. Holte, so die Familienchronik, „halb Celle auf die Welt“.": 'Unmarried. According to the family chronicle, she "brought half of {o:Celle} into the world".',
    "Wanderte 1952 nach Amerika aus und kam zunächst bei Walter Falkenrath unter, dem Vetter seines Vaters,\ndessen Familie seit 1888 in Milwaukee lebte.": "Emigrated to America in 1952 and first stayed with {n:Walter Falkenrath}, his father's cousin,\nwhose family had lived in Milwaukee since 1888.",
    "Ältester bekannter Träger des Namens. Seine Frau wird in den Taufeinträgen der Kinder nicht genannt.": "Earliest known bearer of the name. His wife is not named in the baptism entries of the children.",
    "Übernahm 1931 das Gasthaus „Zum Allerkrug“ seines Vaters.": 'Took over his father\'s inn, the "Teme Inn", in 1931.',
    "Übernahm 1956 die Tischlerei seines Vaters.\nIn der Familie erzählt man, er habe jede Schublade im Haus selbst gebaut.": "Took over his father's carpenter's workshop in 1956.\nThe family says he made every drawer in the house himself.",
}

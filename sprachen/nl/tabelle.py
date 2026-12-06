"""Tabellen für die niederländische Fassung des Demo-Stammbaums: Familie Verbeek aus Deventer (Stufe 2, nicht veröffentlicht).

Namen, Orte, Berufe, Konfession und Todesursachen sind übersetzt. Texte, Quellenmuster und die amerikanischen
Zusätze kommen aus der englischen Fassung (BASIS = 'en'). Hendrik Verbeek, Anna Roskam, Willem, Karel Verbeek,
Dora Wichers, Deventer, Nederlands Hervormd und timmerman stammen aus dem niederländischen Film 1
(wtvideo/texte/nl/film1.drehbuch).

Die Kernlandschaft ist Salland um Deventer, der katholische Paderborner Zweig liegt im katholischen Osten Twentes
(Oldenzaal, Denekamp, Ootmarsum). In den Niederlanden geht die Ziviltrauung der kirchlichen voraus (BW Art. 1:68,
aus der napoleonischen Zeit), daher bleiben beide Heiraten getrennt. Die Niederlande waren im Ersten Weltkrieg
neutral: Hendrik dient 1916–1918 bei der Mobilisatie in Amersfoort, sein Bruder Willem stirbt am 27.10.1918 als
Dienstpflichtiger in Harderwijk an der Spanischen Grippe. Der Gefallene von 1943 stirbt vor Sizilien an Bord von
Hr.Ms. Soemba, die im Juli 1943 die Landung unterstützte.
"""

BASIS = "en"
DATEI = "verbeek"
SPRACHE = "Dutch"
KOPFNOTIZ = ("Demonstratiestamboom van de familie Verbeek.\n"
             "Afgeleid van de Duitse stamboom van de familie Falkenrath, versie {version}. Personen en data zijn "
             "verzonnen. Gegevens en afbeeldingen: CC0. Werkversie, een deel van de notities is nog Engels.")
HEIRAT_ZUSAMMENLEGEN = False

NACHNAMEN = {
    "Falkenrath": "Verbeek", "Rosskamp": "Roskam", "Wichmann": "Wichers",
    "Mohwinkel": "Mulder", "Oberlin": "Oosterhof", "Meyer": "Meijer", "Wrede": "Wessels", "Oetzmann": "Otten",
    "Schulze": "Schuiling", "Ilgner": "Ilbrink", "Krümmel": "Kremer", "Brammer": "Brummelkamp", "Hagedorn": "Haverkamp",
    "Eggers": "Egberts", "Cordes": "Koerts", "Schnehage": "Snijders", "Riebesell": "Ribbink", "Stegen": "Stegeman",
    "Harms": "Harmsen", "Garbers": "Gerritsen", "Ohlhoff": "Olthof", "Lüders": "Lubbers", "Kleine": "Klein Gunnewiek",
    "Voss": "Vos", "Rathmann": "Rademaker", "Wittkopf": "Witteveen", "Behnke": "Beumer", "Marquardt": "Markvoort",
    "Winkelmann": "Winkels", "Wulf": "Wolters", "Hinrichs": "Hendriks", "Pohlmann": "Pol", "Plate": "Plas",
    "Hartmann": "Hartgers", "Müller": "Molenaar", "Jürgens": "Jurriens", "Drewes": "Dreijer", "Meinecke": "Meinders",
    "Bruns": "Bruins", "Ebeling": "Ebbekink", "Marwede": "Marsman", "Behrens": "Berends", "Brandes": "Brand",
    "Gerdau": "Gerding", "Rüther": "Ruiter", "Burmester": "Boerman", "Wiebe": "Wiegman", "Ahlers": "Albers",
    "Timmermann": "Timmerman", "Reese": "Reesink", "Rabe": "Raven", "Dammann": "Dam", "Wöhler": "Weulen",
    "Soltmann": "Zoutman", "Bock": "Bok", "Peters": "Peters", "Kass": "Kaspers", "Bartels": "Bartelink",
    "Meyerhof": "Meierink", "Bostelmann": "Bosman", "Lange": "Lange", "Tödter": "Teunissen", "Kahle": "Kaal",
    "Gaede": "Geerdink", "Klingebiel": "Klinkhamer", "Kröger": "Kroeze", "Hoops": "Hoogland", "Heitmann": "Heijink",
    "Sandvoss": "Zandvoort", "Neumann": "Nieman", "Thielbar": "Tijhuis", "Kruse": "Kruisman", "Sandmann": "Zandman",
    "Reinecke": "Reinink", "Lüdemann": "Ludeman", "Steinbach": "Steenbeek", "Brinkmann": "Brinkhuis",
    "Schröder": "Schreurs", "Peemöller": "Pelgrim", "Niebuhr": "Nijboer", "Könecke": "Koning", "Lühmann": "Luiten",
    # bleiben: Einwanderer und Amerikaner
    "Wolniak": "Wolniak", "Li": "Li", "Miller": "Miller", "Keller": "Keller", "Lindgren": "Lindgren",
    # nur bei Paten und Zeugen ohne Datensatz
    "Ahrens": "Arends", "Bockelmann": "Bokkers", "Bohlmann": "Bolhuis", "Cohrs": "Koers", "Dierks": "Dirksen",
    "Dralle": "Draaijer", "Füller": "Vullings", "Heuer": "Hoeve", "Hogrefe": "Hofstede", "Hoppe": "Hop",
    "Kleeschulte": "Kleissen", "Lütkehaus": "Luttikhuis", "Rüsing": "Ruessink", "Schäfers": "Schaapherder",
    "Stöver": "Stevens", "Söhl": "Zeelen", "Thies": "Tijs", "Tölle": "Tolkamp", "Vollmer": "Volkers",
    "Wiese": "Weide", "Wolters": "Wolterink",
}

VORNAMEN = {
    # Männer
    "Heinrich": "Hendrik", "Johann": "Johannes", "Friedrich": "Frederik", "Wilhelm": "Willem", "Ernst": "Ernst",
    "Christoph": "Christoffel", "Jürgen": "Gerrit", "Hans": "Hans", "Georg": "Joris", "Hermann": "Harm",
    "Ludwig": "Lodewijk", "Carl": "Karel", "August": "Aart", "Hinrich": "Hein", "Jonas": "Jonas",
    "Herbert": "Herbert", "Otto": "Otto", "Peter": "Pieter", "Günter": "Gijsbert", "Kurt": "Koos", "Heinz": "Henk",
    "Christian": "Christiaan", "Joachim": "Jochem", "Wolfgang": "Wouter", "Michael": "Michael", "Werner": "Wessel",
    "Karl": "Kees", "Walter": "Walter", "Gustav": "Gustaaf", "Franz": "Frans", "Anton": "Antoon",
    "Rudolf": "Roelof", "Frank": "Frank", "Paul": "Paul", "Claus": "Klaas", "Richard": "Richard",
    "Bernhard": "Bernard", "Erich": "Egbert", "Rainer": "Reinier", "Klaus": "Koen", "Tobias": "Tobias",
    "Lukas": "Lucas", "Emil": "Emiel", "Tomasz": "Tomasz", "Leon": "Levi", "Florian": "Floris", "Bernd": "Bert",
    "Rolf": "Roel", "Sven": "Stijn", "Holger": "Huub", "Dirk": "Dirk", "Dieter": "Dick", "Horst": "Herman",
    "Manfred": "Marinus", "Robert": "Robert", "Albert": "Albert", "Ernest": "Ernest", "Jacob": "Jacob",
    "Fritz": "Frits", "Gerhard": "Gerard", "Helmut": "Hubert", "Ben": "Bram", "Sebastian": "Sebastiaan",
    "Finn": "Finn", "Jan": "Jan", "Torsten": "Teun", "Wei": "Wei", "Andreas": "Andries", "Joseph": "Jozef",
    "Martin": "Maarten",
    # Frauen
    "Anna": "Anna", "Sophie": "Sophia", "Dorothee": "Doortje", "Catharine": "Catharina", "Wilhelmine": "Willemina",
    "Charlotte": "Charlotte", "Ilse": "Ilse", "Louise": "Louise", "Caroline": "Carolina", "Catharina": "Trijntje",
    "Petra": "Petra", "Dorothea": "Dora", "Marie": "Marie", "Maria": "Maria", "Elisabeth": "Elisabeth",
    "Johanne": "Johanna", "Ursula": "Ursula", "Emma": "Emma", "Auguste": "Augusta", "Margarethe": "Grietje",
    "Hildegard": "Hilda", "Elfriede": "Alida", "Frieda": "Fenna", "Henriette": "Hendrika", "Erna": "Antje",
    "Lea": "Lea", "Karin": "Karin", "Renate": "Riet", "Minna": "Mina", "Friederike": "Frederika",
    "Magdalena": "Magdalena", "Käthe": "Cato", "Gisela": "Ria", "Hanna": "Hanna", "Julia": "Julia",
    "Gerda": "Gerda", "Irmgard": "Irma", "Gertrud": "Geertruida", "Elise": "Lies", "Martha": "Martha",
    "Luise": "Lucia", "Ilsabe": "Isabella", "Emilie": "Emilia", "Sabine": "Saskia", "Lina": "Lina",
    "Helga": "Hetty", "Nicole": "Nicole", "Mira": "Mirjam", "Ida": "Ida", "Lena": "Lotte", "Nele": "Noa",
    "Katja": "Kim", "Emily": "Emily", "Ute": "Ineke", "Anke": "Anouk", "Susan": "Susan", "Andrea": "Andrea",
    "Hannelore": "Hanneke", "Margarete": "Greet", "Ingrid": "Ingrid", "Helen": "Helen", "Dorothy": "Dorothy",
    "Berta": "Berdina", "Mathilde": "Mathilda", "Birgit": "Brigitta", "Pauline": "Paulina", "Else": "Els",
    "Ruth": "Ruth", "Clara": "Clara", "Franziska": "Francisca", "Bertha": "Bertha", "Hedwig": "Hedwig",
    "Anneliese": "Annelies", "Katrin": "Trees", "Brigitte": "Bregje", "Sarah": "Sara", "Engel": "Engeltje",
    "Margaretha": "Margaretha",
}

# Ort im Baum -> (Ort niederländisch, Breite, Länge); Koordinaten von OpenStreetMap (Nominatim), Dezember 2026.
ORTE = {
    "Celle, Niedersachsen, Deutschland": ("Deventer, Overijssel, Nederland", 52.2695, 6.2365),
    "Eschede, Celle, Niedersachsen, Deutschland": ("Diepenveen, Overijssel, Nederland", 52.2881, 6.1459),
    "Beedenbostel, Celle, Niedersachsen, Deutschland": ("Olst, Overijssel, Nederland", 52.3370, 6.1108),
    "Hermannsburg, Celle, Niedersachsen, Deutschland": ("Holten, Overijssel, Nederland", 52.2820, 6.4216),
    "Wietze, Celle, Niedersachsen, Deutschland": ("Bathmen, Overijssel, Nederland", 52.2502, 6.2845),
    "Unterlüß, Celle, Niedersachsen, Deutschland": ("Wesepe, Overijssel, Nederland", 52.3303, 6.2139),
    "Bergen, Celle, Niedersachsen, Deutschland": ("Raalte, Overijssel, Nederland", 52.3874, 6.3078),
    "Winsen (Aller), Celle, Niedersachsen, Deutschland": ("Wijhe, Overijssel, Nederland", 52.3841, 6.1360),
    "Lüneburg, Niedersachsen, Deutschland": ("Zwolle, Overijssel, Nederland", 52.5146, 6.0977),
    "Amelinghausen, Lüneburg, Niedersachsen, Deutschland": ("Hattem, Gelderland, Nederland", 52.4773, 6.0560),
    "Dahlenburg, Lüneburg, Niedersachsen, Deutschland": ("Dalfsen, Overijssel, Nederland", 52.5118, 6.2566),
    "Uelzen, Niedersachsen, Deutschland": ("Zutphen, Gelderland, Nederland", 52.1397, 6.1948),
    "Bad Bevensen, Uelzen, Niedersachsen, Deutschland": ("Lochem, Gelderland, Nederland", 52.1715, 6.3437),
    "Bienenbüttel, Uelzen, Niedersachsen, Deutschland": ("Laren, Gelderland, Nederland", 52.1922, 6.3663),
    "Ebstorf, Uelzen, Niedersachsen, Deutschland": ("Vorden, Gelderland, Nederland", 52.1041, 6.3126),
    "Suderburg, Uelzen, Niedersachsen, Deutschland": ("Ruurlo, Gelderland, Nederland", 52.0877, 6.4494),
    "Hankensbüttel, Gifhorn, Niedersachsen, Deutschland": ("Goor, Overijssel, Nederland", 52.2322, 6.5809),
    "Soltau, Heidekreis, Niedersachsen, Deutschland": ("Almelo, Overijssel, Nederland", 52.3446, 6.6575),
    "Hannover, Niedersachsen, Deutschland": ("Utrecht, Utrecht, Nederland", 52.0842, 5.0988),
    "Braunschweig, Niedersachsen, Deutschland": ("Arnhem, Gelderland, Nederland", 52.0057, 5.8762),
    "Hamburg, Deutschland": ("Amsterdam, Noord-Holland, Nederland", 52.3731, 4.8925),
    "Bremen, Deutschland": ("Rotterdam, Zuid-Holland, Nederland", 51.9244, 4.4778),
    "Bremerhaven, Deutschland": ("Rotterdam, Zuid-Holland, Nederland", 51.9244, 4.4778),
    "Paderborn, Nordrhein-Westfalen, Deutschland": ("Oldenzaal, Overijssel, Nederland", 52.3078, 6.9085),
    "Delbrück, Paderborn, Nordrhein-Westfalen, Deutschland": ("Denekamp, Overijssel, Nederland", 52.3747, 7.0053),
    "Salzkotten, Paderborn, Nordrhein-Westfalen, Deutschland": ("Ootmarsum, Overijssel, Nederland", 52.4076, 6.8969),
    # nur I70: Dienstpflichtiger, gestorben 27.10.1918 in der Garnison
    "Cambrai, Nord, Frankreich": ("Harderwijk, Gelderland, Nederland", 52.3401, 5.6376),
    # nur I21: Mobilisatie 1916–1918
    "Langemark, Westflandern, Belgien": ("Amersfoort, Utrecht, Nederland", 52.1638, 5.4089),
    # nur I24: 12.7.1943 an Bord von Hr.Ms. Soemba bei der Landung auf Sizilien
    "Orjol, Russland": ("Siracusa, Sicilia, Italia", 37.0316, 15.2124),
    "Milwaukee, Wisconsin, USA": ("Milwaukee, Wisconsin, Verenigde Staten", 43.0389, -87.9065),
    "Suzhou, Jiangsu, China": ("Suzhou, Jiangsu, China", 31.2989, 120.5853),
}
GEBAEUDE = {
    "Hof Nr. 1 (Mühle)": "De Molen", "Haus Nr. 7 (Schmiede)": "De Smidse",
    "Hof Nr. 3": "Kerkboerderij", "Haus Nr. 12 (Häuslingshaus)": "Arbeidershuisje",
}

BERUFE = {
    "Näherin": "naaister", "Landwirt": "landbouwer", "Dienstmagd": "dienstbode", "Schmied": "smid",
    "Verkäuferin": "verkoopster", "Kaufmann": "koopman", "Müller": "molenaar", "Anbauer": "keuterboer",
    "Tischler": "timmerman", "Hofbesitzer": "eigenerfde", "Handwerksmeister": "ambachtsman",
    "Lehrerin": "onderwijzeres", "Zimmermann": "huistimmerman", "Informatiker": "informaticus",
    "Kontoristin": "kantoorbediende", "Böttcher": "kuiper", "Halbhöfner": "pachter", "Krüger": "herbergier",
    "Krankenschwester": "verpleegster", "Sattler": "zadelmaker", "Kötner": "kotter", "Elektriker": "elektricien",
    # Lüneburg lebte vom Salz, Zwolle von Handel und Brauerei
    "Salinenarbeiter": "brouwersknecht", "Salzsieder": "brouwer",
    "Schuhmacher": "schoenmaker", "Holzhauer": "houthakker", "Tagelöhner": "dagloner",
    "Bahnarbeiter": "spoorwegarbeider", "Ingenieur": "ingenieur", "Elektroniker": "elektronicus",
    "Lehrer": "onderwijzer", "Gastwirt": "kastelein", "Häusling": "boerenknecht", "Maurer": "metselaar",
    "Leinweber": "linnenwever", "Brinksitzer": "brinkzitter", "Maschinenschlosser": "bankwerker",
    "Erzieherin": "kleuterleidster", "Teacher": "Teacher", "Schlosser": "slotenmaker", "Stellmacher": "wagenmaker",
    "Förster": "boswachter", "Schäfer": "schaapherder", "Vollhöfner": "herenboer",
    "Kraftfahrer": "vrachtwagenchauffeur", "Verwaltungsangestellter": "ambtenaar ter secretarie",
    "Bahnbeamter": "spoorwegbeambte", "Bauingenieur": "civiel ingenieur", "Buchhändlerin": "boekhandelaarster",
    "Ärztin": "arts", "Zimmerer": "huistimmerman", "Studentin": "studente", "Bibliothekarin": "bibliothecaresse",
    "Kfz-Meister": "garagehouder", "Steuerfachangestellte": "administratief medewerkster",
    "Dachdeckermeister": "meester-dakdekker", "Nurse": "Nurse", "Floristin": "bloemiste",
    "Konditorin": "banketbakster", "Tischlermeister": "meester-timmerman", "Schneiderin": "kleermaakster",
    "Hausfrau": "huisvrouw", "Zollbeamter": "douanebeambte", "Polizist": "politieagent",
    "Bäckereifachverkäuferin": "bakkerijverkoopster", "Konditormeister": "meester-banketbakker",
    "Buchhalterin": "boekhoudster", "Fernmeldegehilfin": "telefoniste", "Schriftsetzer": "letterzetter",
    "Werkzeugmacher": "gereedschapmaker", "Engineer": "Engineer", "Eisenbahner": "spoorwegman",
    "Bäckermeister": "meester-bakker", "Landmaschinenhändler": "handelaar in landbouwmachines",
    "Zimmermannslehrling": "leerling-timmerman", "Postschaffner": "postbode", "Postbeamter": "postbeambte",
    "Machinist": "Machinist", "Brewery worker": "Brewery worker", "Hebamme": "vroedvrouw",
    "Zimmermann, später Bauunternehmer": "huistimmerman, later aannemer", "Zimmergeselle": "timmermansgezel",
    "Häusling und Tagelöhner": "boerenknecht en dagloner", "Apothekerin": "apothekeres",
    "Bürokauffrau": "secretaresse",
    # nur bei Paten und Zeugen
    "Ackermann": "bouwman", "Lokomotivführer": "locomotiefmachinist",
}
STAND = {"Ehefrau": "echtgenote", "Jungfer": "jongedochter", "Haustochter": "inwonende dochter"}

RELIGION = {"evangelisch-lutherisch": "Nederlands Hervormd", "römisch-katholisch": "rooms-katholiek"}

TODESURSACHEN = {
    "Lungenentzündung": "longontsteking", "Schlaganfall": "beroerte", "Krebs": "kanker",
    "Altersschwäche": "ouderdomszwakte", "Wassersucht": "waterzucht", "Herzinfarkt": "hartinfarct",
    "Entkräftung": "uitputting", "Schlagfluss": "geraaktheid", "Herzversagen": "hartfalen",
    "Nervenfieber": "zenuwkoorts", "Scharlach": "roodvonk", "Tuberkulose": "tuberculose", "Brustfieber": "pleuris",
    "Herzschwäche": "hartzwakte", "Keuchhusten": "kinkhoest", "Masern": "mazelen", "Schwindsucht": "tering",
    "Diphtherie": "difterie", "Brechdurchfall": "braakloop", "Auszehrung": "uittering", "Krämpfe": "stuipen",
    "Lebensschwäche": "levenszwakte", "gefallen": "gesneuveld", "Folgen der Geburt": "kraambed",
    "ertrunken": "verdronken",
    # 18.4.1945: Zwolle war seit dem 14.4. befreit
    "Luftangriff": "ongeval",
}
# Der Gefallene von 1918 (I70) stirbt in den neutralen Niederlanden an der Grippe
PERSONEN = {"I70": {"DEAT.CAUS": "Spaanse griep"}}

PATEN = {"Paten": "Peetouders", "Trauzeugen": "Getuigen"}
ZU = "{beruf} te {ort}"
EHEFRAU_DES = "echtgenote van {name}, {beruf}"
BILDTITEL = "{name}, portret"

FEST = {
    "Militärdienst": "Militaire dienst", "Kirchenbuch": "Kerkboek", "Militär": "Militair",
    "(Pate)": "(peter)", "(Patin)": "(meter)",
}
# Ereignisse, deren englischer Text nicht zu den Niederlanden passt
# Quellentitel wie in den niederländischen Archiven: DTB (doop-, trouw- en begraafboeken), BS (burgerlijke stand)
KIRCHENBUCH = "DTB {ort} {rc}{art} {zeit}"
STANDESAMT = "BS {ort} {art} {zeit}"
BUCHART = {"Taufen": "dopen", "Trauungen": "trouwen", "Begräbnisse": "begraven", "Mischbuch": "dopen, trouwen, begraven",
           "Konfirmationen": "lidmaten", "Geburten": "geboorten", "Heiraten": "huwelijken", "Tode": "overlijden"}
KONFESSION = {"ev.": "", "kath.": "RK "}

# Stufe 3: Autoren und Archive (Quellenliste im Film 2)
STELLEN = {
    "Ev.-luth. Kirchengemeinde {ort}": "Hervormde gemeente {ort}",
    "Kath. Pfarrgemeinde {ort}": "RK parochie {ort}",
    "Ev.-luth. Pfarramt {ort}": "Pastorie {ort}",
    "Standesamt {ort}": "Burgerlijke stand {ort}",
    "Kirchenbuchamt {ort}": "Kerkelijk bureau {ort}",
    "Kreisarchiv {ort}": "Streekarchief {ort}",
    "Pfarrarchiv {ort}": "Kerkarchief {ort}",
    "Stadtarchiv {ort}": "Stadsarchief {ort}",
}
ZUSATZ_TEXTE = {"Milwaukee County court records (invented)": "Gerechtelijk archief Milwaukee County (verzonnen)"}

TEXTE = {
    "Kriegsdienst im Infanterie-Regiment 77": "Dienstplicht tijdens de mobilisatie",
    "Reserve-Infanterie-Regiment 78": "Dienstplicht tijdens de mobilisatie",
    "Mit der „Fulda“ des Norddeutschen Lloyd": "Met de Holland-Amerika Lijn",
    "Ankunft mit der MS „Gripsholm“": "Aankomst via New York",
    # Stufe 2: Texte, die im Film 2 lesbar sind (wtvideo/uebergabe/film2-baumtexte.md), und Notizen der Personen
    'Familienbibel Falkenrath': 'Familiebijbel {f:Falkenrath}',
    'Familie Falkenrath': 'Familie {f:Falkenrath}',
    'Familienbesitz Falkenrath': 'Familiearchief {f:Falkenrath}',
    'Bibel, Hannover: Privilegierte Bibelanstalt, 1861 (Druck); Einträge handschriftlich': 'Bijbel, Amsterdam, 1861 (druk); aantekeningen met de hand',
    'Handschriftliche Einträge auf den Vorsatzblättern, begonnen 1862.': 'Aantekeningen met de hand op de schutbladen, begonnen in 1862.',
    'Einträge wurden teils Jahre später nachgetragen; Daten mit Kirchenbuch/Standesamt abgleichen.': 'Sommige aantekeningen zijn jaren later toegevoegd; data vergelijken met het kerkboek en de burgerlijke stand.',
    'Pate in Abwesenheit (lebt seit 1888 in Milwaukee); bei der Taufe vertreten.': 'Peter bij afwezigheid (woont sinds 1888 in Milwaukee); bij de doop vertegenwoordigd.',
    'Schwester des Vaters': 'Zus van de vader',
    'Die Mutter der Kinder ist unbekannt, eine Heirat ist nicht belegt.': 'De moeder van de kinderen is onbekend; een huwelijk is niet aangetoond.',
    'Leibniz Universität Hannover, Diplom 2010': 'TU Delft, MSc civiele techniek 2010',
    'Hochzeit von Heinrich und Anna, 1924': 'Bruiloft van {v:Heinrich} en {v:Anna}, 1924',
    'Clara reiste 1891 allein über Bremerhaven nach; getraut wurde in der deutschen Gemeinde St. Johannes.': '{v:Clara} reisde in 1891 alleen via {o:Bremerhaven} na; het huwelijk werd in Milwaukee gesloten.',
    'Erste Ehe von Wilhelm Falkenrath.': 'Eerste huwelijk van {n:Wilhelm Falkenrath}.',
    'Kriegstrauung während eines Fronturlaubs.': 'Huwelijk in oorlogstijd.',
    'Als Kind und Lehrling in der Mühle der Eltern.': 'Als kind en leerjongen in de molen van zijn ouders.',
    'Geselle in der Schmiede des Schwagers.': 'Gezel in de smederij van zijn zwager.',
    'Holzhauer, zur Miete.': 'Houthakker, huurder.',
    'Häusling, zur Miete.': 'Landarbeider, huurder.',
    'Witwe, führte die Mühle mit einem Mühlenknecht fort.': 'Weduwe; zette de molen voort met een molenaarsknecht.',
    'Hof 1861 gekauft.': 'Boerderij gekocht in 1861.',
    'Mühle 1865 gekauft.': 'Molen gekocht in 1865.',
    'Müller; Mühle 1790 übernommen.': 'Molenaar; nam de molen in 1790 over.',
    'Nahm die Schmiede des Großvaters wieder in Betrieb.': 'Nam de smederij van zijn grootvader weer in bedrijf.',
    'Schmiede zur Heirat erworben.': 'Smederij bij het huwelijk verworven.',
    'Übernahm den Hof nach dem Tod des Vaters.': 'Nam de boerderij over na de dood van zijn vader.',
    'Schmiede mit Wohnhaus': 'Smederij met woonhuis',
    'Wassermühle mit Wohnhaus': 'Watermolen met woonhuis',
    'Vollhof': 'Boerderij',
    'Vollhof mit 48 Morgen Acker und Wiesen': 'Boerderij met 12 hectare bouw- en weiland',
    'Werkstatt und Wohnhaus Am Heiligen Kreuz': 'Werkplaats en woonhuis aan de Brink',
    'Zog als Geselle von Eschede in die Stadt': 'Trok als gezel van {o:Eschede} naar de stad',
    'Blieb als jüngster Sohn in Eschede und übernahm die Anbauerstelle seines Vaters.': 'Bleef als jongste zoon in {o:Eschede} en nam het keuterbedrijf van zijn vader over.',
    'Blieb unverheiratet und lebte bis zuletzt im Elternhaus an der Ilmenau.': 'Bleef ongehuwd en woonde tot het laatst in het ouderlijk huis aan de IJssel.',
    'Bruder von Catharine Rosskamp geb. Behnke: Jonas stammt über zwei Linien von ihren Eltern ab (Ahnenschwund).': 'Broer van {n:Catharine Rosskamp} geb. {f:Behnke}: {v:Jonas} stamt via twee lijnen van haar ouders af (kwartierverlies).',
    'Ertrank beim Flößen auf der Aller. Unverheiratet.': 'Verdronken in de IJssel. Ongehuwd.',
    'Führte die Bäckerei Krümmel nach dem Tod des Schwiegervaters unter eigenem Namen weiter.': 'Zette na de dood van zijn schoonvader bakkerij {f:Krümmel} onder eigen naam voort.',
    'Gefallen bei Orjol. Die Ehe blieb kinderlos.': 'Gesneuveld bij Siracusa. Het huwelijk bleef kinderloos.',
    'Gefallen zwei Wochen vor dem Waffenstillstand. Sein Bruder Heinrich hat die Nachricht nie verwunden.': 'Overleden aan de Spaanse griep, twee weken voor de wapenstilstand. Zijn broer {v:Heinrich} is er nooit overheen gekomen.',
    'Ging als Neunzehnjähriger nach Amerika und holte 1891 seine Verlobte nach.\nSein Bauunternehmen in Milwaukee bestand bis 1938.': 'Vertrok op zijn negentiende naar Amerika en liet in 1891 zijn verloofde overkomen.\nZijn bouwbedrijf in Milwaukee bestond tot 1938.',
    'In der Familie „Ernie“. Blieb unverheiratet.': 'In de familie "Ernie" genoemd. Bleef ongehuwd.',
    'Kam als junges Mädchen aus dem Paderborner Land als Dienstmagd nach Lüneburg; katholisch getauft, evangelisch getraut.': 'Kwam als jong meisje uit de omgeving van {o:Paderborn} als dienstmeid naar {o:Lüneburg}; rooms-katholiek gedoopt, hervormd getrouwd.',
    'Kam bei einem Luftangriff in den letzten Kriegstagen ums Leben.': 'Kwam om bij een ongeval in de laatste weken van de oorlog.',
    'Mit ihm beginnen die Einträge in der Familienbibel.': 'Met hem beginnen de aantekeningen in de familiebijbel.',
    'Starb wenige Stunden nach der Geburt ihres Sohnes Dieter.': 'Stierf enkele uren na de geboorte van haar zoon {v:Dieter}.',
    'Unverheiratet. Führte über Jahrzehnte die Familienchronik, aus der viele Angaben dieses Stammbaums stammen.': 'Ongehuwd. Hield tientallen jaren de familiekroniek bij, waaruit veel gegevens van deze stamboom komen.',
    'Unverheiratet. Holte, so die Familienchronik, „halb Celle auf die Welt“.': 'Ongehuwd. Volgens de familiekroniek hielp zij "half {o:Celle} ter wereld".',
    'Wanderte 1952 nach Amerika aus und kam zunächst bei Walter Falkenrath unter, dem Vetter seines Vaters,\ndessen Familie seit 1888 in Milwaukee lebte.': 'Emigreerde in 1952 naar Amerika en vond eerst onderdak bij {n:Walter Falkenrath}, de neef van zijn vader,\nwiens familie sinds 1888 in Milwaukee woonde.',
    'Ältester bekannter Träger des Namens. Seine Frau wird in den Taufeinträgen der Kinder nicht genannt.': 'Oudst bekende drager van de naam. Zijn vrouw wordt in de doopinschrijvingen van de kinderen niet genoemd.',
    'Übernahm 1931 das Gasthaus „Zum Allerkrug“ seines Vaters.': 'Nam in 1931 de herberg van zijn vader over.',
    'Übernahm 1956 die Tischlerei seines Vaters.\nIn der Familie erzählt man, er habe jede Schublade im Haus selbst gebaut.': 'Nam in 1956 de timmerwerkplaats van zijn vader over.\nIn de familie vertelt men dat hij elke la in huis zelf heeft gemaakt.',
    'Urkundensammlung Familie Falkenrath': 'Akten van de familie {f:Falkenrath}',
    'verschiedene Standesämter und Pfarrämter': 'Diverse burgerlijke standen en parochies',
    'Stammbuch mit Eintragungen von Heirat, Geburten der Kinder und kirchlicher Trauung.': 'Trouwboekje met het huwelijk en de geboorten van de kinderen.',
    # Stufe 3: Archive
    'Diözesanarchiv Paderborn (erfunden)': 'Bisschoppelijk archief {o:Paderborn} (verzonnen)',
    'Personenstandsarchiv Hamburg (erfunden)': 'Archief burgerlijke stand {o:Hamburg} (verzonnen)',
    'KirchenbuchDigital (erfundenes Online-Archiv)': 'KerkboekenOnline (verzonnen online archief)',
    'Heimatverein Eschede, Archiv': 'Historische vereniging {o:Eschede}, archief',
}

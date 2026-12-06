"""Tabellen für die französische Fassung des Demo-Stammbaums: Familie Morel aus Cluny (Stufe 2, nicht veröffentlicht).

Namen, Orte, Berufe, Konfession und Todesursachen sind übersetzt. Texte, Quellenmuster und die amerikanischen
Zusätze kommen aus der englischen Fassung (BASIS = 'en'), die Platzhalter darin lösen die Namen und Orte hier auf.
Henri Morel, Anne Roussel, Guillaume, Charles Morel, Louise Vasseur, Cluny, catholique und menuisier stammen aus
dem französischen Film 1 (wtvideo/texte/fr/film1.drehbuch).

Die Kernlandschaft ist das Clunisois (Saône-et-Loire). Lüneburg mit seiner Saline wird Salins-les-Bains (Saline bis
1962), der katholische Paderborner Zweig wird umgekehrt zum lutherischen Pays de Montbéliard. Frankreich kennt seit
der Revolution die Ziviltrauung vor der kirchlichen (Code pénal Art. 433-21), daher bleiben beide Heiraten getrennt.
Gefallene: Verdun (Dienst 1916–1918), Guise (27.10.1918, Bataille de la Serre), Orel (12.7.1943, Normandie-Niemen).
"""

BASIS = "en"
DATEI = "morel"
SPRACHE = "French"
KOPFNOTIZ = ("Arbre de démonstration de la famille Morel.\n"
             "Dérivé de l'arbre allemand de la famille Falkenrath, version {version}. Personnes et dates inventées. "
             "Données et images : CC0. Version de travail, une partie des notes est encore en anglais.")
HEIRAT_ZUSAMMENLEGEN = False

NACHNAMEN = {
    "Falkenrath": "Morel", "Rosskamp": "Roussel", "Wichmann": "Vasseur",
    "Mohwinkel": "Moulin", "Oberlin": "Aubry", "Meyer": "Mercier", "Wrede": "Renaud", "Oetzmann": "Ozanne",
    "Schulze": "Chevalier", "Ilgner": "Gillet", "Krümmel": "Cretin", "Brammer": "Brunet", "Hagedorn": "Lambert",
    "Eggers": "Gauthier", "Cordes": "Cordier", "Schnehage": "Chanut", "Riebesell": "Ribot", "Stegen": "Thevenet",
    "Harms": "Jacquet", "Garbers": "Garnier", "Ohlhoff": "Olivier", "Lüders": "Lagrange", "Kleine": "Japy",
    "Voss": "Fournier", "Rathmann": "Ravier", "Wittkopf": "Vincent", "Behnke": "Bouchard", "Marquardt": "Marchand",
    "Winkelmann": "Vernet", "Wulf": "Leloup", "Hinrichs": "Henriot", "Pohlmann": "Paquet", "Plate": "Plassard",
    "Hartmann": "Hugon", "Müller": "Meunier", "Jürgens": "Joly", "Drewes": "Duc", "Meinecke": "Mathieu",
    "Bruns": "Brun", "Ebeling": "Esnault", "Marwede": "Martin", "Behrens": "Bonnot", "Brandes": "Brossard",
    "Gerdau": "Guillot", "Rüther": "Méquillet", "Burmester": "Bourgeois", "Wiebe": "Vivier", "Ahlers": "Allard",
    "Timmermann": "Charpentier", "Reese": "Rey", "Rabe": "Raby", "Dammann": "Dumont", "Wöhler": "Voisin",
    "Soltmann": "Saulnier", "Bock": "Boucher", "Peters": "Perrin", "Kass": "Chassagne", "Bartels": "Barthélemy",
    "Meyerhof": "Maillard", "Bostelmann": "Bosson", "Lange": "Lelong", "Tödter": "Thomas", "Kahle": "Callot",
    "Gaede": "Gaudry", "Klingebiel": "Clément", "Kröger": "Crozet", "Hoops": "Huguet", "Heitmann": "Hébert",
    "Sandvoss": "Sauvageot", "Neumann": "Neveu", "Thielbar": "Thibault", "Kruse": "Couturier", "Sandmann": "Sandoz",
    "Reinecke": "Renard", "Lüdemann": "Lemaire", "Steinbach": "Pierron", "Brinkmann": "Surleau",
    "Schröder": "Sarrazin", "Peemöller": "Pelletier", "Niebuhr": "Nicolas", "Könecke": "Quenot", "Lühmann": "Lhomme",
    # bleiben: Einwanderer und Amerikaner
    "Wolniak": "Wolniak", "Li": "Li", "Miller": "Miller", "Keller": "Keller", "Lindgren": "Lindgren",
    # nur bei Paten und Zeugen ohne Datensatz
    "Ahrens": "Arnoux", "Bockelmann": "Bocquet", "Bohlmann": "Boulanger", "Cohrs": "Colin", "Dierks": "Dupuis",
    "Dralle": "Druet", "Füller": "Foulon", "Heuer": "Huet", "Hogrefe": "Hugonnet", "Hoppe": "Honoré",
    "Kleeschulte": "Clavel", "Lütkehaus": "Lutz", "Rüsing": "Roussey", "Schäfers": "Berger", "Stöver": "Étienne",
    "Söhl": "Sallé", "Thies": "Thiébaud", "Tölle": "Tissot", "Vollmer": "Valette", "Wiese": "Desprez",
    "Wolters": "Gautheron",
}

VORNAMEN = {
    # Männer
    "Heinrich": "Henri", "Johann": "Jean", "Friedrich": "Frédéric", "Wilhelm": "Guillaume", "Ernst": "Eugène",
    "Christoph": "Christophe", "Jürgen": "Jules", "Hans": "Jacques", "Georg": "Georges", "Hermann": "Honoré",
    "Ludwig": "Louis", "Carl": "Charles", "August": "Auguste", "Hinrich": "Benoît", "Jonas": "Jonas",
    "Herbert": "Bertrand", "Otto": "Octave", "Peter": "Pierre", "Günter": "Guy", "Kurt": "Marcel", "Heinz": "René",
    "Christian": "Christian", "Joachim": "Joachim", "Wolfgang": "Alain", "Michael": "Michael", "Werner": "Roger",
    "Karl": "Lucien", "Walter": "Gaston", "Gustav": "Gustave", "Franz": "Firmin", "Anton": "Antoine",
    "Rudolf": "Raoul", "Frank": "Frank", "Paul": "Paul", "Claus": "Claude", "Richard": "Richard",
    "Bernhard": "Bernard", "Erich": "Edmond", "Rainer": "Raymond", "Klaus": "Patrick", "Tobias": "Mathis",
    "Lukas": "Lucas", "Emil": "Émile", "Tomasz": "Tomasz", "Leon": "Léo", "Florian": "Florian", "Bernd": "Didier",
    "Rolf": "Rodolphe", "Sven": "Stéphane", "Holger": "Hervé", "Dirk": "Denis", "Dieter": "Daniel",
    "Horst": "Hector", "Manfred": "Michel", "Robert": "Robert", "Albert": "Albert", "Ernest": "Ernest",
    "Jacob": "Jacob", "Fritz": "Fred", "Gerhard": "Gérard", "Helmut": "Hubert", "Ben": "Benjamin",
    "Sebastian": "Sébastien", "Finn": "Nathan", "Jan": "Yann", "Torsten": "Thierry", "Wei": "Wei",
    "Andreas": "André", "Joseph": "Joseph", "Martin": "Martin",
    # Frauen
    "Anna": "Anne", "Sophie": "Sophie", "Dorothee": "Claudine", "Catharine": "Catherine", "Wilhelmine": "Guillemette",
    "Charlotte": "Charlotte", "Ilse": "Isabelle", "Louise": "Léonie", "Caroline": "Caroline", "Catharina": "Christine",
    "Petra": "Pascale", "Dorothea": "Louise", "Marie": "Mariette", "Maria": "Marie", "Elisabeth": "Élisabeth",
    "Johanne": "Jeanne", "Ursula": "Ursule", "Emma": "Emma", "Auguste": "Augustine", "Margarethe": "Marguerite",
    "Hildegard": "Germaine", "Elfriede": "Odette", "Frieda": "Yvonne", "Henriette": "Henriette", "Erna": "Simone",
    "Lea": "Léa", "Karin": "Corinne", "Renate": "Renée", "Minna": "Mélanie", "Friederike": "Frédérique",
    "Magdalena": "Madeleine", "Käthe": "Suzanne", "Gisela": "Gisèle", "Hanna": "Annette", "Julia": "Julie",
    "Gerda": "Gilberte", "Irmgard": "Irène", "Gertrud": "Gertrude", "Elise": "Élise", "Martha": "Marthe",
    "Luise": "Lucie", "Ilsabe": "Isabeau", "Emilie": "Émilie", "Sabine": "Sabine", "Lina": "Céline",
    "Helga": "Hélène", "Nicole": "Nicole", "Mira": "Myriam", "Ida": "Ida", "Lena": "Laura", "Nele": "Chloé",
    "Katja": "Aurélie", "Emily": "Emily", "Ute": "Odile", "Anke": "Amandine", "Susan": "Susan", "Andrea": "Andrée",
    "Hannelore": "Éléonore", "Margarete": "Jacqueline", "Ingrid": "Monique", "Helen": "Helen", "Dorothy": "Dorothy",
    "Berta": "Berthe", "Mathilde": "Mathilde", "Birgit": "Béatrice", "Pauline": "Pauline", "Else": "Alice",
    "Ruth": "Ruth", "Clara": "Claire", "Franziska": "Francine", "Bertha": "Albertine", "Hedwig": "Edwige",
    "Anneliese": "Annick", "Katrin": "Karine", "Brigitte": "Brigitte", "Sarah": "Sarah", "Engel": "Angèle",
    "Margaretha": "Margot",
}

# Ort im Baum -> (Ort französisch, Breite, Länge); Koordinaten von OpenStreetMap (Nominatim), Dezember 2026.
# Zweite Stufe wie im Film: die alte Provinz (Bourgogne, Franche-Comté …), nicht die Region von 2016.
ORTE = {
    "Celle, Niedersachsen, Deutschland": ("Cluny, Bourgogne, France", 46.4339, 4.6576),
    "Eschede, Celle, Niedersachsen, Deutschland": ("Lournand, Bourgogne, France", 46.4572, 4.6479),
    "Beedenbostel, Celle, Niedersachsen, Deutschland": ("Jalogny, Bourgogne, France", 46.4184, 4.6307),
    "Hermannsburg, Celle, Niedersachsen, Deutschland": ("Cormatin, Bourgogne, France", 46.5438, 4.6869),
    "Wietze, Celle, Niedersachsen, Deutschland": ("Massilly, Bourgogne, France", 46.4905, 4.6729),
    "Unterlüß, Celle, Niedersachsen, Deutschland": ("Mazille, Bourgogne, France", 46.3923, 4.6013),
    "Bergen, Celle, Niedersachsen, Deutschland": ("Salornay-sur-Guye, Bourgogne, France", 46.5186, 4.5961),
    "Winsen (Aller), Celle, Niedersachsen, Deutschland": ("Taizé, Bourgogne, France", 46.5128, 4.6771),
    "Lüneburg, Niedersachsen, Deutschland": ("Salins-les-Bains, Franche-Comté, France", 46.9402, 5.8779),
    "Amelinghausen, Lüneburg, Niedersachsen, Deutschland": ("Arbois, Franche-Comté, France", 46.9032, 5.7728),
    "Dahlenburg, Lüneburg, Niedersachsen, Deutschland": ("Poligny, Franche-Comté, France", 46.8348, 5.7087),
    "Uelzen, Niedersachsen, Deutschland": ("Tournus, Bourgogne, France", 46.5617, 4.9122),
    "Bad Bevensen, Uelzen, Niedersachsen, Deutschland": ("Bourbon-Lancy, Bourgogne, France", 46.6194, 3.7738),
    "Bienenbüttel, Uelzen, Niedersachsen, Deutschland": ("Lugny, Bourgogne, France", 46.4721, 4.8113),
    "Ebstorf, Uelzen, Niedersachsen, Deutschland": ("Paray-le-Monial, Bourgogne, France", 46.4506, 4.1178),
    "Suderburg, Uelzen, Niedersachsen, Deutschland": ("Charolles, Bourgogne, France", 46.4353, 4.2731),
    "Hankensbüttel, Gifhorn, Niedersachsen, Deutschland": ("Autun, Bourgogne, France", 46.9510, 4.2989),
    "Soltau, Heidekreis, Niedersachsen, Deutschland": ("Lons-le-Saunier, Franche-Comté, France", 46.6727, 5.5590),
    "Hannover, Niedersachsen, Deutschland": ("Lyon, Lyonnais, France", 45.7578, 4.8320),
    "Braunschweig, Niedersachsen, Deutschland": ("Dijon, Bourgogne, France", 47.3216, 5.0415),
    "Hamburg, Deutschland": ("Paris, Île-de-France, France", 48.8589, 2.3200),
    "Bremen, Deutschland": ("Le Havre, Normandie, France", 49.4939, 0.1080),
    "Bremerhaven, Deutschland": ("Le Havre, Normandie, France", 49.4939, 0.1080),
    "Paderborn, Nordrhein-Westfalen, Deutschland": ("Montbéliard, Franche-Comté, France", 47.5102, 6.7978),
    "Delbrück, Paderborn, Nordrhein-Westfalen, Deutschland": ("Audincourt, Franche-Comté, France", 47.4820, 6.8414),
    "Salzkotten, Paderborn, Nordrhein-Westfalen, Deutschland": ("Héricourt, Franche-Comté, France", 47.5752, 6.7625),
    # nur I70 (gefallen 27.10.1918): die 1re armée stand an diesem Tag vor Guise (Bataille de la Serre)
    "Cambrai, Nord, Frankreich": ("Guise, Picardie, France", 49.8982, 3.6263),
    # nur I21 (Dienst 1916–1918)
    "Langemark, Westflandern, Belgien": ("Verdun, Lorraine, France", 49.1589, 5.3867),
    # nur I24 (12.7.1943): Jagdgruppe Normandie-Niemen, Kämpfe um Orel im Juli 1943
    "Orjol, Russland": ("Orel, Russie", 52.9709, 36.0642),
    "Milwaukee, Wisconsin, USA": ("Milwaukee, Wisconsin, États-Unis", 43.0389, -87.9065),
    "Suzhou, Jiangsu, China": ("Suzhou, Jiangsu, Chine", 31.2989, 120.5853),
}
GEBAEUDE = {
    "Hof Nr. 1 (Mühle)": "Le Moulin", "Haus Nr. 7 (Schmiede)": "La Forge",
    "Hof Nr. 3": "Ferme de l'Église", "Haus Nr. 12 (Häuslingshaus)": "Maison du journalier",
}

BERUFE = {
    "Näherin": "couturière", "Landwirt": "cultivateur", "Dienstmagd": "domestique", "Schmied": "maréchal-ferrant",
    "Verkäuferin": "vendeuse", "Kaufmann": "négociant", "Müller": "meunier", "Anbauer": "petit cultivateur",
    "Tischler": "menuisier", "Hofbesitzer": "propriétaire", "Handwerksmeister": "maître artisan",
    "Lehrerin": "institutrice", "Zimmermann": "charpentier", "Informatiker": "informaticien",
    "Kontoristin": "employée de bureau", "Böttcher": "tonnelier", "Halbhöfner": "métayer", "Krüger": "aubergiste",
    "Krankenschwester": "infirmière", "Sattler": "bourrelier", "Kötner": "vigneron", "Elektriker": "électricien",
    "Salinenarbeiter": "ouvrier de la saline", "Salzsieder": "saunier",
    "Schuhmacher": "cordonnier", "Holzhauer": "bûcheron", "Tagelöhner": "journalier",
    "Bahnarbeiter": "poseur de voies", "Ingenieur": "ingénieur", "Elektroniker": "électronicien",
    "Lehrer": "instituteur", "Gastwirt": "cafetier", "Häusling": "valet de ferme", "Maurer": "tailleur de pierre",
    "Leinweber": "tisserand", "Brinksitzer": "manouvrier", "Maschinenschlosser": "mécanicien",
    "Erzieherin": "éducatrice", "Teacher": "Teacher", "Schlosser": "serrurier", "Stellmacher": "charron",
    "Förster": "garde forestier", "Schäfer": "berger", "Vollhöfner": "fermier", "Kraftfahrer": "chauffeur routier",
    "Verwaltungsangestellter": "employé de mairie", "Bahnbeamter": "employé des chemins de fer",
    "Bauingenieur": "ingénieur en génie civil", "Buchhändlerin": "libraire", "Ärztin": "médecin",
    "Zimmerer": "charpentier", "Studentin": "étudiante", "Bibliothekarin": "bibliothécaire",
    "Kfz-Meister": "garagiste", "Steuerfachangestellte": "assistante fiscale",
    "Dachdeckermeister": "maître couvreur", "Nurse": "Nurse", "Floristin": "fleuriste", "Konditorin": "pâtissière",
    "Tischlermeister": "maître menuisier", "Schneiderin": "tailleuse", "Hausfrau": "sans profession",
    "Zollbeamter": "douanier", "Polizist": "policier", "Bäckereifachverkäuferin": "vendeuse en boulangerie",
    "Konditormeister": "maître pâtissier", "Buchhalterin": "comptable", "Fernmeldegehilfin": "téléphoniste",
    "Schriftsetzer": "typographe", "Werkzeugmacher": "outilleur", "Engineer": "Engineer",
    "Eisenbahner": "cheminot", "Bäckermeister": "maître boulanger",
    "Landmaschinenhändler": "marchand de machines agricoles", "Zimmermannslehrling": "apprenti charpentier",
    "Postschaffner": "facteur", "Postbeamter": "employé des postes", "Machinist": "Machinist",
    "Brewery worker": "Brewery worker", "Hebamme": "sage-femme",
    "Zimmermann, später Bauunternehmer": "charpentier, puis entrepreneur", "Zimmergeselle": "compagnon charpentier",
    "Häusling und Tagelöhner": "valet de ferme et journalier", "Apothekerin": "pharmacienne",
    "Bürokauffrau": "secrétaire",
    # nur bei Paten und Zeugen
    "Ackermann": "laboureur", "Lokomotivführer": "mécanicien de locomotive",
}
STAND = {"Ehefrau": "épouse", "Jungfer": "fille", "Haustochter": "fille de la maison"}

RELIGION = {"evangelisch-lutherisch": "catholique", "römisch-katholisch": ("luthérien", "luthérienne")}

TODESURSACHEN = {
    "Lungenentzündung": "pneumonie", "Schlaganfall": "accident vasculaire cérébral", "Krebs": "cancer",
    "Altersschwäche": "vieillesse", "Wassersucht": "hydropisie", "Herzinfarkt": "infarctus", "Entkräftung": "épuisement",
    "Schlagfluss": "apoplexie", "Herzversagen": "insuffisance cardiaque", "Nervenfieber": "fièvre nerveuse",
    "Scharlach": "scarlatine", "Tuberkulose": "tuberculose", "Brustfieber": "pleurésie",
    "Herzschwäche": "faiblesse cardiaque", "Keuchhusten": "coqueluche", "Masern": "rougeole", "Schwindsucht": "phtisie",
    "Diphtherie": "diphtérie", "Brechdurchfall": "diarrhée", "Auszehrung": "consomption", "Krämpfe": "convulsions",
    "Lebensschwäche": "débilité congénitale", "gefallen": "mort au combat", "Folgen der Geburt": "suites de couches",
    "ertrunken": "noyade",
    # 18.4.1945: in Frankreich gab es zu dieser Zeit keine Luftangriffe mehr
    "Luftangriff": "accident",
}

PATEN = {"Paten": "Parrains", "Trauzeugen": "Témoins"}
ZU = "{beruf} à {ort}"
EHEFRAU_DES = "épouse de {name}, {beruf}"
BILDTITEL = "{name}, portrait"

FEST = {
    "Militärdienst": "Service militaire", "Kirchenbuch": "Registre paroissial", "Militär": "Militaire",
    "(Pate)": "(parrain)", "(Patin)": "(marraine)",
}
# Ereignisse, deren englischer Text nicht zu Frankreich passt
# Quellentitel wie in den Findbüchern der Archives départementales: Ort, Registerart, Jahre
KIRCHENBUCH = "{ort}, registre paroissial{rc}, {art} {zeit}"
STANDESAMT = "{ort}, état civil, {art} {zeit}"
BUCHART = {"Taufen": "baptêmes", "Trauungen": "mariages", "Begräbnisse": "sépultures", "Mischbuch": "BMS",
           "Konfirmationen": "confirmations", "Geburten": "naissances", "Heiraten": "mariages", "Tode": "décès"}
KONFESSION = {"ev.": "", "kath.": " luthérien"}

# Stufe 3: Autoren und Archive (Quellenliste im Film 2); "de" vor Vokal wird zu "d'" (ELISION)
ELISION = True
STELLEN = {
    "Ev.-luth. Kirchengemeinde {ort}": "Paroisse de {ort}",
    "Kath. Pfarrgemeinde {ort}": "Paroisse luthérienne de {ort}",
    "Ev.-luth. Pfarramt {ort}": "Presbytère de {ort}",
    "Standesamt {ort}": "Mairie de {ort}",
    "Kirchenbuchamt {ort}": "Archives diocésaines, {ort}",
    "Kreisarchiv {ort}": "Archives départementales, {ort}",
    "Pfarrarchiv {ort}": "Archives paroissiales de {ort}",
    "Stadtarchiv {ort}": "Archives municipales de {ort}",
}
ZUSATZ_TEXTE = {"Milwaukee County court records (invented)": "Archives judiciaires du comté de Milwaukee (fictives)"}

TEXTE = {
    "Kriegsdienst im Infanterie-Regiment 77": "Service dans l'infanterie",
    "Reserve-Infanterie-Regiment 78": "Régiment d'infanterie de réserve",
    "Mit der „Fulda“ des Norddeutschen Lloyd": "Au départ du Havre",
    "Ankunft mit der MS „Gripsholm“": "Arrivée par New York",
    # Stufe 2: Texte, die im Film 2 lesbar sind (wtvideo/uebergabe/film2-baumtexte.md), und Notizen der Personen
    'Familienbibel Falkenrath': 'Bible de la famille {f:Falkenrath}',
    'Familie Falkenrath': 'Famille {f:Falkenrath}',
    'Familienbesitz Falkenrath': 'Papiers de la famille {f:Falkenrath}',
    'Bibel, Hannover: Privilegierte Bibelanstalt, 1861 (Druck); Einträge handschriftlich': 'Bible, Paris, 1861 (imprimé) ; inscriptions manuscrites',
    'Handschriftliche Einträge auf den Vorsatzblättern, begonnen 1862.': 'Inscriptions manuscrites sur les pages de garde, commencées en 1862.',
    'Einträge wurden teils Jahre später nachgetragen; Daten mit Kirchenbuch/Standesamt abgleichen.': "Certaines inscriptions ont été ajoutées des années plus tard ; comparer les dates avec les registres paroissiaux et l'état civil.",
    'Pate in Abwesenheit (lebt seit 1888 in Milwaukee); bei der Taufe vertreten.': 'Parrain absent (vit à Milwaukee depuis 1888) ; représenté au baptême.',
    'Schwester des Vaters': 'Soeur du père',
    'Die Mutter der Kinder ist unbekannt, eine Heirat ist nicht belegt.': "La mère des enfants est inconnue ; aucun mariage n'est attesté.",
    'Leibniz Universität Hannover, Diplom 2010': "INSA Lyon, diplôme d'ingénieur 2010",
    'Hochzeit von Heinrich und Anna, 1924': "Mariage d'{v:Heinrich} et d'{v:Anna}, 1924",
    'Clara reiste 1891 allein über Bremerhaven nach; getraut wurde in der deutschen Gemeinde St. Johannes.': '{v:Clara} le rejoignit seule en 1891 par {o:Bremerhaven} ; le mariage eut lieu à Milwaukee.',
    'Erste Ehe von Wilhelm Falkenrath.': 'Premier mariage de {n:Wilhelm Falkenrath}.',
    'Kriegstrauung während eines Fronturlaubs.': 'Mariage en temps de guerre.',
    'Als Kind und Lehrling in der Mühle der Eltern.': 'Enfant puis apprenti au moulin de ses parents.',
    'Geselle in der Schmiede des Schwagers.': 'Compagnon à la forge de son beau-frère.',
    'Holzhauer, zur Miete.': 'Bûcheron, locataire.',
    'Häusling, zur Miete.': 'Journalier agricole, locataire.',
    'Witwe, führte die Mühle mit einem Mühlenknecht fort.': 'Veuve ; continua le moulin avec un aide-meunier.',
    'Hof 1861 gekauft.': 'Ferme achetée en 1861.',
    'Mühle 1865 gekauft.': 'Moulin acheté en 1865.',
    'Müller; Mühle 1790 übernommen.': 'Meunier ; reprit le moulin en 1790.',
    'Nahm die Schmiede des Großvaters wieder in Betrieb.': 'Remit en activité la forge de son grand-père.',
    'Schmiede zur Heirat erworben.': 'Forge acquise lors de son mariage.',
    'Übernahm den Hof nach dem Tod des Vaters.': 'Reprit la ferme à la mort de son père.',
    'Schmiede mit Wohnhaus': "Forge avec maison d'habitation",
    'Wassermühle mit Wohnhaus': "Moulin à eau avec maison d'habitation",
    'Vollhof': 'Ferme',
    'Vollhof mit 48 Morgen Acker und Wiesen': 'Ferme de 12 hectares de terres et de prés',
    'Werkstatt und Wohnhaus Am Heiligen Kreuz': "Atelier et maison d'habitation près de l'abbaye",
    'Zog als Geselle von Eschede in die Stadt': 'Quitta {o:Eschede} pour la ville comme compagnon',
    'Blieb als jüngster Sohn in Eschede und übernahm die Anbauerstelle seines Vaters.': 'Resta à {o:Eschede} comme plus jeune fils et reprit la petite exploitation de son père.',
    'Blieb unverheiratet und lebte bis zuletzt im Elternhaus an der Ilmenau.': "Resta célibataire et vécut jusqu'à la fin dans la maison familiale au bord de la Grosne.",
    'Bruder von Catharine Rosskamp geb. Behnke: Jonas stammt über zwei Linien von ihren Eltern ab (Ahnenschwund).': 'Frère de {n:Catharine Rosskamp} née {f:Behnke} : {v:Jonas} descend de leurs parents par deux lignes (implexe).',
    'Ertrank beim Flößen auf der Aller. Unverheiratet.': 'Se noya dans la Grosne. Célibataire.',
    'Führte die Bäckerei Krümmel nach dem Tod des Schwiegervaters unter eigenem Namen weiter.': 'Après la mort de son beau-père, continua la boulangerie {f:Krümmel} sous son propre nom.',
    'Gefallen bei Orjol. Die Ehe blieb kinderlos.': "Mort au combat près d'Orel. Le couple n'eut pas d'enfants.",
    'Gefallen zwei Wochen vor dem Waffenstillstand. Sein Bruder Heinrich hat die Nachricht nie verwunden.': "Mort au combat deux semaines avant l'armistice. Son frère {v:Heinrich} ne s'en est jamais remis.",
    'Ging als Neunzehnjähriger nach Amerika und holte 1891 seine Verlobte nach.\nSein Bauunternehmen in Milwaukee bestand bis 1938.': "Partit pour l'Amérique à dix-neuf ans et fit venir sa fiancée en 1891.\nSon entreprise de construction à Milwaukee exista jusqu'en 1938.",
    'In der Familie „Ernie“. Blieb unverheiratet.': 'Appelé "Ernie" dans la famille. Resta célibataire.',
    'Kam als junges Mädchen aus dem Paderborner Land als Dienstmagd nach Lüneburg; katholisch getauft, evangelisch getraut.': "Vint jeune fille du pays de {o:Paderborn} à {o:Lüneburg} comme domestique ; baptisée luthérienne, mariée à l'église catholique.",
    'Kam bei einem Luftangriff in den letzten Kriegstagen ums Leben.': 'Mort dans un accident pendant les dernières semaines de la guerre.',
    'Mit ihm beginnen die Einträge in der Familienbibel.': 'Les inscriptions de la Bible familiale commencent avec lui.',
    'Starb wenige Stunden nach der Geburt ihres Sohnes Dieter.': 'Mourut quelques heures après la naissance de son fils {v:Dieter}.',
    'Unverheiratet. Führte über Jahrzehnte die Familienchronik, aus der viele Angaben dieses Stammbaums stammen.': "Célibataire. Tint pendant des décennies la chronique familiale, d'où viennent beaucoup d'informations de cet arbre.",
    'Unverheiratet. Holte, so die Familienchronik, „halb Celle auf die Welt“.': 'Célibataire. Selon la chronique familiale, elle "mit au monde la moitié de {o:Celle}".',
    'Wanderte 1952 nach Amerika aus und kam zunächst bei Walter Falkenrath unter, dem Vetter seines Vaters,\ndessen Familie seit 1888 in Milwaukee lebte.': "Émigra en Amérique en 1952 et logea d'abord chez {n:Walter Falkenrath}, cousin de son père,\ndont la famille vivait à Milwaukee depuis 1888.",
    'Ältester bekannter Träger des Namens. Seine Frau wird in den Taufeinträgen der Kinder nicht genannt.': "Plus ancien porteur connu du nom. Sa femme n'est pas nommée dans les actes de baptême des enfants.",
    'Übernahm 1931 das Gasthaus „Zum Allerkrug“ seines Vaters.': "Reprit en 1931 l'auberge de son père.",
    'Übernahm 1956 die Tischlerei seines Vaters.\nIn der Familie erzählt man, er habe jede Schublade im Haus selbst gebaut.': "Reprit en 1956 la menuiserie de son père.\nDans la famille, on raconte qu'il avait fait lui-même chaque tiroir de la maison.",
    'Urkundensammlung Familie Falkenrath': 'Documents de la famille {f:Falkenrath}',
    'verschiedene Standesämter und Pfarrämter': "Divers bureaux d'état civil et paroisses",
    'Stammbuch mit Eintragungen von Heirat, Geburten der Kinder und kirchlicher Trauung.': 'Livret de famille avec le mariage et les naissances des enfants.',
    # Stufe 3: Archive
    'Diözesanarchiv Paderborn (erfunden)': 'Archives luthériennes de {o:Paderborn} (fictives)',
    'Personenstandsarchiv Hamburg (erfunden)': "Archives de l'état civil de {o:Hamburg} (fictives)",
    'KirchenbuchDigital (erfundenes Online-Archiv)': 'RegistresEnLigne (archives en ligne fictives)',
    'Heimatverein Eschede, Archiv': "Société d'histoire locale de {o:Eschede}, archives",
}

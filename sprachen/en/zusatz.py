"""Belege für den amerikanischen Zweig der Familie Hartley (Milwaukee), nur in der englischen Fassung.

Zählbezirke, Blätter, Bände und Nummern sind erfunden. Die Quellenarten und ihre Fundstellen folgen den
amerikanischen Unterlagen: Volkszählungen 1900 bis 1950 mit Zählbezirk (ED), Blatt und Zeile; Passagierlisten des
Hafens New York (Mikrofilm M237 bis 1897, T715 ab 1897); Einbürgerung vor dem 27.9.1906 bei einem beliebigen
Gericht, danach mit Antrag (Petition) beim Bundesgericht; Standesfälle in Wisconsin bis 30.9.1907 bei der
Wisconsin Historical Society, danach beim County. Lebende Personen bekommen keine Belege.

ableiten.py hängt DATENSAETZE an, fügt EREIGNISSE in die Personen ein und BELEGE an vorhandene Ereignisse.
"""

MILWAUKEE = "2 PLAC Milwaukee, Wisconsin, USA\n3 MAP\n4 LATI N43.0389\n4 LONG W87.9065"

DATENSAETZE = """\
0 @S901@ SOUR
1 TITL United States Census 1900, Wisconsin, Milwaukee County
1 AUTH Bureau of the Census
1 PUBL NARA microfilm publication T623
1 REPO @R901@
0 @S902@ SOUR
1 TITL United States Census 1910, Wisconsin, Milwaukee County
1 AUTH Bureau of the Census
1 PUBL NARA microfilm publication T624
1 REPO @R901@
0 @S903@ SOUR
1 TITL United States Census 1920, Wisconsin, Milwaukee County
1 AUTH Bureau of the Census
1 PUBL NARA microfilm publication T625
1 REPO @R901@
0 @S904@ SOUR
1 TITL United States Census 1930, Wisconsin, Milwaukee County
1 AUTH Bureau of the Census
1 PUBL NARA microfilm publication T626
1 REPO @R901@
0 @S905@ SOUR
1 TITL United States Census 1940, Wisconsin, Milwaukee County
1 AUTH Bureau of the Census
1 PUBL NARA microfilm publication T627
1 REPO @R901@
0 @S906@ SOUR
1 TITL United States Census 1950, Wisconsin, Milwaukee County
1 AUTH Bureau of the Census
1 REPO @R901@
1 NOTE Open to the public since 1 April 2022.
0 @S907@ SOUR
1 TITL Passenger lists of vessels arriving at New York 1820-1897
1 PUBL NARA microfilm publication M237
1 REPO @R901@
0 @S908@ SOUR
1 TITL Passenger and crew lists of vessels arriving at New York 1897-1957
1 PUBL NARA microfilm publication T715
1 REPO @R901@
0 @S909@ SOUR
1 TITL Naturalization records of the Circuit Court, Milwaukee County, 1880-1906
1 AUTH Circuit Court, Milwaukee County
1 REPO @R902@
0 @S910@ SOUR
1 TITL Petitions for naturalization, U.S. District Court, Eastern District of Wisconsin
1 AUTH U.S. District Court, Eastern District of Wisconsin
1 REPO @R901@
0 @S911@ SOUR
1 TITL Wisconsin vital records before October 1907, Milwaukee County
1 AUTH State of Wisconsin
1 REPO @R903@
0 @S912@ SOUR
1 TITL Milwaukee County vital records from October 1907
1 AUTH Register of Deeds, Milwaukee County
1 REPO @R904@
0 @R901@ REPO
1 NAME National Archives and Records Administration
1 ADDR Washington, D.C.
2 CITY Washington, D.C.
2 CTRY USA
0 @R902@ REPO
1 NAME Milwaukee County court records (invented)
1 ADDR Milwaukee
2 CITY Milwaukee
2 CTRY USA
0 @R903@ REPO
1 NAME Wisconsin Historical Society
1 ADDR Madison
2 CITY Madison
2 CTRY USA
0 @R904@ REPO
1 NAME Register of Deeds, Milwaukee County
1 ADDR Milwaukee
2 CITY Milwaukee
2 CTRY USA
"""

# Volkszählung: Stichtag, Quelle, Haushalte als (Zählbezirk und Blatt, erste Zeile, Personen in der Reihenfolge der Liste)
_ZAEHLUNGEN = [
    ("1 JUN 1900", "S901", [("Ward 13, ED 112, sheet 7A", 23, ["I65", "I66", "I67", "I68"])]),
    ("15 APR 1910", "S902", [("Ward 13, ED 148, sheet 4B", 61, ["I65", "I66", "I67", "I68"])]),
    ("1 JAN 1920", "S903", [("Ward 13, ED 163, sheet 9A", 12, ["I65", "I66", "I68"]),
                            ("Ward 21, ED 251, sheet 2B", 77, ["I67", "I103"])]),
    ("1 APR 1930", "S904", [("Ward 13, ED 40-152, sheet 11A", 8, ["I65", "I66", "I68"]),
                            ("Ward 21, ED 40-263, sheet 5B", 54, ["I67", "I103", "I69"])]),
    ("1 APR 1940", "S905", [("Ward 13, ED 72-281, sheet 3A", 31, ["I65", "I66", "I68"]),
                            ("Ward 21, ED 72-447, sheet 8B", 66, ["I67", "I103", "I69"]),
                            ("Ward 16, ED 72-340, sheet 6A", 19, ["I26"])]),
    ("1 APR 1950", "S906", [("ED 72-318, sheet 14", 5, ["I66", "I68"]),
                            ("ED 72-502, sheet 22", 17, ["I67", "I103", "I69"]),
                            ("ED 72-389, sheet 9", 26, ["I26"])]),
]
EREIGNISSE = {}
for _tag, _quelle, _haushalte in _ZAEHLUNGEN:
    for _ort, _zeile, _personen in _haushalte:
        for _i, _x in enumerate(_personen):
            EREIGNISSE.setdefault(_x, []).append(
                f"1 CENS\n2 DATE {_tag}\n{MILWAUKEE}\n2 SOUR @{_quelle}@\n3 PAGE Milwaukee, {_ort}, line {_zeile + _i}\n3 QUAY 3")

# (Datensatz, Ereignis, Quelle, Fundstelle)
BELEGE = [
    ("I65", "IMMI", "S907", "Arrived 12 May 1888, list 587, line 214"),
    ("I25", "IMMI", "S908", "Arrived 22 April 1952, list 31, line 12"),
    ("I65", "NATU", "S909", "Vol. 14, p. 388"),
    ("I25", "NATU", "S910", "Petition no. 21744"),
    ("F26", "MARR", "S911", "Marriages, vol. 38, p. 207"),
    ("I67", "BIRT", "S911", "Births, vol. 61, p. 144"),
    ("I68", "BIRT", "S911", "Births, vol. 74, p. 391"),
    ("I103", "BIRT", "S911", "Births, vol. 76, p. 58"),
    ("F27", "MARR", "S912", "Marriage certificate no. 1562 (1919)"),
    ("I69", "BIRT", "S912", "Birth certificate no. 6418 (1920)"),
    ("I26", "BIRT", "S912", "Birth certificate no. 4127 (1933)"),
    ("F10", "MARR", "S912", "Marriage certificate no. 2290 (1956)"),
    ("I65", "DEAT", "S912", "Death certificate no. 2031 (1941)"),
    ("I66", "DEAT", "S912", "Death certificate no. 4476 (1952)"),
    ("I67", "DEAT", "S912", "Death certificate no. 811 (1965)"),
    ("I68", "DEAT", "S912", "Death certificate no. 1694 (1970)"),
    ("I103", "DEAT", "S912", "Death certificate no. 5320 (1978)"),
    ("I69", "DEAT", "S912", "Death certificate no. 73 (2005)"),
    ("I25", "DEAT", "S912", "Death certificate no. 3958 (2008)"),
    ("I26", "DEAT", "S912", "Death certificate no. 5502 (2015)"),
]

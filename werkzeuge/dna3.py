#!/usr/bin/env python3
"""Demo-Stammbaum 1.10 -> 1.11: Y-STR-Werte und eine mtDNA-Mutationsliste in der Schreibweise von dna4webtrees (Stand 2026-11-29).

Neu sind zwei Arten von Einträgen, wie sie das webtrees-Modul dna4webtrees ab 0.22.0 schreibt:

  Y-STR          1 FACT DYS393=13, DYS390=24, … / 2 TYPE Y-DNA STR / 2 DATE / 2 AGNC / 2 RESN
  mtDNA-Liste    1 FACT 73G 263G 315.1C … / 2 TYPE mtDNA / 2 DATE / 2 AGNC / 2 RESN confidential

Y-STR (37 Marker in der Reihenfolge von FamilyTreeDNA) für die vier Männer der Falkenrath-Linie. Bernd (I8), sein Sohn
Jonas (I1) und Michael (I93) liegen innerhalb der Grenze von FamilyTreeDNA für einen Treffer bei 37 Markern (4):
Jonas weicht in einem Marker ab, Michael in drei. Robert (I27) hat Werte einer ganz anderen Linie, passend zu seiner
absichtlich falschen Haplogruppe I-DF29 aus 1.10: ein zweiter Fehlerfall für dieselbe Person.

Die mtDNA-Liste für Lena (I5) sind Unterschiede zur rCRS, wie FamilyTreeDNA sie angibt. Das Modul ordnet sie im MTree
von YFull (1.02) H1a1 zu, ihrer eingetragenen Haplogruppe; 16311C ist ein privater Wert, den die Gruppe nicht
erklärt. Eine Mutationsliste schreibt das Modul immer mit RESN confidential.

Alle Werte sind ausgedacht.

Aufruf:  python3 werkzeuge/dna3.py versionen/falkenrath-1.10.ged versionen/falkenrath-1.11.ged
"""
import sys

NAMEN = {"I1": "Jonas /Falkenrath/", "I5": "Lena /Falkenrath/", "I8": "Bernd /Falkenrath/",
         "I27": "Robert /Falkenrath/", "I93": "Michael /Falkenrath/"}

# Y-37 von FamilyTreeDNA, Mehrfachmarker mit Bindestrich
BERND = [("DYS393", "13"), ("DYS390", "24"), ("DYS19", "14"), ("DYS391", "11"), ("DYS385", "11-14"), ("DYS426", "12"),
         ("DYS388", "12"), ("DYS439", "12"), ("DYS389I", "13"), ("DYS392", "13"), ("DYS389II", "29"), ("DYS458", "17"),
         ("DYS459", "9-10"), ("DYS455", "11"), ("DYS454", "11"), ("DYS447", "25"), ("DYS437", "15"), ("DYS448", "19"),
         ("DYS449", "29"), ("DYS464", "15-15-17-17"), ("DYS460", "11"), ("Y-GATA-H4", "11"), ("YCAII", "19-23"),
         ("DYS456", "16"), ("DYS607", "15"), ("DYS576", "18"), ("DYS570", "17"), ("CDY", "36-38"), ("DYS442", "12"),
         ("DYS438", "12")]
ROBERT = [("DYS393", "13"), ("DYS390", "22"), ("DYS19", "14"), ("DYS391", "10"), ("DYS385", "13-14"), ("DYS426", "11"),
          ("DYS388", "14"), ("DYS439", "11"), ("DYS389I", "13"), ("DYS392", "11"), ("DYS389II", "29"), ("DYS458", "15"),
          ("DYS459", "8-9"), ("DYS455", "8"), ("DYS454", "11"), ("DYS447", "23"), ("DYS437", "16"), ("DYS448", "20"),
          ("DYS449", "29"), ("DYS464", "12-14-14-15"), ("DYS460", "10"), ("Y-GATA-H4", "11"), ("YCAII", "19-21"),
          ("DYS456", "15"), ("DYS607", "13"), ("DYS576", "17"), ("DYS570", "18"), ("CDY", "33-34"), ("DYS442", "12"),
          ("DYS438", "10")]


def werte(basis, abweichungen=None):
    neu = dict(abweichungen or {})
    return ", ".join(f"{m}={neu.get(m, w)}" for m, w in basis)


def fortsetzen(kennzeichen, wert):
    """GEDCOM 5.5.1 erlaubt 255 Zeichen je Zeile; längere Werte gehen mit 2 CONC weiter, nie an einem Leerzeichen."""
    zeilen, rest = [], wert
    while len(rest) > 200:
        schnitt = 200
        while rest[schnitt - 1] == " " or rest[schnitt] == " ":
            schnitt -= 1
        zeilen.append(rest[:schnitt])
        rest = rest[schnitt:]
    zeilen.append(rest)
    return [f"1 {kennzeichen} {zeilen[0]}"] + [f"2 CONC {z}" for z in zeilen[1:]]


def str_eintrag(liste, datum):
    return fortsetzen("FACT", liste) + ["2 TYPE Y-DNA STR", f"2 DATE {datum}", "2 AGNC FamilyTreeDNA", "2 RESN confidential"]


NEU = {
    "I8": str_eintrag(werte(BERND), "MAY 2023"),
    "I1": str_eintrag(werte(BERND, {"DYS576": "19"}), "2024"),
    "I93": str_eintrag(werte(BERND, {"DYS449": "30", "DYS458": "18", "CDY": "36-37"}), "2024"),
    "I27": str_eintrag(werte(ROBERT), "SEP 2023"),
    "I5": ["1 FACT 73G 263G 315.1C 750G 1438G 3010A 4769G 6365C 8860G 15326G 16162G 16209C 16311C 16519C",
           "2 TYPE mtDNA", "2 DATE FEB 2024", "2 AGNC FamilyTreeDNA", "2 RESN confidential"],
}


def datensatz(text, xref):
    anfang = text.index(f"\n0 @{xref}@ INDI\n") + 1
    ende = text.index("\n0 ", anfang)
    satz = text[anfang:ende]
    if f"\n1 NAME {NAMEN[xref]}\n" not in satz + "\n":
        sys.exit(f"{xref} heißt nicht {NAMEN[xref]}")
    return anfang, ende, satz


def einfuegen(satz, neu):
    """Neue Zeilen vor Bildern, Familien und Kennung des Datensatzes, wie in dna.py und dna2.py."""
    stellen = [satz.find(m) for m in ("\n1 OBJE ", "\n1 FAMC ", "\n1 FAMS ", "\n1 _UID ") if m in satz]
    if not stellen:
        sys.exit("keine Stelle zum Einfügen gefunden")
    i = min(stellen)
    return satz[:i] + "\n" + "\n".join(neu) + satz[i:]


quelle, ziel = sys.argv[1], sys.argv[2]
text = open(quelle, encoding="utf-8").read()
if "\n2 VERS 1.10\n" not in text.split("\n0 ", 1)[0] + "\n":
    sys.exit("Kopf ist nicht Version 1.10")
if "\n2 TYPE Y-DNA STR\n" in text:
    sys.exit("Y-STR-Einträge gibt es schon")

for xref in NAMEN:
    datensatz(text, xref)
for xref, zeilen in NEU.items():
    anfang, ende, satz = datensatz(text, xref)
    text = text[:anfang] + einfuegen(satz, zeilen) + text[ende:]
    print(f"  {xref} {NAMEN[xref].replace('/', '')}: {next(z[7:] for z in zeilen if z.startswith('2 TYPE '))}")

kopf, rest = text.split("\n0 ", 1)
for alt, neu_ in (("\n2 VERS 1.10\n", "\n2 VERS 1.11\n"), ("\n1 DATE 28 NOV 2026\n", "\n1 DATE 29 NOV 2026\n"),
                  ("\n1 FILE falkenrath-1.10.ged\n", "\n1 FILE falkenrath-1.11.ged\n")):
    if alt not in kopf:
        sys.exit(f"Kopfzeile fehlt: {alt.strip()}")
    kopf = kopf.replace(alt, neu_, 1)
open(ziel, "w", encoding="utf-8", newline="").write(kopf + "\n0 " + rest)
print(f"{ziel}: Y-STR an I1, I8, I27, I93, mtDNA-Mutationsliste an I5")

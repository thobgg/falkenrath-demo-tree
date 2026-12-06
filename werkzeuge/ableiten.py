#!/usr/bin/env python3
"""Leitet aus dem Demo-Stammbaum Falkenrath eine Fassung in einer anderen Sprache ab (Stand 2026-12-04).

    python3 werkzeuge/ableiten.py en [versionen/falkenrath-<v>.ged]

Liest die Tabellen aus sprachen/<sprache>/tabelle.py und schreibt sprachen/<sprache>/<name>-<v>.ged. Kennungen,
Daten, Verwandtschaften, Porträts und DNA-Einträge bleiben; Namen, Orte, Berufe, Quellen und Texte werden
ersetzt. Die abgeleitete Datei ist zum Vorführen gedacht, geprüft wird weiter mit dem deutschen Baum.

Was in der abgeleiteten Fassung fehlt:
  - die Ortsdatensätze der Höfe (_LOC) samt Verweisen, GOV-Kennung, Postleitzahl und Maidenhead-Locator am Ort
  - die gezeichneten Urkunden und Registerauszüge (deutsche Bilder) und die Bilder aus OHNE_BILD
  - Bilder mit Namen in den Metadaten (Gesichtsrahmen) liegen als Kopie mit übersetzten Namen in sprachen/<sprache>/media
  - die standesamtliche Heirat neben der kirchlichen: ihre Zeugen und Belege stehen an der kirchlichen Trauung

Liegt in sprachen/<sprache> eine zusatz.py, kommen ihre Datensätze, Ereignisse und Belege dazu (nur in dieser Fassung).

Stufe 1: Mit BASIS = '<sprache>' in der Tabelle kommen Texte, Quellenmuster und Zusätze, die die Tabelle nicht selbst
hat, aus der Tabelle dieser Sprache (zum Vorführen, nicht zum Veröffentlichen). HEIRAT_ZUSAMMENLEGEN = False lässt
standesamtliche und kirchliche Heirat getrennt (Frankreich, Niederlande). PERSONEN ersetzt einzelne Werte je Datensatz.

Das Skript bricht ab, wenn ein Wert keine Übersetzung hat, und nennt alle solchen Werte.
"""
import glob
import importlib.util
import os
import re
import struct
import sys
import uuid
from xml.sax.saxutils import escape, unescape

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, 'werkzeuge'))
sys.dont_write_bytecode = True
import ged  # noqa: E402


def paf_uid(xref):
    """Wie gedcoml.py: UUID5 aus der Kennung, Großbuchstaben ohne Striche, dazu die Prüfsumme nach Gordon Clarke."""
    uid = uuid.uuid5(uuid.NAMESPACE_URL, "https://github.com/thobgg/falkenrath-demo-tree/" + xref).hex.upper()
    a = b = 0
    for i in range(0, 32, 2):
        a += int(uid[i:i + 2], 16)
        b += a
    return uid + f"{a & 0xff:02X}{b & 0xff:02X}"


sprache = sys.argv[1]
ordner = os.path.join(BASE, 'sprachen', sprache)
spec = importlib.util.spec_from_file_location('tabelle', os.path.join(ordner, 'tabelle.py'))
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)

# Stufe 1: was die Tabelle nicht selbst hat, kommt aus der Tabelle einer anderen Sprache (BASIS = 'en'); Texte und
# feste Werte werden zusammengeführt, die eigenen gehen vor. Die Platzhalter darin ({n:…}, {o:…}) lösen die eigenen
# Namen und Orte auf.
BASIS = getattr(T, 'BASIS', None)
if BASIS:
    spec = importlib.util.spec_from_file_location('basis', os.path.join(BASE, 'sprachen', BASIS, 'tabelle.py'))
    B = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(B)
    for k in dir(B):
        if not k.isupper() or k.startswith('_'):
            continue
        if not hasattr(T, k):
            setattr(T, k, getattr(B, k))
        elif k in ('TEXTE', 'FEST'):
            setattr(T, k, {**getattr(B, k), **getattr(T, k)})


def _version(pfad):
    m = re.search(r'falkenrath-(\d+(?:\.\d+)*)\.ged$', pfad)
    return tuple(int(x) for x in m.group(1).split('.')) if m else None


if len(sys.argv) > 2:
    quelle = sys.argv[2]
else:
    quelle = max((p for p in glob.glob(os.path.join(BASE, 'versionen', 'falkenrath-*.ged')) if _version(p)), key=_version)
version = '.'.join(str(x) for x in _version(quelle))
root = ged.parse(open(quelle, encoding='utf-8').read())

fehlt = {}


def offen(art, wert):
    fehlt.setdefault(art, set()).add(wert)
    return wert


# ---------------------------------------------------------------- Fortsetzungszeilen zusammenziehen

def zusammenziehen(node):
    wert, rest = node.value or '', []
    for c in node.children:
        if c.tag == 'CONC':
            wert += c.value or ''
        elif c.tag == 'CONT':
            wert += '\n' + (c.value or '')
        else:
            rest.append(c)
    if len(rest) != len(node.children):
        node.value, node.children = wert, rest
    for c in node.children:
        zusammenziehen(c)


for r in root.children:
    zusammenziehen(r)

# ---------------------------------------------------------------- Namen, Orte, Berufe

ORT_KURZ = {}       # Celle -> Ludlow
for de, en in T.ORTE.items():
    ORT_KURZ[de.split(',')[0]] = en[0].split(',')[0] if en else de.split(',')[0]


def vorname(v):
    return T.VORNAMEN[v] if v in T.VORNAMEN else offen('Vorname', v)


def nachname(n):
    return T.NACHNAMEN[n] if n in T.NACHNAMEN else offen('Nachname', n)


def name(text):
    """Vornamen und Nachname ohne Schrägstriche: Hans Jürgen Stöver."""
    teile = text.split()
    return ' '.join([vorname(v) for v in teile[:-1]] + [nachname(teile[-1])])


def ort_kurz(o):
    return ORT_KURZ[o] if o in ORT_KURZ else offen('Ort', o)


def beruf(b):
    if b in T.BERUFE:
        return T.BERUFE[b]
    if b in T.STAND:
        return T.STAND[b]
    return offen('Beruf', b)


GENITIV = re.compile(r'^Ehefrau des (\S+?)s ((?:\S+ )+\S+)$')


def zusatz(text):
    """Was hinter dem Namen eines Paten oder Zeugen steht: Schmied zu Celle; Ehefrau des Krügers Hans Stöver."""
    for ortname in sorted(ORT_KURZ, key=len, reverse=True):
        if text.endswith(' zu ' + ortname):
            return T.ZU.format(beruf=zusatz(text[:-len(' zu ' + ortname)]), ort=ort_kurz(ortname))
        if text.endswith(', ' + ortname):
            return zusatz(text[:-len(', ' + ortname)]) + ', ' + ort_kurz(ortname)
    m = GENITIV.match(text)
    if m:
        return T.EHEFRAU_DES.format(beruf=beruf(m.group(1)), name=name(m.group(2)))
    return beruf(text)


def person_frei(text):
    """Pate oder Zeuge ohne Datensatz: Name, Zusatz."""
    wer, komma, rest = text.partition(', ')
    return name(wer) + (', ' + zusatz(rest) if komma else '')


def platzhalter(text):
    def ersetze(m):
        art, wert = m.group(1), m.group(2)
        return {'n': name, 'v': vorname, 'f': nachname, 'o': ort_kurz, 'b': beruf}[art](wert)
    return re.sub(r'\{([nvfob]):([^}]+)\}', ersetze, text)


def freitext(text):
    texte = getattr(T, 'TEXTE', {})
    if text in texte:
        return platzhalter(texte[text])
    m = re.match(r'^(' + '|'.join(T.PATEN) + r'): (.+)$', text)
    if m:
        return T.PATEN[m.group(1)] + ': ' + '; '.join(person_frei(p) for p in m.group(2).split('; '))
    return offen('Text', text)


# ---------------------------------------------------------------- Quellen und Archive

ZEIT = r'(\d{4}[-–]\d{0,4})'


def quellentitel(text):
    m = re.match(r'^KB (.+) (ev\.|kath\.) (\S+) ' + ZEIT + '$', text)
    if m:
        return T.KIRCHENBUCH.format(ort=ort_kurz(m.group(1)), rc=T.KONFESSION[m.group(2)], art=T.BUCHART[m.group(3)],
                                    zeit=m.group(4))
    m = re.match(r'^StA (.+) (\S+) ' + ZEIT + '$', text)
    if m:
        return T.STANDESAMT.format(ort=ort_kurz(m.group(1)), art=T.BUCHART[m.group(2)], zeit=m.group(3))
    return freitext(text)


def kuerzel(text):
    m = re.match(r'^KB (\w{4}) (\w+) (\d{4}-\d{2})$', text)
    treffer = [o for o in ORT_KURZ if m and o.replace(' ', '')[:4] == m.group(1)]
    if len(treffer) != 1:
        return offen('Kürzel', text)
    return T.KUERZEL.format(ort4=ort_kurz(treffer[0]).replace(' ', '')[:4], art=T.KUERZEL_ART[m.group(2)], zeit=m.group(3))


def kennung(ortname):
    """Ortsname, wie er in den Signaturen des Online-Archivs steht: bad-bevensen."""
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss'), (' ', '-')):
        ortname = ortname.replace(a, b)
    return ortname.lower()


def signatur(text):
    m = re.match(r'^KB (.+) Nr\. (\d+)$', text)
    if m:
        return T.SIGNATUR_KB.format(ort=ort_kurz(m.group(1)), nr=m.group(2))
    m = re.match(r'^Best\. Standesamt (.+), ([GHS]) ' + ZEIT + '$', text)
    if m:
        return T.SIGNATUR_STA.format(ort=ort_kurz(m.group(1)), art=T.SIGNATUR_STA_ART[m.group(2)], zeit=m.group(3))
    m = re.match(r'^([a-z-]+)-(tau|tra|beg|m)-(\d+)$', text)
    treffer = [o for o in ORT_KURZ if m and kennung(o) == m.group(1)]
    if len(treffer) == 1:
        return f'{kennung(ort_kurz(treffer[0]))}-{T.SIGNATUR_NETZ_ART[m.group(2)]}-{m.group(3)}'
    return offen('Signatur', text)


STELLEN = [(re.compile('^' + re.escape(de).replace(r'\{ort\}', '(.+)') + '$'), en) for de, en in T.STELLEN.items()]


def elision(text):
    """Französisch: de Arbois -> d'Arbois, de Le Havre -> du Havre (nur wenn die Tabelle ELISION = True setzt)."""
    if not getattr(T, 'ELISION', False):
        return text
    text = re.sub(r"\b([Dd]e) Le ", lambda m: m.group(1)[0] + 'u ', text)
    return re.sub(r"\b([Dd])e (?=[AEIOUYÉÈÊÎaeiouyéèêî]|Hé)", r"\1'", text)


def stelle(text):
    for muster, en in STELLEN:
        m = muster.match(text)
        if m and m.group(1) in ORT_KURZ:
            return elision(en.format(ort=ort_kurz(m.group(1))))
    return freitext(text)


def fundstelle(text):
    m = re.match(r'^(\S+) (\d{4}/\d+)$', text)
    if m and m.group(1) in T.FUNDSTELLE:
        return T.FUNDSTELLE[m.group(1)] + ' ' + m.group(2)
    m = re.match(r'^(\S+) (.+) – (.+), (\d{4})$', text)
    if m and m.group(1) in T.URKUNDE_PAAR:
        return T.URKUNDE_PAAR[m.group(1)].format(a=nachname(m.group(2)), b=nachname(m.group(3)), jahr=m.group(4))
    m = re.match(r'^(\S+) (.+), (\d{4})$', text)
    if m and m.group(1) in T.URKUNDE:
        return T.URKUNDE[m.group(1)].format(name=name(m.group(2)), jahr=m.group(3))
    return freitext(text)


# ---------------------------------------------------------------- Orte mit Koordinaten

koord = {}      # Ort im Baum -> (Breite, Länge) aus der Datei


def grad(text):
    return float(text[1:]) * (-1 if text[0] in 'SW' else 1)


def sammle_koord(node):
    for c in node.children:
        if c.tag == 'PLAC' and c.first('MAP') is not None:
            m = c.first('MAP')
            koord.setdefault(c.value, (grad(m.val('LATI')), grad(m.val('LONG'))))
        sammle_koord(c)


sammle_koord(root)


def ort(node):
    de = node.value
    kopf, _, rest = de.partition(', ')
    if kopf in T.GEBAEUDE:
        ziel, breite, laenge = T.ORTE[rest]
        neu = T.GEBAEUDE[kopf] + ', ' + ziel
        lage = (breite + koord[de][0] - koord[rest][0], laenge + koord[de][1] - koord[rest][1]) if de in koord else None
    elif de in T.ORTE:
        if T.ORTE[de] is None:
            neu, lage = de, None
        else:
            neu, lage = T.ORTE[de][0], T.ORTE[de][1:]
    else:
        offen('Ort', de)
        return
    node.value = neu
    node.children = [c for c in node.children if c.tag not in ('_LOC', '_GOV', '_POST', '_MAIDENHEAD')]
    karte = node.first('MAP')
    if karte is not None and lage is not None:
        karte.first('LATI').value = ('N' if lage[0] >= 0 else 'S') + f'{abs(lage[0]):.4f}'
        karte.first('LONG').value = ('E' if lage[1] >= 0 else 'W') + f'{abs(lage[1]):.4f}'


# ---------------------------------------------------------------- Datensätze, die wegfallen

weg = set()
for r in root.children:
    if r.tag == '_LOC':
        weg.add(r.xref)
    elif r.tag == 'OBJE':
        datei = r.first('FILE')
        if datei.first('FORM').val('TYPE') != 'photo' or datei.value in T.OHNE_BILD:
            weg.add(r.xref)
root.children = [r for r in root.children if r.xref not in weg]


def verweise_entfernen(node):
    node.children = [c for c in node.children if not (c.value in weg and c.tag in ('OBJE', '_LOC'))]
    for c in node.children:
        verweise_entfernen(c)


verweise_entfernen(root)

# ---------------------------------------------------------------- eine Heirat je Ehe

for r in root.children:
    if r.tag != 'FAM' or not getattr(T, 'HEIRAT_ZUSAMMENLEGEN', True):
        continue
    heiraten = {m.val('TYPE'): m for m in r.all('MARR')}
    if len(r.all('MARR')) == 2 and set(heiraten) == {'civil', 'religious'}:
        amt, kirche = heiraten['civil'], heiraten['religious']
        mit = [c for c in amt.children if c.tag not in ('TYPE', 'DATE', 'PLAC')]
        vorn = [c for c in kirche.children if c.tag in ('TYPE', 'DATE', 'PLAC')]
        hinten = [c for c in kirche.children if c.tag not in ('TYPE', 'DATE', 'PLAC')]
        kirche.children = vorn + [c for c in mit if c.tag != 'SOUR'] + hinten + [c for c in mit if c.tag == 'SOUR']
        kirche.first('DATE').value = amt.val('DATE')       # der Tag, den die Abschrift der Urkunde nennt
        r.children.remove(amt)

# ---------------------------------------------------------------- übersetzen

BLEIBT = {'DATE', 'LATI', 'LONG', '_UID', 'QUAY', 'FILE', 'FORM', 'SEX', 'RESN', 'MEDI', 'STAT', '_PRTY', '_CDATE',
          '_RDATE', 'VERS', 'CHAR', 'COPR', '_PRIM', 'RELA', 'CORP', 'SUBM', 'GEDC', '_ADDENDUM', 'MAP', 'CONT'}
DNA_ART = re.compile(r'DNA|^Autosomal$')
DNA_TEXT = re.compile(r'^(Chromosom|Match: |Segments: |Longest segment: |Big Y|Y-\d)')


def dna(node):
    return bool(DNA_ART.search(node.val('TYPE') or '') or DNA_ART.search(node.val('RELA') or '')
                or DNA_ART.search(node.value or ''))


def uebersetze(node, pfad, in_dna=False):
    tag, wert = node.tag, node.value
    in_dna = in_dna or (tag in ('FACT', 'EVEN', 'ASSO', '_ASSO') and len(pfad) == 1 and dna(node))
    if wert and not wert.startswith('@') and tag not in BLEIBT:
        oben = pfad[-1] if pfad else ''
        if in_dna and (tag in ('FACT', 'EVEN', 'TYPE', 'AGNC') or DNA_TEXT.match(wert)):
            pass
        elif pfad and pfad[0] == 'HEAD':
            if tag == 'LANG':
                node.value = T.SPRACHE
            elif tag == 'NOTE':
                node.value = T.KOPFNOTIZ.format(version=version)
            elif pfad == ['HEAD'] and tag == 'FILE':
                pass
        elif tag == 'NAME' and pfad == ['INDI']:
            m = re.match(r'^([^/]*)/([^/]*)/$', wert)
            node.value = ' '.join(vorname(v) for v in m.group(1).split()) + ' /' + nachname(m.group(2)) + '/'
        elif tag in ('GIVN', '_RUFNAME', 'NICK'):
            node.value = ' '.join(vorname(v) for v in wert.split())
        elif tag == 'SURN':
            node.value = nachname(wert)
        elif tag == 'PLAC':
            ort(node)
        elif tag == 'OCCU':
            node.value = beruf(wert)
        elif tag == 'RELI':
            ziel = T.RELIGION[wert] if wert in T.RELIGION else offen('Religion', wert)
            node.value = ziel[GESCHLECHT == 'F'] if isinstance(ziel, tuple) else ziel     # (männlich, weiblich)
        elif tag == 'CAUS':
            node.value = T.TODESURSACHEN[wert] if wert in T.TODESURSACHEN else offen('Todesursache', wert)
        elif tag in ('_GODP', '_WITN'):
            node.value = person_frei(wert)
        elif tag == 'PAGE':
            node.value = fundstelle(wert)
        elif tag == 'TITL' and pfad == ['SOUR']:
            node.value = quellentitel(wert)
        elif tag == 'TITL' and oben == 'FILE':
            m = re.match(r'^(.+), Portrait$', wert)
            node.value = T.BILDTITEL.format(name=name(m.group(1))) if m else freitext(wert)
        elif tag == 'ABBR':
            node.value = kuerzel(wert)
        elif tag == 'CALN':
            node.value = signatur(wert)
        elif tag in ('AUTH', 'AGNC') or (tag == 'NAME' and pfad == ['REPO']):
            node.value = stelle(wert)
        elif pfad[:2] == ['REPO', 'ADDR'] or (tag == 'ADDR' and pfad == ['REPO']):
            if tag == 'CITY':
                node.value = ort_kurz(wert)
            elif tag == 'POST':
                node.value = T.POSTLEITZAHL.get(wert) or offen('Postleitzahl', wert)
            elif tag == 'ADDR':
                zeilen = []
                for z in wert.split('\n'):
                    m = re.match(r'^(\d{5}) (.+)$', z)
                    if m:
                        zeilen.append(ort_kurz(m.group(2)) + ' ' + (T.POSTLEITZAHL.get(m.group(1)) or offen('Postleitzahl', m.group(1))))
                    else:
                        zeilen.append(T.ANSCHRIFT.get(z) or ORT_KURZ.get(z) or offen('Anschrift', z))
                node.value = '\n'.join(zeilen)
            else:
                node.value = T.ANSCHRIFT.get(wert) or offen('Anschrift', wert)
        elif wert in T.FEST:
            node.value = T.FEST[wert]
        elif tag == 'TYPE' and oben in ('MARR', 'FORM', '_TODO', '_LOC'):
            pass
        elif tag == 'EVEN' and (oben in ('SOUR', 'DATA')):
            pass                                    # Ereigniskürzel an Quellen: BIRT, CHR
        elif tag in ('SOUR', 'NAME') and pfad == ['HEAD']:
            pass
        elif tag == 'NAME' and pfad == ['SUBM'] or tag == 'WWW' and pfad in (['SUBM'], ['HEAD', 'SOUR', 'CORP']):
            pass
        elif tag == '_STAT':
            pass
        else:
            node.value = freitext(wert)
    for c in node.children:
        uebersetze(c, pfad + [tag], in_dna)


for r in root.children:
    if r.tag == 'HEAD':
        for c in r.children:
            if c.tag == 'FILE':
                c.value = f'{T.DATEI}-{version}.ged'
    GESCHLECHT = r.val('SEX') if r.tag == 'INDI' else None
    uebersetze(r, [])

# Einzelne Werte je Datensatz nach der Übersetzung ersetzen, etwa eine Todesursache, die in dieser Sprache nicht zum
# Gefallenen passt: PERSONEN = {'I70': {'DEAT.CAUS': 'Spaanse griep'}}
saetze = {r.xref.strip('@'): r for r in root.children if r.xref}
for xref, aenderungen in getattr(T, 'PERSONEN', {}).items():
    for pfad, wert in aenderungen.items():
        knoten = saetze[xref]
        for teil in pfad.split('.'):
            knoten = knoten.first(teil) if knoten is not None else None
        if knoten is None:
            sys.exit(f'PERSONEN: {xref} {pfad} gibt es nicht')
        knoten.value = wert

if fehlt:
    for art in sorted(fehlt):
        print(f'\n## {art} ohne Übersetzung ({len(fehlt[art])})')
        for w in sorted(fehlt[art]):
            print(repr(w))
    sys.exit(f'\n{sum(len(v) for v in fehlt.values())} Werte ohne Übersetzung, nichts geschrieben')

# ---------------------------------------------------------------- Zusätze nur in dieser Fassung

zusatz_pfad = os.path.join(ordner, 'zusatz.py')
if not os.path.exists(zusatz_pfad) and BASIS:
    zusatz_pfad = os.path.join(BASE, 'sprachen', BASIS, 'zusatz.py')
zusatz = ''
if os.path.exists(zusatz_pfad):
    spec = importlib.util.spec_from_file_location('zusatz', zusatz_pfad)
    Z = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(Z)
    saetze = {r.xref.strip('@'): r for r in root.children if r.xref}
    milwaukee = T.ORTE.get('Milwaukee, Wisconsin, USA')

    def amerika(text):
        return text.replace('PLAC Milwaukee, Wisconsin, USA', 'PLAC ' + milwaukee[0]) if milwaukee else text
    neue = ged.parse(amerika(Z.DATENSAETZE)).children

    def zusatz_texte(node):        # ZUSATZ_TEXTE: erfundene Bezeichnungen in den Zusätzen übersetzen
        node.value = getattr(T, 'ZUSATZ_TEXTE', {}).get(node.value, node.value)
        for c in node.children:
            zusatz_texte(c)
    for r in neue:
        zusatz_texte(r)
    for r in neue:
        if r.xref.strip('@') in saetze:
            sys.exit(f'Zusatz: {r.xref} gibt es schon')
        r.add('_UID', paf_uid(T.DATEI + '/' + r.xref.strip('@')))
    ende = next(i for i, r in enumerate(root.children) if r.tag == 'TRLR')
    root.children[ende:ende] = neue
    saetze.update({r.xref.strip('@'): r for r in neue})
    for xref, bloecke in Z.EREIGNISSE.items():
        satz = saetze[xref]
        if any(c.tag in ('RESN',) for c in satz.children) or (satz.first('DEAT') is None and satz.first('BIRT') is not None
                                                             and int(satz.first('BIRT').val('DATE')[-4:]) > 1925):
            sys.exit(f'Zusatz: {xref} lebt vielleicht noch')
        stelle = next(i for i, c in enumerate(satz.children) if c.tag in ('OBJE', 'FAMC', 'FAMS', '_UID', 'NOTE'))
        satz.children[stelle:stelle] = [n for b in bloecke for n in ged.parse('0 @X@ X\n' + amerika(b)).children[0].children]
    for xref, tag, beleg_quelle, seite in Z.BELEGE:
        ereignis = saetze[xref].first(tag)
        if ereignis is None or beleg_quelle not in saetze:
            sys.exit(f'Zusatz: {xref} {tag} oder {beleg_quelle} fehlt')
        beleg = ereignis.add('SOUR', f'@{beleg_quelle}@')
        beleg.add('PAGE', seite)
        beleg.add('QUAY', '3')
    zusatz = (f'Zusatz: {len(neue)} Datensätze, {sum(len(b) for b in Z.EREIGNISSE.values())} Ereignisse, '
              f'{len(Z.BELEGE)} Belege')

# ---------------------------------------------------------------- prüfen und schreiben

ziele = {}
for de, en in T.VORNAMEN.items():
    ziele.setdefault(en, []).append(de)
doppelt = {en: de for en, de in ziele.items() if len(de) > 1 and en not in getattr(T, 'DOPPELT_ERLAUBT', set())}
if doppelt:
    sys.exit(f'Vornamen mit demselben Ziel: {doppelt}')
ziele = {}
for de, en in T.NACHNAMEN.items():
    ziele.setdefault(en, []).append(de)
doppelt = {en: de for en, de in ziele.items() if len(de) > 1}
if doppelt:
    sys.exit(f'Nachnamen mit demselben Ziel: {doppelt}')

LAENGE = 240


def zeilen(node, stufe):
    kopf = f'{stufe} ' + (f'{node.xref} ' if node.xref else '') + node.tag
    aus = []
    teile = (node.value or '').split('\n')
    for i, teil in enumerate(teile):
        stuecke = []
        while len(teil) > LAENGE:
            schnitt = LAENGE
            while schnitt > 1 and (teil[schnitt] == ' ' or teil[schnitt - 1] == ' '):
                schnitt -= 1                        # nicht an einem Leerzeichen trennen
            stuecke.append(teil[:schnitt])
            teil = teil[schnitt:]
        stuecke.append(teil)
        erste = kopf if i == 0 else f'{stufe + 1} CONT'
        aus.append(erste + (' ' + stuecke[0] if stuecke[0] else ''))
        aus.extend(f'{stufe + 1} CONC {s}' for s in stuecke[1:])
    for c in node.children:
        aus.extend(zeilen(c, stufe + 1))
    return aus


ausgabe = []
for r in root.children:
    ausgabe.extend(zeilen(r, 0))
ziel = os.path.join(ordner, f'{T.DATEI}-{version}.ged')
open(ziel, 'w', encoding='utf-8', newline='').write('\n'.join(ausgabe) + '\n')
print(f'{os.path.relpath(ziel, BASE)}: {len(ausgabe)} Zeilen aus {os.path.relpath(quelle, BASE)}')
print(f'weggelassen: {len(weg)} Datensätze (Ortsdatensätze, Urkundenbilder)')
if zusatz:
    print(zusatz)

# ---------------------------------------------------------------- Bilder mit Namen in den Metadaten

XMP_ID = b'http://ns.adobe.com/xap/1.0/\x00'


def xmp_namen(daten):
    """Namen an den Gesichtsrahmen (mwg-rs:Name) und in PersonInImage übersetzen; None, wenn das Bild keine hat."""
    pos, teile, neu = 2, [daten[:2]], False
    while daten[pos + 1] != 0xDA:
        laenge = struct.unpack('>H', daten[pos + 2:pos + 4])[0]
        stueck = daten[pos:pos + 2 + laenge]
        if daten[pos + 1] == 0xE1 and stueck[4:4 + len(XMP_ID)] == XMP_ID:
            xmp = stueck[4 + len(XMP_ID):].decode('utf-8')

            def einer(m):
                return m.group(1) + escape(name(unescape(m.group(2)))) + m.group(3)
            xmp2 = re.sub(r'(<mwg-rs:Name>)([^<]+)(</mwg-rs:Name>)', einer, xmp)
            xmp2 = re.sub(r'(<Iptc4xmpExt:PersonInImage>.*?</Iptc4xmpExt:PersonInImage>)',
                          lambda b: re.sub(r'(<rdf:li>)([^<]+)(</rdf:li>)', einer, b.group(1)), xmp2, flags=re.S)
            if xmp2 != xmp:
                inhalt = XMP_ID + xmp2.encode('utf-8')
                stueck, neu = b'\xff\xe1' + struct.pack('>H', len(inhalt) + 2) + inhalt, True
        teile.append(stueck)
        pos += 2 + laenge
    return b''.join(teile) + daten[pos:] if neu else None


for r in root.children:
    if r.tag == 'OBJE':
        datei = r.first('FILE').value
        bild = xmp_namen(open(os.path.join(BASE, 'media', datei), 'rb').read())
        if bild:
            os.makedirs(os.path.join(ordner, 'media'), exist_ok=True)
            open(os.path.join(ordner, 'media', datei), 'wb').write(bild)
            print(f'{os.path.relpath(os.path.join(ordner, "media", datei), BASE)}: Namen in den Metadaten übersetzt')
if fehlt:
    sys.exit(f'Namen in Bildern ohne Übersetzung: {fehlt}')

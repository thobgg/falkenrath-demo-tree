#!/usr/bin/env python3
"""Release-Dateien bauen (Stand 2026-10-14).

    python3 werkzeuge/release.py <zielordner>

Erzeugt aus versionen/falkenrath-<v>.ged (GEDCOM 5.5.1) und media/:

  falkenrath-<v>.zip            GEDCOM 5.5.1: falkenrath-<v>.ged und alle Bilder im selben Ordner (die FILE-Angaben sind
                                nackte Dateinamen, so findet jedes Programm die Bilder), dazu README, FOTOS.md, LICENSE
  falkenrath-<v>.gdz            GEDZIP nach GEDCOM 7.0: gedcom.ged in GEDCOM 7.0 (werkzeuge/gedcom7.py) und die Bilder,
                                auf die es verweist, auf oberster Ebene
  falkenrath-<v>-gedcom7.ged    dieselbe GEDCOM-7.0-Datei einzeln
  <name>-<v>.zip                je Fassung in sprachen/ (werkzeuge/ableiten.py), etwa hartley-<v>.zip: die GEDCOM-Datei
                                und ihre Bilder im selben Ordner; Bilder aus sprachen/<sprache>/media gehen vor
                                (nur fertige Fassungen; mit BASIS in der Tabelle übersprungen)

Die früheren Releases enthielten in der .gdz – wie der GEDZIP-Export von webtrees 2.2 – die GEDCOM-5.5.1-Datei;
nach dem Standard gehört in ein GEDZIP aber GEDCOM 7.
"""
import glob
import os
import re
import subprocess
import sys
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.abspath(sys.argv[1])
os.makedirs(OUT, exist_ok=True)

# Höchste Version nach Nummern, nicht nach Buchstaben (sonst käme 1.7 nach 1.7.1); nur 5.5.1-Dateien.
def _version(pfad):
    m = re.search(r'falkenrath-(\d+(?:\.\d+)*)\.ged$', pfad)
    return tuple(int(x) for x in m.group(1).split('.')) if m else None


ged551 = max((p for p in glob.glob(os.path.join(BASE, 'versionen', 'falkenrath-*.ged')) if _version(p)), key=_version)
text = open(ged551, encoding='utf-8').read()
version = re.search(r'falkenrath-(.+)\.ged$', ged551).group(1)
media = sorted(f for f in os.listdir(os.path.join(BASE, 'media')) if not f.startswith('.'))
stamp = (2026, 1, 1, 0, 0, 0)        # feste Zeitstempel: gleiche Eingabe -> byte-gleiches Archiv


def add(z, name, path):
    info = zipfile.ZipInfo(name, stamp)
    info.compress_type = zipfile.ZIP_DEFLATED
    z.writestr(info, open(path, 'rb').read())


# GEDCOM 7.0
g7 = os.path.join(OUT, f'falkenrath-{version}-gedcom7.ged')
subprocess.run([sys.executable, os.path.join(BASE, 'werkzeuge', 'gedcom7.py'), ged551, g7], check=True,
               stdout=subprocess.DEVNULL)
refs = re.findall(r'^\d+ FILE (.+)$', open(g7, encoding='utf-8').read(), re.M)
missing = [r for r in refs if r not in media]
assert not missing, missing

with zipfile.ZipFile(os.path.join(OUT, f'falkenrath-{version}.zip'), 'w') as z:
    add(z, os.path.basename(ged551), ged551)
    for f in media:
        add(z, f, os.path.join(BASE, 'media', f))
    for f in ('README.md', 'README.en.md', 'FOTOS.md', 'LICENSE'):
        if os.path.exists(os.path.join(BASE, f)):
            add(z, f, os.path.join(BASE, f))

with zipfile.ZipFile(os.path.join(OUT, f'falkenrath-{version}.gdz'), 'w') as z:
    add(z, 'gedcom.ged', g7)
    for f in sorted(set(refs)):
        add(z, f, os.path.join(BASE, 'media', f))

# abgeleitete Fassungen in anderen Sprachen
for ordner in sorted(glob.glob(os.path.join(BASE, 'sprachen', '*'))):
    # Fassungen der Stufe 1 (Texte teils aus einer anderen Sprache, BASIS in tabelle.py) kommen nicht ins Release
    if re.search(r'^BASIS\s*=', open(os.path.join(ordner, 'tabelle.py'), encoding='utf-8').read(), re.M):
        print(f'übersprungen (Stufe 1): sprachen/{os.path.basename(ordner)}')
        continue
    dateien = glob.glob(os.path.join(ordner, f'*-{version}.ged'))
    assert len(dateien) == 1, f'{ordner}: keine Datei für Version {version}, erst werkzeuge/ableiten.py laufen lassen'
    name = os.path.basename(dateien[0])[:-4]
    with zipfile.ZipFile(os.path.join(OUT, name + '.zip'), 'w') as z:
        add(z, name + '.ged', dateien[0])
        for f in sorted(set(re.findall(r'^\d+ FILE (.+\.jpg)$', open(dateien[0], encoding='utf-8').read(), re.M))):
            eigen = os.path.join(ordner, 'media', f)
            add(z, f, eigen if os.path.exists(eigen) else os.path.join(BASE, 'media', f))
        for f in ('README.md', 'README.en.md', 'FOTOS.md', 'LICENSE'):
            if os.path.exists(os.path.join(BASE, f)):
                add(z, f, os.path.join(BASE, f))

for f in sorted(os.listdir(OUT)):
    print(f'{os.path.getsize(os.path.join(OUT, f)):>10}  {f}')

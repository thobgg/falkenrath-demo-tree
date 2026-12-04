# Falkenrath demo tree

**English** · [Deutsch](README.md)

A **fictitious** family tree for trying out and testing genealogy software: 493 people, 155 families, 204 sources,
40 repositories and 142 images, from around 1750 to today. It was built for testing webtrees, the module
[api4webtrees](https://github.com/thobgg/api4webtrees) and the apps [wtAnd, wtWin, wtTux and wtMac](https://github.com/thobgg/app4webtrees),
but it is plain GEDCOM 5.5.1 and works with any program.

**All people, dates and documents are made up.** Any resemblance to living or dead persons is coincidental. The places
are real and carry coordinates, so that maps have something to show. Bienenbüttel has four farms and houses as GEDCOM-L location records
(`_LOC` with type, superior place and building events) with residents and owners – test data for farm lists and local heritage books.
The location records of the buildings carry GOV type numbers (`2 _GOVTYPE`: mill 87, farm 24, building 17) so that programs and online local heritage books recognise a farm by the number rather than a word.
Every item of the GEDCOM-L addendum occurs (unique identifiers, call names, highlighted images, research tasks, family status, GOV identifier, postal code and Maidenhead locator at places, municipality key and population at the location record) – programs can test their GEDCOM-L support completely.
The tree comes in GEDCOM 5.5.1 and also in **GEDCOM 7.0** (as GEDZIP and as a single file).

**Where the file comes from:** it is produced by Python scripts (in [werkzeuge/](werkzeuge/)), neither by webtrees nor
by hand. Hence the header `1 SOUR Python-Skripte` with `2 VERS 1.11`, plus `1 SUBM` and the GEDCOM-L addendum
(R2 of 2020-12-01) under `GEDC`.

The **wedding photo of 1924** (`media/hochzeit-1924.jpg`, family F8) is a group photo with 23 faces: 21 people from the tree,
the witness Wilhelm Niebuhr by name only and one unknown guest. The face frames are stored as XMP in the image file; `hochzeit-1924-unmarkiert.jpg`
is the same picture without frames for marking by hand – try it with wtWin/wtTux 1.48 or later and the Sammlungen module 1.10 or later.

**The portraits are real old studio photographs of unknown people** from the Rijksmuseum Amsterdam (CC0, via
Wikimedia Commons). The people shown have nothing to do with the invented names; sources are listed in
[FOTOS.md](FOTOS.md). Not everyone has a picture, as in real trees: most direct ancestors do, side lines less often,
nobody before 1860, and nobody born after 1920. Certificates, church book and register extracts are drawn.

**License:** [CC0 1.0](LICENSE). Free to use for anything, including screenshots, demos and test suites.

**Download:** [GEDCOM file only](https://github.com/thobgg/falkenrath-demo-tree/raw/main/versionen/falkenrath-1.11.ged) (470 KB) ·
[GEDCOM 5.5.1 with all images as zip](https://github.com/thobgg/falkenrath-demo-tree/releases/latest/download/falkenrath-1.11.zip) (7 MB, `falkenrath-1.11.ged` and images in one folder) ·
[GEDCOM 7.0 as GEDZIP](https://github.com/thobgg/falkenrath-demo-tree/releases/latest/download/falkenrath-1.11.gdz) (7 MB, `gedcom.ged` in GEDCOM 7.0 plus images) ·
[GEDCOM 7.0 single file](https://github.com/thobgg/falkenrath-demo-tree/releases/latest/download/falkenrath-1.11-gedcom7.ged) (540 KB) ·
[release](https://github.com/thobgg/falkenrath-demo-tree/releases/latest)

## The Falkenrath dynasty 😉

No nobility, no coat of arms, no castle – but a founding father: **Hans Jürgen Falkenrath** (1770–1831), a landless
cottager in Eschede whose wife the parish register did not even bother to name. The family likes to say the name comes
from a falconer at the court of Celle; the family chronicler found that story "nice, but unproven". Then come
carpenters in Celle, a builder in Milwaukee, a joiner's workshop – and today a civil engineer. The Falkenraths have been
building things for over 160 years; only the plans got bigger. The full (made-up) story, in German:
[FAMILIENGESCHICHTE.md](FAMILIENGESCHICHTE.md).

## Pictures

<p align="center"><img src="docs/windows-navigator.jpg" width="100%" alt="The tree in wtWin: navigator with Heinrich Falkenrath, his children and four generations of ancestors"></p>
<p align="center"><sub>The tree in <a href="https://github.com/thobgg/app4webtrees">wtWin</a>: Heinrich Falkenrath with his children and four generations of ancestors.</sub></p>

<p align="center">
  <img src="media/portrait-i101.jpg" width="15%" alt="Studio portrait of an unknown person, Rijksmuseum Amsterdam, CC0">
  <img src="media/portrait-i102.jpg" width="15%" alt="Studio portrait of an unknown person, Rijksmuseum Amsterdam, CC0">
  <img src="media/portrait-i104.jpg" width="15%" alt="Studio portrait of an unknown person, Rijksmuseum Amsterdam, CC0">
  <img src="media/portrait-i105.jpg" width="15%" alt="Studio portrait of an unknown person, Rijksmuseum Amsterdam, CC0">
  <img src="media/portrait-i106.jpg" width="15%" alt="Studio portrait of an unknown person, Rijksmuseum Amsterdam, CC0">
  <img src="media/portrait-i107.jpg" width="15%" alt="Studio portrait of an unknown person, Rijksmuseum Amsterdam, CC0">
</p>
<p align="center"><sub>Portraits: real studio photographs of <b>unknown people</b> from the Rijksmuseum Amsterdam, public domain (CC0).
The people shown have nothing to do with the invented names in the tree. Sources for every file in <a href="FOTOS.md">FOTOS.md</a>.</sub></p>

<p align="center">
  <img src="media/taufeintrag-1833-i130.jpg" width="23%" alt="Baptism 1833">
  <img src="media/heiratsurkunde-1924.jpg" width="23%" alt="Marriage certificate 1924">
  <img src="media/familienbibel.jpg" width="23%" alt="Family chronicle">
  <img src="media/schiffsliste-1952.jpg" width="23%" alt="Passenger list 1952">
</p>
<p align="center"><sub>Church book entries, certificates, the family chronicle and the passenger list are <b>drawn for this tree</b>.
Their texts match the data in the GEDCOM file, so apps can show a transcript next to the scan.</sub></p>

<p align="center"><img src="docs/tafel-ahnenkreis.jpg" width="70%" alt="Fan chart of Jonas Falkenrath over seven generations"></p>
<p align="center"><sub>Fan chart of Jonas Falkenrath: seven complete generations, 127 ancestors.</sub></p>

All pictures in this repository may be used freely under CC0, including the two screenshots. For the portraits,
please do not present the people shown as members of the Falkenrath family outside of a demo context: they are real,
unknown people.

## Download

- The current version is 1.11: [`versionen/falkenrath-1.11.ged`](versionen/falkenrath-1.11.ged) ([direct download](https://github.com/thobgg/falkenrath-demo-tree/raw/main/versionen/falkenrath-1.11.ged)) with the images in [`media/`](media/).
- The [release](https://github.com/thobgg/falkenrath-demo-tree/releases/latest) has a ready-made zip with the GEDCOM 5.5.1 file, all images
  in the same folder and this README, and a GEDZIP (`.gdz`) with the data converted to GEDCOM 7.0 (`werkzeuge/gedcom7.py`).

The tree is in German: names, places, occupations, notes and source titles. Dates and structure are standard GEDCOM.

## What the tree covers

- **Ancestors:** the proband Jonas Falkenrath (I1) has a complete pedigree over seven generations, 127 ancestors,
  with gaps beyond that. Pedigree collapse: the parents of no. 37 are also nos. 88 and 89.
- **Descendants:** a broad line from Johann Friedrich Falkenrath (born 1843) to today, with siblings of the ancestors
  and cousins on both sides.
- **Life events:** two marriages with an early-deceased child, a divorce, soldiers killed in both world wars, two
  emigrations to Milwaukee (1888 and 1952) with an American branch, an unknown mother at the top.
- **Church and civil records:** baptisms, burials, a Catholic line from the Paderborn area, religion, causes of death.
- **Living people** for privacy tests.
- **Godparents and marriage witnesses** in several encodings, see below.
- **Sources in three levels** covering every variant GEDCOM 5.5.1 knows, see below.

## Sources in three levels

| Level | Question | GEDCOM | webtrees |
| - | - | - | - |
| 1 | Where is the source kept? | `0 @R…@ REPO` | Repository |
| 2 | What is the source? | `0 @S…@ SOUR` with `1 REPO`, `2 CALN` (call number), `3 MEDI` | Source |
| 3 | Where exactly is it written? | on the fact: `2 SOUR @S…@` with `3 PAGE`, `3 QUAY` … | Citation |

Repositories, call numbers, addresses and volume ranges are invented; web addresses end in `.example.org`.

- **Church books (140):** one mixed register per parish up to a year between 1790 and 1815, then separate books for
  baptisms, marriages and burials in three volumes each.
- **Civil registers (61):** births, marriages and deaths per registry office. German closure periods split the
  registers: older volumes are in the archive, newer ones still at the registry office.
- **Family collection:** certificates in family hands for the younger direct line (S203).
- **Civil and church events:** the registry office records birth, marriage and death; the church records baptism,
  church wedding and burial. Before 1875 birth and death cite the baptism or burial entry with `3 EVEN CHR` or
  `3 EVEN BURI` and `QUAY 2`. The 15 couples of the direct line from 1890 have two marriages, `TYPE civil` and
  `TYPE religious`.
- **QUAY:** 3 for an entry about the event itself, 2 for derived information, 1 for doubtful, 0 for unreliable.
  About a third of the citations, mostly in side lines, have no `QUAY` on purpose.

### Test cases for sources

| Test case | Where |
| - | - |
| Repository with address, phone, e-mail, web | R5, R22 |
| Repository with name only | R6 |
| Repository with web address and note only | R4 |
| Repository without any source | R40 |
| Source with two repositories (original and digital copy) | volumes of the Uelzen church district, e.g. S5 |
| Source with short title (`ABBR`) | volumes of the Celle church district, e.g. S1 |
| Source with `DATA/AGNC` | volumes of the Lüneburg church district, e.g. S8 |
| Source with image (title page) | S1 |
| Source with text, publisher, image | S3 family bible |
| Source without repository | S4 German casualty lists |
| Call number without medium | civil registers in an archive, e.g. S2 |
| Repository link without call number | registers at the registry office, e.g. S40; S203 |
| Source never cited | S204 |
| Transcript (`DATA/TEXT`), also multi-line with `CONT`/`CONC` | 20 entries, e.g. I130 baptism, F8 marriage, I276 birth |
| Scan attached to the citation | I130, I111 (Latin), F76, I214, I276, I182, I52, F8 |
| Two sources on one fact | I15 birth, F8 civil marriage |
| Conflicting sources (two birth dates) | I39 |
| Source on the person with `EVEN`/`ROLE` (godparent) | I62, I271, I371 |
| Source directly on the family | F8 |
| Source on the name (call name) | I19 |
| Citation with note, `QUAY 1` | I52 burial, I39 second birth |
| Source as plain text without a record, `QUAY 0` | I65 emigration 1888 |
| Marriage without `TYPE` | American branch, e.g. F10 |
| Church wedding cited from a marriage certificate | F3, F6, F7 |

## Godparents and marriage witnesses

Every baptism of the direct line has godparents, every civil marriage of the direct line has two witnesses, and
about half of the church weddings before 1875. Side lines are partly recorded. The reference is webtrees 2.2, which
writes the same form as the GEDCOM-L tags:

```
1 CHR
2 DATE 1 MAY 1897
2 PLAC Celle, Niedersachsen, Deutschland
2 _ASSO @I62@                 godparent with own record (linked)
3 RELA godparent
2 _GODP Friedrich Plate, Anbauer zu Celle     godparent without a record, one line per person
2 SOUR @S81@
3 PAGE Taufe 1897/77
```

- **Linked** (`_ASSO` with `RELA godparent` or `witness`): relatives from the tree. They are alive at the event,
  godparents at least 14, witnesses at least 21 (from 1975: 18), before 1920 men only.
- **Without a record**: `2 _GODP` at the baptism or `2 _WITN` at the marriage, one line per person,
  text `name, occupation at place`.
- Until 1.2 free godparents were a note `Paten: A; B`. Three test cases keep this older form.

### Test cases for godparents and witnesses

| Test case | Where |
| - | - |
| Baptism with linked godparents only | I22, I39 |
| Baptism with `_GODP` only | I52 (matches scan M130), I144 |
| Baptism mixed (`_ASSO` and `_GODP`) | I21, I28 |
| Godparents in the old note form `NOTE Paten: A; B` | I140, I141 |
| Living godmother (privacy) | I1, godmother I10 |
| Note on the godparent (`3 NOTE` under `_ASSO`) | I1 |
| Citation on the godparent (`3 SOUR` under `_ASSO`) | I21, godparent I65 |
| Person is godparent at several baptisms | I377 |
| `RELA godfather` / `godmother` (older webtrees data) | I38, I41 |
| `RELA Godparent`, capitalised (import from another program) | I57 |
| `1 ASSO` on the person instead of in the baptism (older form from other programs) | I58 |
| Witnesses mixed (`_ASSO` and `_WITN`) | F3, F6 |
| Witnesses with `_WITN` only | F38 |
| Witnesses in the old note form `NOTE Trauzeugen: …` | F60 |
| Witnesses also in the transcript of the civil record | F8, F15 |

## DNA

**All DNA data is made up**, like the whole tree. It comes from no person and no testing company; a script
([`werkzeuge/dna.py`](werkzeuge/dna.py)) generated the segments from a fixed seed. The totals fit the relationships in
the tree (guide values of the [Shared cM Project](https://thegeneticgenealogist.com/2020/03/27/version-4-0-march-2020-update-to-the-shared-cm-project/)).

GEDCOM has no form of its own for DNA matches. The file follows the convention of **Gramps** and **Gramps Web**: a
match is an association of type `DNA`, with the shared segments as a table in its note. Other programs (webtrees
included) show it as an ordinary association with a note full of numbers.

```
0 @I1@ INDI
1 FACT M269+, U106+, Y477958+, Z381+, Z301-
2 TYPE Y-DNA
1 ASSO @I12@
2 RELA DNA
2 NOTE Chromosome,Start,End,cM,SNPs
3 CONT 1,31096348,50093545,21.1,4795
```

The tested person is Jonas Falkenrath (I1):

| Match | Relationship | Side | cM | Segments |
|---|---|---|---|---|
| I12 Sven Marwede | first cousin | paternal | 849.9 | 25 |
| I88 Florian Ahlers | first cousin | maternal | 900.0 | 27, one on the X |
| I97 Andrea Bock | mother's first cousin | maternal | 429.9 | 15, one on the X |
| I37 Birgit Kass | father's first cousin | paternal | 400.0 | 14 |
| I94 Emily Falkenrath | second cousin | paternal | 229.9 | 9 |

The table of I94 is written like a German export (semicolon, decimal comma), the others with comma and point. Only the
mother's relatives have segments on the X chromosome, because a man inherits his X from his mother.

**Y-DNA:** Jonas (I1) and Michael Falkenrath (I93) descend in the direct male line from Heinrich Falkenrath (I21) and
therefore belong to the same haplogroup. The attribute `FACT` with `TYPE Y-DNA` lists tested SNPs with `+` (present) or
`-` (absent); the names are real (YFull tree 14.06). For Jonas this gives R-S263, for Michael, with fewer SNPs tested,
R-U106, the group above it.

Checked with Gramps Web API 3.26.0: after importing the 5.5.1 and the 7.0 version, all five matches show up with
relationship, common ancestors and the right side, plus both haplogroups. In the 7.0 version the type is written as
`ROLE OTHER` with `PHRASE DNA`.

### Form of dna4webtrees

Since 1.10 there are also entries in the form written by the webtrees module dna4webtrees
([`werkzeuge/dna2.py`](werkzeuge/dna2.py)). The Gramps entries are unchanged and have no `RESN`.

```
1 EVEN Y-DNA
2 TYPE DNA Test
2 DATE MAY 2023
2 AGNC FamilyTreeDNA
2 NOTE Big Y-700
2 RESN confidential
1 FACT R-U106
2 TYPE Y-DNA Haplogroup
2 DATE MAY 2023
2 AGNC FamilyTreeDNA
2 RESN confidential
1 FACT 2580.4
2 TYPE DNA Match
2 DATE 2022
2 AGNC MyHeritage
2 _ASSO @I1@
3 RELA DNA
2 NOTE Segments: 41
3 CONT Longest segment: 172.3
2 RESN confidential
```

`RESN` is `confidential` for a living person and `privacy` for a dead one. A match is `confidential` unless both
persons are in the tree and dead. The companies exist, the results do not.

| Person | Entry | `RESN` | A program should show |
|---|---|---|---|
| I8 Bernd Falkenrath | Y-DNA test, haplogroup R-U106 | confidential | same male line as I1, I27 and I93 |
| I27 Robert Falkenrath | Y-DNA test, haplogroup I-DF29 | confidential | **error:** other letter than I8 on the same male line |
| I20 Margarete Krümmel (d. 2011) | mtDNA test, haplogroup H1a1 | privacy | same maternal line as I5 |
| I5 Lena Falkenrath | mtDNA test, haplogroup H1a1; autosomal test | confidential | same maternal line as I20 (grandmother) |
| I5 Lena Falkenrath | match with I1 Jonas, 2580.4 cM, 41 segments | confidential | siblings, value within the usual range; the entry also shows at I1 |
| I5 Lena Falkenrath | match with I13 Anke Marwede, 180 cM, 7 segments | confidential | **error:** first cousin, usual is 396 to 1397 cM |
| I5 Lena Falkenrath | match with "J. S." without a record, 62 cM, 3 segments | confidential | no relationship in the tree |
| I16 Hannelore Oberlin (d. 2014) | match with I35 Mathilde Oberlin (d. 2020), 2655.1 cM, 44 segments | privacy | sisters, value within the usual range |
| I93 Michael Falkenrath | match with I1 Jonas in the Gramps form, 194.9 cM, 8 segments, one on the X | none | second cousin, value within the usual range; **error:** segment on the X without a common X ancestor |

Since 1.11 ([`werkzeuge/dna3.py`](werkzeuge/dna3.py)) the four men of the Falkenrath line have Y-STR values (37 markers
in the order of FamilyTreeDNA) and Lena has an mtDNA mutation list, both in the form of dna4webtrees 0.22.0 or later:

```
1 FACT DYS393=13, DYS390=24, DYS19=14, DYS391=11, DYS385=11-14, …
2 CONC …, CDY=36-38, DYS442=12, DYS438=12
2 TYPE Y-DNA STR
2 DATE MAY 2023
2 AGNC FamilyTreeDNA
2 RESN confidential
1 FACT 73G 263G 315.1C 750G 1438G 3010A 4769G 6365C 8860G 15326G 16162G 16209C 16311C 16519C
2 TYPE mtDNA
2 DATE FEB 2024
2 AGNC FamilyTreeDNA
2 RESN confidential
```

| Person | Entry | A program should show |
|---|---|---|
| I8 Bernd Falkenrath | Y-STR, 37 markers | comparison with I1, I93 and I27 |
| I1 Jonas Falkenrath | Y-STR, one marker different from I8 | genetic distance 1 to I8: a match (limit at 37 markers: 4) |
| I93 Michael Falkenrath | Y-STR, three markers different | genetic distance 3 to I8: a match |
| I27 Robert Falkenrath | Y-STR of a quite different line | **error:** genetic distance 48 to I8 on the same male line, fitting I-DF29 |
| I5 Lena Falkenrath | mtDNA mutation list (differences from the rCRS) | gives H1a1 like her recorded haplogroup; 16311C is not explained by it |

The haplogroups are real (YFull YTree 14.07, MTree 1.02). In the 7.0 version `RESN` is in upper case and `_ASSO` with
`RELA DNA` becomes `ASSO` with `ROLE OTHER` and `PHRASE DNA`.

## English version: the Hartley family

For demonstrations and videos in English the same tree exists as the Hartley family of Ludlow, Shropshire:
[`sprachen/en/hartley-1.11.ged`](sprachen/en/hartley-1.11.ged), with pictures as
[hartley-1.11.zip](https://github.com/thobgg/falkenrath-demo-tree/releases/latest/download/hartley-1.11.zip).
Record identifiers, dates, relationships, portraits and DNA entries are the same; Heinrich Falkenrath (I21) is Henry Hartley there.
Names, places, occupations, sources and texts are replaced. The places are in Shropshire, Herefordshire and Lancashire and have coordinates.

The file is generated by `python3 werkzeuge/ableiten.py en` from the German tree; the mappings are in
[`sprachen/en/tabelle.py`](sprachen/en/tabelle.py). What is different:

- Each couple has one marriage. Witnesses and citations of the civil marriage are attached to the church marriage.
- The location records of the farms (`_LOC`), GOV identifier, postal code and Maidenhead locator are missing.
- The drawn certificates and register extracts are missing because they are lettered in German. 130 pictures remain.
- The American branch in Milwaukee also has census entries 1900 to 1950, passenger lists, naturalizations and vital
  records as citations ([`sprachen/en/zusatz.py`](sprachen/en/zusatz.py)): 12 sources, 4 repositories, 32 `CENS` entries.

For testing programs use the German tree. There is no GEDCOM 7.0 version of Hartley.

## GEDCOM 7.0

The release has a GEDCOM 7.0 version, derived with [`werkzeuge/gedcom7.py`](werkzeuge/gedcom7.py):
`_UID`/`_ASSO` become `UID`/`ASSO`, `RELA` becomes `ROLE` (`GODP`, `WITN`, otherwise `PHRASE`), godparents and witnesses
without a record (`_GODP`, `_WITN`) become `ASSO @VOID@` with `PHRASE`, `_GOV` under `PLAC` becomes `EXID` with
`TYPE https://gov.genealogy.net/`, media get `FORM image/jpeg` and `MEDI`, a text-only source becomes its own `SOUR`
record, `RESN` values are written in upper case, and `CONC`, `CHAR`, `GEDC.FORM` are dropped. The other GEDCOM-L tags (`_LOC`, `_GOVTYPE`, `_POST`, `_RUFNAME`,
`_TODO` …) stay as extensions without `HEAD.SCHMA`, since GEDCOM-L has not published URIs for them yet. The main file
stays GEDCOM 5.5.1, which is what webtrees 2.2 reads.

## Error files

`fehler/falkenrath-1.7-fehler.ged` (5.5.1) and `fehler/falkenrath-1.7-fehler-gedcom7.ged` (7.0) are the tree with a block
of error cases added, one per check rule of gedaudit/wtWin. `fehler/fehlerfaelle.tsv` lists which record triggers which
rule. Use them to see whether a program actually finds an error. Made with `werkzeuge/fehlerdatei.py`.

## Loading into webtrees

1. *Control panel → Manage family trees → Create a family tree*, e.g. `falkenrath`.
2. Import `falkenrath-1.11.ged`.
3. Give the tree its own media folder (*Preferences → Media folder*, e.g. `media/falkenrath/`) and upload the files
   from `media/` there (*Control panel → Media → Upload media files*), or copy them into `data/media/falkenrath/`.

## Version

Current version: 1.11 of 2026-11-29 – new are Y-STR values for the four men of the Falkenrath line and an mtDNA mutation list for Lena Falkenrath, see [DNA](#dna). Version 1.10 added DNA entries in the form written by the webtrees module dna4webtrees (tests, haplogroups, matches with `RESN`) and three deliberately wrong entries. Version 1.9 added made-up DNA data for Jonas Falkenrath (I1) in the Gramps form: five matches with relatives and the Y-DNA of two men of the same line. Version 1.8 added Wei Li (I493), who came from China in 2019 and married Julia Schnehage (F155). His date of birth comes from the Chinese lunar calendar: in 5.5.1 `DATE INT 12 SEP 2000 (庚辰年八月十五)`, in 7.0 `DATE 12 SEP 2000` with `PHRASE 庚辰年八月十五`. Earlier intermediate versions are no longer published.

Issues and suggestions for further test cases are welcome.

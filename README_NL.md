<div align="center">

<img src="assets/hero-banner.jpg" alt="Paper Deconstruction: papers uit je beoogde tijdschrift of congres ontleden en er herbruikbare schrijfskills van maken" width="100%" />

# Paper Deconstruction

**Ontleed papers uit je beoogde tijdschrift of congres op structuur, logica, taal en details, en maak er een doorzoekbare bouwstenenbibliotheek en je eigen herbruikbare schrijfskill van**

[English](README.md) · Nederlands

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Codex_%7C_Claude_Code-2ea44f)](#snel-beginnen) [![Zotero](https://img.shields.io/badge/Zotero-Local_Read--Only-cc2936)](#direct-ontleden-vanuit-je-eigen-zotero-bibliotheek) [![Python](https://img.shields.io/badge/Python-3.10%2B_Stdlib-3776ab)](#scripts-om-te-tellen-en-stijl-te-meten) [![Tests](https://img.shields.io/badge/Tests-42_Cases-brightgreen)](#controle-en-tests) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

*Dit is geen algemene pdf-samenvatter en geen pakket met standaardprompts. De skill leest papers rechtstreeks uit je eigen Zotero-bibliotheek of zoekt voorbeeldteksten uit je beoogde tijdschrift of congres. Daar maakt hij een werkwijze voor het schrijven van die je kunt terugzoeken, meten en hergebruiken, en die op je eigen materiaal steunt.*

[Waarom deze skill](#waarom-niet-gewoon-een-pdf-samenvatter) · [Zotero](#direct-ontleden-vanuit-je-eigen-zotero-bibliotheek) · [OSDI-voorbeeld](#het-voorbeeld-in-drie-stappen-van-drie-osdi-papers-naar-een-nieuw-abstract) · [Werkwijze](#de-werkwijze-van-begin-tot-eind) · [Wat de skill kan](#wat-de-skill-kan) · [Snel beginnen](#snel-beginnen) · [Scripts](#scripts-om-te-tellen-en-stijl-te-meten) · [Tests](#controle-en-tests)

</div>

> **Over deze fork.** Dit is een fork van [LunarXuan/paper-deconstruction](https://github.com/LunarXuan/paper-deconstruction). De instructies voor de agent zijn vertaald van het Chinees naar het Engels, en de skill antwoordt in de taal van de gebruiker, voor Nederlandse en Engelse teksten. De proeven die hieronder staan, komen uit het oorspronkelijke project; daar zat geen Nederlandse tekst bij.

---

## Waarom niet gewoon een pdf-samenvatter?

Schrijf je voor een goed congres of tijdschrift, dan is begrijpen wat een paper zegt zelden het probleem. Lastiger is het om **te zien waarom sterke papers uit dat tijdschrift of congres werken, en om hun structuur, logica en stijl op je eigen resultaten toe te passen, zonder over te schrijven of te veel te beweren**.

| Aspect | Gewone pdf-samenvatter | Algemene schrijfprompts | **Paper Deconstruction** |
| :--- | :--- | :--- | :--- |
| **Doel** | De inhoud snel samenvatten | Tekst maken volgens een vast sjabloon | **Voorbeeldteksten uit je beoogde tijdschrift of congres ontleden en schrijven met je eigen gegevens** |
| **Keuze van papers** | Eén pdf die je zelf aanlevert | Geen voorbeeldtekst als basis | Zoekt op tijdschrift of congres, track, soort artikel, recentheid (3 tot 5 jaar) en onderzoeksopzet |
| **Diepte** | Samenvatting op hoofdlijnen en uitleg van formules | Algemeen IMRaD-advies | **Geraamte + functie per alinea en wat er wegvalt + zinsketens + zinspatronen in vier soorten + originele tabellen en figuren** |
| **Stijl** | Op gevoel ("maak het academischer") | Vaste lijst met verboden woorden | **Stijlmeting met methoden uit collegiaal getoetst onderzoek (Biber 67D + EMNLP '24 POS-sjablonen + metadiscourse volgens Hyland + MDD)** |
| **Hergebruik** | Los gesprek, daarna weg | Vaste prompt die moeilijk meegroeit | **Lokale doorzoekbare bouwstenenbibliotheek → eigen schrijfgids → zelfstandige herbruikbare schrijfskill** |
| **Wetenschappelijke integriteit** | Vult snel iets aan wat niet gecontroleerd is | Risico op te grote claims of bijna overschrijven | Houdt **waargenomen / afgeleid / herbruikbaar** strikt uit elkaar en koppelt elk sjabloon aan **voorwaarden voor het bewijs** |

---

## Het voorbeeld in drie stappen: van drie OSDI-papers naar een nieuw abstract

In deze repository zit een volledig voorbeeld dat je stap voor stap kunt nalopen: [`examples/osdi-abstract-demo/`](examples/osdi-abstract-demo/README.md). Het begint met drie gepubliceerde papers van USENIX OSDI. Daaruit ontstaat een zelfstandige schrijfskill, en daarmee een Engels abstract voor een verzonnen systeem (**StageReplay**). De bestanden van het voorbeeld zijn in het Engels.

<div align="center">
  <img src="assets/osdi-demo-showcase.svg" alt="Werkwijze in drie stappen, van OSDI naar StageReplay" width="100%" />
</div>

1. **[Ontleed de papers](examples/osdi-abstract-demo/deconstruction.md)**: vergelijk **TensorFlow (OSDI '16)**, **Ray (OSDI '18)** en **TVM (OSDI '18)** op hoofdstukindeling, functie van elke zin, overgangen tussen alinea's en verwijzingen naar tabellen en figuren.
2. **[Maak een zelfstandige schrijfskill](examples/osdi-abstract-demo/generated-skill/osdi-abstract-demo/SKILL.md)**: vat de terugkerende stappen samen als *wat een storing kost → hoe het systeem de toestand vastlegt en hoe de scheduler werkt → gecontroleerde vergelijking en afweging*. [Lees de schrijfgids per onderdeel](examples/osdi-abstract-demo/generated-skill/osdi-abstract-demo/references/writing-guide.md)
3. **[Schrijf met nieuw projectmateriaal](examples/osdi-abstract-demo/abstract.md)**: neem de opbouw over van de voorbeeldteksten, maar haal elk feit, elke afbakening en elk getal uit de [projectbeschrijving](examples/osdi-abstract-demo/fictional-project.md).

> **Verzonnen lesvoorbeeld. Het systeem, het experiment en de metingen bestaan niet echt:**
>
> *Median recovery time from failure to completed output was 18.4 s with StageReplay and 31.0 s with whole-job restart. Both runtimes matched the failure-free reference outputs in all 240 pairs. In separate failure-free runs, mean throughput was 78 jobs/min with StageReplay and 80 jobs/min with whole-job restart.*

<details>
<summary><b>Bekijk per zin wat er uit de OSDI-voorbeeldteksten komt</b></summary>

| Zinnen in het abstract | Keuze uit de voorbeeldteksten | Feiten uit het verzonnen project |
| :--- | :--- | :--- |
| **Zin 1** | Net als **TVM**: breng de achtergrond meteen terug tot één concreet knelpunt in de praktijk | Als één worker uitvalt en de hele taak opnieuw start, worden stappen herhaald die al klaar waren |
| **Zin 2 en 3** | Net als **TensorFlow en Ray**: leg eerst uit wat het systeem bijhoudt, en dan pas hoe een onderdeel dat gebruikt | StageReplay houdt bij welke uitvoer per stap beschikbaar is; de scheduler voert alleen de ontbrekende stappen opnieuw uit |
| **Zin 4 tot en met 7** | Net als **Ray en TVM**: noem eerst wat er vergeleken wordt, en daarna de winst samen met de nadelen | 240 verzonnen gepaarde runs (hersteltijd en overeenkomst van de uitvoer) en de doorvoer zonder storingen |

Verder: [Voer het voorbeeld zelf uit](examples/osdi-abstract-demo/README.md#reproduce-the-demo) · [Installeer de skill en ontleed je eigen papers](#snel-beginnen)

</details>

---

## De werkwijze van begin tot eind

```mermaid
flowchart LR
    A["1a. Beoogd tijdschrift of congres en onderwerp\n(naam / track / jaren / soort artikel)"] --> B["2. Voorbeeldteksten en hoofdtekst controleren\n(preprint of gepubliceerd / zonder bijlagen)"]
    Z["1b. Eigen Zotero-bibliotheek\n(één paper / collectie met subcollecties / alles)"] --> B
    B --> C["3. Ontleden in vier lagen\nstructuur → logica → taal → details"]
    C --> D["4. Doorzoekbare bouwstenenbibliotheek\n(analysis.md + record.json + originele tabellen en figuren)"]
    C -. "optioneel, alleen Engels" .-> E["Taalprofiel uit een corpus\n(Biber 67D / POS-sjablonen / Hyland)"]
    D --> F["5. Bouwstenen zoeken voor je schrijftaak\n(schrijven met je eigen bewijs)"]
    D --> G["6. Schrijfgids uit meerdere papers\n(met vindplaatsen en voorwaarden)"]
    E -. "Z-scores van je concept" .-> F
    G -. "optioneel" .-> H["Zelfstandige eigen schrijfskill\n(privégegevens blijven in het project)"]
```

---

## Direct ontleden vanuit je eigen Zotero-bibliotheek

Je kunt de skill rechtstreeks naar je **eigen Zotero-bibliotheek** op je computer verwijzen. Pdf's opzoeken, kopiëren of uploaden hoeft dan niet. Je kiest zelf hoeveel je laat ontleden:

| Bereik | Voorbeeldprompt | Wat er gebeurt |
| :--- | :--- | :--- |
| **Eén paper** | `Gebruik $paper-deconstruction om mijn Zotero-bibliotheek te lezen en "<titel van de paper>" te ontleden.` | Zoekt op hele of gedeeltelijke titel, DOI, de sleutel van 8 tekens van een item of bijlage, of een link als `zotero://select/…` of `zotero://open-pdf/…` |
| **Collectie (met subcollecties)** | `Gebruik $paper-deconstruction om mijn Zotero-bibliotheek te lezen en de papers in de collectie "Multi-Agent/Medisch" te ontleden.` | Neemt **alle subcollecties** mee. Staat een item in meer collecties, dan wordt het **maar één keer verwerkt** |
| **Hele bibliotheek** | `Gebruik $paper-deconstruction om mijn Zotero-bibliotheek te lezen en te ontleden.` | Noem je geen bereik, dan gaat het om je hele lokale bibliotheek. Ontbrekende of nog niet gecontroleerde pdf's worden overgeslagen en bij de oplevering op een rij gezet |

### Alleen lezen, en controleren of het de hoofdtekst is

- **Alleen de standaardbibliotheek van Python, en SQLite alleen-lezen**: [`scripts/zotero_local.py`](skills/paper-deconstruction/scripts/zotero_local.py) leest `~/Zotero/zotero.sqlite` op je eigen computer in **alleen-lezenmodus** (Python 3.10+). Met `--data-dir` geef je een andere gegevensmap op, met `--attachment-base-dir` de basismap voor gekoppelde bijlagen. **De lokale API van Zotero hoeft niet aan te staan**, en je originelen in Zotero worden nooit gewijzigd.
- **Bijlagen eruit, beste versie eerst**: het script herkent Supplement, Supporting Information en Appendix aan de Zotero-tags en bestandsnamen. De eerste pagina's worden bekeken om te controleren of het om de hoofdtekst gaat. Zijn er meer pdf's, dan is de volgorde **gepubliceerde versie → geaccepteerd manuscript → preprint**. Zie [`references/zotero.md`](skills/paper-deconstruction/references/zotero.md).

```bash
# Bekijk vanuit de hoofdmap van de repository wat er in Zotero gevonden wordt (alleen lezen)
python skills/paper-deconstruction/scripts/zotero_local.py "Titel van de paper of DOI"
python skills/paper-deconstruction/scripts/zotero_local.py --collection "Multi-Agent/Medisch"
python skills/paper-deconstruction/scripts/zotero_local.py --all
```

---

## Wat de skill kan

### 1. Voorbeeldteksten kiezen die bij je doel passen

- **Sluit aan op waar je wilt publiceren**: voor een tijdschriftartikel bestudeer je tijdschriftartikelen, voor een congrespaper papers uit de officiële congresbundel, met dezelfde track, lengte en soort onderzoek. Voor een scriptie bestudeer je afgeronde scripties van dezelfde opleiding of hetzelfde niveau. Standaard kijkt de skill naar de laatste 3 jaar, en naar 5 jaar als er te weinig is. Of een tekst geschikt is, hangt af van hoe helder de volledige tekst is, en niet alleen van het aantal citaties.
- **Houd versies en inzendeisen uit elkaar**: preprints, geaccepteerde manuscripten en de opgemaakte versie van de uitgever worden apart gehouden. De officiële inzendeisen worden los genoteerd van wat er in gepubliceerde papers aan opmaak te zien is. Heb je al papers op het oog? Controleer dan de bron en begin meteen met ontleden.

### 2. Ontleden in vier lagen

| Laag | Wat er wordt bekeken | Hoe fouten en verzinsels worden voorkomen | Wat je kunt terugzoeken |
| :--- | :--- | :--- | :--- |
| **1. Structuur** | Opbouw van de koppen, grenzen van alinea's, verhoudingen in lengte, plaats van tabellen en figuren | **Twee keer lezen**: de eerste keer alleen koppen en blokken op de pagina, nog niet de betekenis. Het aandeel in de inhoud en de ruimte op de pagina worden apart geteld, en paragrafen en subparagrafen niet dubbel | Geraamte dat je kunt kopiëren, tabel met lengtes en aantallen, overzicht van figuren bij de tekst |
| **2. Logica** | Functie van alinea's, verband tussen alinea's, belangrijke zinsketens | Van elke alinea in de hoofdtekst worden **hoofdfunctie, nevenfuncties en wat er wegvalt** vastgelegd (wat er misgaat als je de alinea schrapt). In de belangrijkste onderdelen ook hoe elke zin op de vorige aansluit | Overzicht per alinea, schema van verbanden, betooglijn van begin tot eind |
| **3. Taal** | Zinspatronen per functie en de stijl per onderdeel | Ingedeeld in **inleiden / bevindingen melden / tegenstelling en nuance / afsluiten**. De skill beschrijft de stap die een zin zet en verwisselt niet alleen de woorden. Woorden over statistiek en oorzaken zijn gekoppeld aan **voorwaarden voor het bewijs** | Korte vindplaatsen + abstracte sjablonen + voorwaarden |
| **4. Details** | Tabellen, figuren, plaats van bronverwijzingen, kleine keuzes in de opmaak | **Originele tabellen en figuren blijven volledig bewaard, met bijschriften en noten** (ook tabellen over meer pagina's) en worden nooit vervangen door een door AI nagetekende versie. Van een verwijzing in de zin of tussen haakjes wordt vastgelegd welke rol die in het betoog heeft | Originele tabellen en figuren, notities over precisie en kopregels, manieren van citeren |

### 3. Stijl meten met corpuslinguïstiek (optioneel, alleen Engels)

[`linguistics.py`](skills/paper-deconstruction/scripts/linguistics.py) steunt op **vier methoden uit collegiaal getoetst onderzoek**. Het script maakt een taalprofiel van je voorbeeldteksten en vergelijkt je Engelse concept daarmee. De vaste volgorde is **opvallend getal → oorspronkelijke zinnen bekijken → beslissen of je iets aanpast**:

- **Taalprofiel met de 67 kenmerken van Biber** (`pybiber` / *PNAS* 2025): meet per duizend woorden onder meer lijdende vormen, nominalisaties, bijvoeglijke naamwoorden vóór het zelfstandig naamwoord en 18 soorten bijzinnen. Ook patronen die vaak in kunstmatig klinkende tekst voorkomen tellen mee, zoals een deelwoordzin achteraan (`, V-ing`). `MATTR(100)` en `TTR(<=200alpha)` voor korte teksten worden strikt uit elkaar gehouden.
- **Zinssjablonen en herhaling** (Shaib et al., *EMNLP* 2024): berekent hoe sterk de reeks woordsoorten te comprimeren is (`pos_zlib_cr`), hoe vaak POS-reeksen van 4 en 5 terugkomen, en of alinea's na elkaar op dezelfde manier beginnen.
- **Academische metadiscourse volgens Hyland**: telt per onderdeel voorzichtige woorden (hedges), stellige woorden (boosters) en hun verhouding, verwijzingen naar de auteur zelf, verbindingswoorden en toelichtende wendingen.
- **Zinsbelasting en samenhang**: meet de gemiddelde dependentieafstand (MDD), het gemiddelde en de variatiecoëfficiënt van de zinslengte, en hoeveel inhoudswoorden opeenvolgende zinnen delen.
- **Terugval en bewaking van de vergelijking**: leest `record.json`, `.tex` in meerdere bestanden (`\input` en `\include` worden gevolgd, alleen binnen de hoofdmap van het manuscript), `.md`, `.txt` en `.pdf`. Ontbreken `spaCy` of `pybiber`, dan gaat het script verder met alleen Python. Z-scores die niet te vergelijken zijn, omdat de gebruikte software of de markering TTR/MATTR verschilt, worden overgeslagen. Zie [`linguistics.md`](skills/paper-deconstruction/references/linguistics.md).

### 4. Lokale bouwstenenbibliotheek zonder extra pakketten

Elke ontlede paper wordt opgeslagen als `analysis.md`, `record.json` en de originele tabellen en figuren in `source/assets/`. [`library.py`](skills/paper-deconstruction/scripts/library.py) gebruikt alleen de **standaardbibliotheek van Python**. Het script meet lengtes, controleert de structuur, maakt een index en zoekt op meerdere voorwaarden tegelijk. Een ingebouwde **beveiliging tegen overschrijven** (ook bij harde links) zorgt dat een opdracht nooit je originele pdf's, records of figuren overschrijft. De opbouw van de bestanden staat in [`library.md`](skills/paper-deconstruction/references/library.md).

### 5. Meta-skill: van schrijfgids naar zelfstandige schrijfskill

Voeg je meer voorbeeldteksten samen, dan laat de schrijfgids zien wat vaker terugkomt, wat maar in één paper voorkomt, wat jouw eigen voorkeur is en wat het tijdschrift of congres officieel vraagt. Daarna kun je van die gids desgewenst een **zelfstandige eigen schrijfskill** maken (`SKILL.md` + `references/writing-guide.md`). Je ongepubliceerde concepten, ruwe gegevens en pdf's blijven in het oorspronkelijke project. De nieuwe skill bewaart alleen de abstracte schrijfstappen, de vindplaatsen van de bronnen en jouw stijlvoorkeuren. Zie [`writing-skill.md`](skills/paper-deconstruction/references/writing-skill.md).

<details>
<summary><b>Bekijk voorbeelden van de uitvoer voor structuur, logica, taal en bibliotheek</b></summary>

#### 1. Geraamte van de structuur (voorbeeld van de vorm)
```text
Paper: <titel van de paper> | Noemer: hoofdtekst (zonder abstract, bijschriften, literatuurlijst en bijlage)
├─ 1. Introduction (21,4%, 5 alinea's)
│  └─ Figuren: Figure 1 (p. 1 rechtsboven, eerst genoemd in p02, toont waar de bestaande aanpak faalt)
├─ 2. Method (34,8%, 8 alinea's)
│  ├─ 2.1 Problem Formulation (3 alinea's)
│  └─ 2.2 Proposed Mechanism (5 alinea's; Algorithm 1 @ p. 4)
└─ 3. Experiments (35,2%, 6 alinea's)
Apart vermeld: Abstract; References; Appendix
```

#### 2. Logica per alinea, met wat er wegvalt
```text
1. Introduction
├─ sec-1-p02 [Hoofdfunctie: eerder werk terugbrengen tot een concrete grens | Nevenfunctie: Figure 1 inleiden]
│  Wat er wegvalt: zonder deze alinea mist het voorgestelde mechanisme een controleerbaar geval waarin het misgaat.
│  Verband met de volgende: voorwaarde → bereidt de ontwerphypothese in sec-1-p03 voor.
└─ sec-1-p03 [Hoofdfunctie: de eigen aanpak en belangrijkste bijdragen noemen]
   Zinsketen (S1→S3): grens van bestaand werk → idee achter het ontwerp → afgebakende winst in het experiment.
```

#### 3. Taalbouwsteen met voorwaarden voor het bewijs
```text
ID: lang-08 | Soort: tegenstelling en nuance | Subfunctie: conclusie beperken tot wat is onderzocht
Stap: noem wat is onderzocht → noem wat er niet onder valt → zeg welk onderzoek daarvoor nodig is
Abstract sjabloon: Binnen <onderzochte situatie> ondersteunen onze resultaten <claim met bewijs>;
                   voor <niet onderzochte situatie> is nog <specifiek onderzoek> nodig.
Voorwaarden: de claim is niet sterker dan de toets; het vervolgonderzoek gaat over iets wat echt niet is onderzocht.
```

#### 4. Opbouw van de lokale bibliotheek
```text
paper-materials/
├── selection.md                # Kandidaten, reden van de keuze, status van de volledige tekst
├── index.json                  # Lichte zoekindex (zonder kopie van de volledige hoofdtekst)
└── papers/
    └── PAPER_ID/
        ├── analysis.md         # Uitleg in vier lagen, met vindplaatsen
        ├── record.json         # Onderdelen, alinea's, verbanden en bouwstenen
        ├── measurements.json   # Verhoudingen in lengte en controle van de structuur
        └── source/
            ├── paper.pdf
            ├── body.md
            ├── publication-page.html
            └── assets/         # Originele tabellen en figuren met volledige bijschriften en noten
```

</details>

---

## Snel beginnen

### 1. Probeer eerst het meegeleverde voorbeeld (niets installeren)

Kloon de repository en open Codex in de hoofdmap. Laat Codex daar de OSDI-voorbeeldskill uitvoeren met de projectbeschrijving van StageReplay ([volledige uitleg](examples/osdi-abstract-demo/README.md#reproduce-the-demo)):

```bash
git clone https://github.com/roosmsg/paper-deconstruction.git
cd paper-deconstruction
```

### 2. Installeer de skill (Codex, Claude Code en andere omgevingen voor Agent Skills)

**Optie A: rechtstreeks in Codex met `$skill-installer` (aanbevolen)**

```text
Gebruik $skill-installer om skills/paper-deconstruction te installeren uit de
GitHub-repository roosmsg/paper-deconstruction. Na de installatie roep ik
$paper-deconstruction aan in een nieuwe taak.
```

**Optie B: zelf kopiëren naar je lokale map met skills** (laat `SKILL.md`, `references/`, `scripts/` en `agents/` bij elkaar)

```bash
# OpenAI Codex (macOS / Linux)
mkdir -p ~/.codex/skills
cp -R skills/paper-deconstruction ~/.codex/skills/paper-deconstruction

# OpenAI Codex (Windows PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse -Force skills\paper-deconstruction "$env:USERPROFILE\.codex\skills\paper-deconstruction"

# Claude Code (indeling volgens Open Agent Skills)
mkdir -p ~/.claude/skills
cp -R skills/paper-deconstruction ~/.claude/skills/paper-deconstruction
```

> Gebruik je een eigen `CODEX_HOME`? Installeer dan in `$CODEX_HOME/skills/paper-deconstruction/`.
> Wil je in `linguistics.py` alle 67 kenmerken van Biber meten en pdf's rechtstreeks lezen, installeer dan ook deze optionele pakketten:
> ```bash
> python -m pip install spacy pybiber "polars<2" pymupdf
> python -m spacy download en_core_web_sm
> ```

### 3. Kies in 30 seconden je ingang

| Wat wil je doen? | Zo vraag je het |
| :--- | :--- |
| **Rechtstreeks uit Zotero lezen** | Noem een titel of DOI, of een collectie (met subcollecties, zonder dubbele items). Noem je niets, dan gaat het om de hele bibliotheek |
| **Voorbeeldteksten kiezen en volledig ontleden in vier lagen** | Geef je onderwerp, het beoogde tijdschrift of congres en de jaren. Je krijgt gecontroleerde voorbeeldteksten en een doorzoekbare bibliotheek |
| **Een eigen pdf ontleden** | Wijs de pdf aan en noem de onderdelen waar het om gaat (bijvoorbeeld Method of Experiments), met de originele tabellen en figuren |
| **Werken in twee talen (NL ↔ EN)** | Laat een Engelse paper in het Nederlands uitleggen en houd de abstracte sjablonen in het Engels, of andersom |
| **Bouwstenen zoeken om mee te schrijven** | Zoek in de bibliotheek (bijvoorbeeld op "onderzoekskloof" of "beperkingen") en schrijf met je eigen resultaten |
| **Van schrijfgids naar zelfstandige skill** | Vergelijk meer papers uit je beoogde tijdschrift of congres en maak er een zelfstandige, herbruikbare schrijfskill van |

<details>
<summary><b>Vier prompts om te kopiëren</b></summary>

#### 1. Voorbeeldteksten kiezen → schrijfgids en eventueel een skill
```text
Gebruik $paper-deconstruction. Ik schrijf een Engelse methodenpaper over NLP.
Kies voorbeeldteksten uit de congressen, tracks en jaren die ik noem.
Kijk vooral naar het abstract en de resultaten. Leg uit wat elke alinea doet,
hoe de belangrijkste zinnen op elkaar aansluiten en hoe getallen en figuren de claims
ondersteunen. Bewaar een schrijfgids met vindplaatsen en vraag daarna of je er een
skill van moet maken.
```

#### 2. Een bepaalde pdf ontleden
```text
Gebruik $paper-deconstruction om de bijgevoegde pdf te ontleden.
Ik bereid een inzending voor een congres voor en wil leren van Method en Experiments.
Geef het geraamte, de functie van elke alinea met wat er wegvalt, en de originele
tabellen en figuren. Leg daarna uit wat ik voor mijn onderzoek kan gebruiken.
```

#### 3. Twee talen (Engelse paper, Nederlandse uitleg, Engelse sjablonen)
```text
Gebruik $paper-deconstruction om deze Engelse paper te ontleden.
Geef de uitleg in het Nederlands, houd de abstracte zinssjablonen in het Engels
en zet er in het Nederlands bij wat elk sjabloon doet en onder welke voorwaarden.
```

#### 4. Bouwstenen zoeken en schrijven met je eigen resultaten
```text
Gebruik $paper-deconstruction om in mijn bouwstenenbibliotheek te zoeken naar
manieren om in de inleiding een onderzoekskloof te introduceren.
Bouw deze alinea op met mijn echte resultaten hieronder. Leg uit welke
bouwstenen je hebt gebruikt en hoe je ze aan mijn bewijs hebt aangepast.
```

</details>

---

## Scripts om te tellen en stijl te meten

Voer deze opdrachten uit vanuit de **hoofdmap van de repository** (vervang `paper-materials` en `PAPER_ID` door je eigen paden):

```bash
# 1. Meteen proberen met het voorbeeld StageReplay (werkt met alleen Python; telt 7 zinnen in de hoofdtekst)
python skills/paper-deconstruction/scripts/linguistics.py profile examples/osdi-abstract-demo/abstract.md

# 2. Maak een taalprofiel van meerdere papers en kijk met Z-scores waar je concept afwijkt
python skills/paper-deconstruction/scripts/linguistics.py profile \
  ./paper-materials/papers/PAPER_1/record.json ./paper-materials/papers/PAPER_2/record.json \
  --output ./work/venue_baseline.json
python skills/paper-deconstruction/scripts/linguistics.py compare \
  ./draft.tex --baseline ./work/venue_baseline.json --top 12

# 3. Meet en controleer een nagekeken record.json (alleen de standaardbibliotheek van Python)
python skills/paper-deconstruction/scripts/library.py measure ./paper-materials/papers/PAPER_ID/record.json \
  --output ./paper-materials/papers/PAPER_ID/measurements.json

# 4. Maak de index of werk hem bij, en zoek op meerdere voorwaarden tegelijk
python skills/paper-deconstruction/scripts/library.py index ./paper-materials --output ./paper-materials/index.json
python skills/paper-deconstruction/scripts/library.py search ./paper-materials/index.json --query "onderzoekskloof" --kind logic
python skills/paper-deconstruction/scripts/library.py search ./paper-materials/index.json --kind table --venue "ACL"
```

> **Wie doet wat**: de lokale scripts tellen, controleren, indexeren, zoeken op trefwoord en meten de stijl; dezelfde invoer geeft steeds dezelfde uitkomst. Papers zoeken, volledige teksten ophalen, pdf's en scans omzetten en de inhoud ontleden doet de agent, met de hulpmiddelen in jouw omgeving. `search` kent ook `--function`, `--section`, `--venue-type`, `--year-from`, `--year-to`, `--direction` en `--limit`.

---

## Talen en grenzen

| Onderwerp | Wat je kunt verwachten |
| :--- | :--- |
| **Taal van paper en uitleg** | Voor Nederlandse en Engelse papers. De uitleg volgt de taal van de gebruiker; je kunt ook om de andere taal of om beide vragen. De optionele stijlmeting werkt alleen voor Engelse tekst |
| **Lengte tellen** | Telt Chinese tekens, woorden in Latijns schrift en getallen samen, met vermelding van de noemer en van wat niet meetelt. Kijk altijd naar de officiële regels voor het aantal woorden ([`structure.md`](skills/paper-deconstruction/references/structure.md)) |
| **Geschikt voor** | Leren schrijven zoals in je beoogde tijdschrift of congres, een eigen bouwstenenbibliotheek opbouwen of een voor je onderzoeksgroep, stijl en herhaling in een concept controleren, en eigen schrijfskills maken |
| **Niet bedoeld voor** | De skill start niet uit zichzelf voor een samenvatting in 30 seconden, een vertaling van een hele tekst of een algemene beoordeling. Hij verzint nooit resultaten of bronnen en tekent nooit "originele" tabellen na |
| **Bekende grenzen** | De proef met een hele paper is gedaan met Engelse papers, en het tellen is getest met gemengde Chinese en Engelse tekst. Voorbeelden met hele Chinese papers worden nog uitgebreid. Bij scans en ingewikkelde pdf's hangt het resultaat af van de software die de pdf omzet; wat ontbreekt, wordt gemarkeerd als `partial` |

---

## Controle en tests

- **42 geautomatiseerde tests van de scripts**:
  - [`test_library.py`](skills/paper-deconstruction/scripts/test_library.py) (**24 tests**): tellen van gemengde Chinese en Engelse tekst, onderliggende paragrafen niet dubbel tellen, weglaten wat niet bij de hoofdtekst hoort, meldingen bij foute records en kapotte links, beveiliging tegen het overschrijven van bronnen en harde links, zoeken op meerdere voorwaarden, en zoeken zonder resultaat.
  - [`test_linguistics.py`](skills/paper-deconstruction/scripts/test_linguistics.py) (**11 tests**): de 7 zinnen van StageReplay, `profile` en `compare` achter elkaar, beveiliging tegen overschrijven, LaTeX-commentaar verwijderen en binnen de hoofdmap blijven, de exacte grens tussen `TTR(<=200alpha)` en `MATTR(100)`, bewaking bij verschillende software, en terugval op alleen Python zonder `spaCy`.
  - [`test_zotero_local.py`](skills/paper-deconstruction/scripts/test_zotero_local.py) (**7 tests**): zoeken op titel, DOI en Zotero-link, collecties met subcollecties zonder dubbele items, collecties met dezelfde naam uit elkaar houden, opgeslagen en gekoppelde bijlagen vinden, en bijlagen met aanvullend materiaal herkennen.
- **Proeven met echte papers**:
  - **Een hele Engelse paper van ACL 2024**: [Speculative Contrastive Decoding](https://aclanthology.org/2024.acl-short.5/) (ACL 2024 Short Papers). Alle 9 pagina's gelezen, 20 stukken hoofdtekst alinea voor alinea beschreven, 45 bouwstenen opgeslagen, 5 figuren en 2 tabellen gecontroleerd en 4 zoekopdrachten uitgeprobeerd.
  - **Het voorbeeld met drie OSDI-papers**: [`examples/osdi-abstract-demo/`](examples/osdi-abstract-demo/deconstruction.md). Hoofdstukindeling, volledige abstracts, een selectie van passages uit de inleiding en verwijzingen naar tabellen en figuren, voor TensorFlow, Ray en TVM.

```bash
# Voer alle tests uit vanuit de hoofdmap van de repository
python -B skills/paper-deconstruction/scripts/test_library.py
python -B skills/paper-deconstruction/scripts/test_linguistics.py
python -B skills/paper-deconstruction/scripts/test_zotero_local.py
```

---

## Opbouw van de repository

```text
paper-deconstruction/
├── README.md                              # Engelse README
├── README_NL.md                           # Nederlandse README
├── LICENSE                                # MIT-licentie
├── assets/
│   ├── hero-banner.jpg                    # Banner met een overzicht van de opbouw
│   └── osdi-demo-showcase.svg             # Schema van de drie stappen, van OSDI naar StageReplay
├── examples/
│   └── osdi-abstract-demo/                # Voorbeeld om zelf uit te voeren, van OSDI naar StageReplay
│       ├── README.md
│       ├── deconstruction.md
│       ├── fictional-project.md
│       ├── abstract.md
│       └── generated-skill/osdi-abstract-demo/
└── skills/
    └── paper-deconstruction/              # De skill die je installeert
        ├── SKILL.md                       # Startpunt: ingangen, regels en werkwijze
        ├── agents/openai.yaml             # Gegevens voor de weergave
        ├── references/                    # 10 naslagbestanden, elk pas gelezen als het nodig is
        │   ├── zotero.md                  # Zotero alleen-lezen doorzoeken en de hoofdtekst controleren
        │   ├── selection.md               # Voorbeeldteksten kiezen en versies controleren
        │   ├── structure.md               # Laag 1: twee keer lezen en regels voor het tellen
        │   ├── logic.md                   # Laag 2: functie van alinea's, wat er wegvalt en zinsketens
        │   ├── language.md                # Laag 3: vier soorten zinspatronen en voorwaarden voor het bewijs
        │   ├── linguistics.md             # Optioneel: vier methoden uit de corpuslinguïstiek
        │   ├── details.md                 # Laag 4: originele tabellen en figuren, verwijzingen en opmaak
        │   ├── library.md                 # Opbouw van de bouwstenenbibliotheek en regels voor het zoeken
        │   ├── writing-guide.md           # Van meer papers naar een schrijfgids
        │   └── writing-skill.md           # Van schrijfgids naar zelfstandige skill
        └── scripts/
            ├── zotero_local.py            # Leest Zotero alleen-lezen (paper / collectie / alles)
            ├── library.py                 # Meten, controleren, indexeren en zoeken (standaardbibliotheek)
            ├── linguistics.py             # Stijlmeting met corpuslinguïstiek (met terugval)
            ├── test_zotero_local.py       # 7 tests voor zoeken in Zotero en dubbele items
            ├── test_library.py            # 24 tests voor de bibliotheek
            └── test_linguistics.py        # 11 tests voor de stijlmeting en de beveiliging
```

---

## Verwante projecten, dank en licentie

De skill werkt met de zoekmachines voor literatuur en de pdf-software die je al hebt, zoals Docling, MinerU of GROBID. Je hoeft vooraf geen grote pakketten te installeren. De opzet is mede geïnspireerd door de volgende opensourceprojecten, met dank aan de makers. Geen ervan is verplicht:

- **Documenten omzetten**: [Docling](https://github.com/docling-project/docling), [MinerU](https://github.com/opendatalab/MinerU), [GROBID](https://github.com/grobidOrg/grobid)
- **Bronnen volgen en betogen analyseren**: [PaperQA2](https://github.com/Future-House/paper-qa), [PaperForge](https://github.com/FeijiangHan/PaperForge)
- **Aanpassen aan tijdschrift of congres, en skills voor academisch schrijven**: [K-Dense-AI/scientific-agent-skills (venue-templates)](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/venue-templates), [Yila-AI](https://github.com/Yila-AI/awesome-research-skills), [SNL-UCSB/paper-writing-skill](https://github.com/SNL-UCSB/paper-writing-skill), [Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill), [PaperSpine](https://github.com/WUBING2023/PaperSpine), [WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills)

Issues en pull requests zijn welkom, vooral uitgewerkte voorbeelden met hele Chinese papers, voorbeelden uit andere vakgebieden en koppelingen met pdf-software. Uitgebracht onder de [MIT-licentie](LICENSE).

---

## Community

Op [LINUX DO](https://linux.do/) vind je opensourcehulpmiddelen, werkwijzen met AI en gesprekken met andere gebruikers.

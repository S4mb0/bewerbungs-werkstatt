# Bewerbungs-Werkstatt

Bewerbungsunterlagen aus eigenen, geprüften Fakten – in wenigen Minuten an jede Stellenausschreibung angepasst, mit [Claude Code](https://claude.com/claude-code).

Du pflegst einmal deine **Stammdaten**: Stationen, Tätigkeiten, Abschlüsse, Skills, jeweils mit Beleg. Für eine Stellenausschreibung wählt Claude daraus das Passende, stellt es in den Vordergrund, formuliert es mit den Begriffen der Anzeige um und erzeugt ein PDF, auf Wunsch mit passendem **Anschreiben**. Dabei gilt eine feste Regel: **Jede Aussage über dich stammt aus deinen Stammdaten.** Claude formuliert um, erfindet aber nichts. Fehlt etwas, das die Anzeige verlangt, fragt Claude nach, statt es dazuzuschreiben.

| klassisch | zwei-spalten | kopfband |
|---|---|---|
| ![Template klassisch](docs/vorschau-klassisch.png) | ![Template zwei-spalten](docs/vorschau-zwei-spalten.png) | ![Template kopfband](docs/vorschau-kopfband.png) |

<sub>Alle drei mit denselben Beispieldaten einer erfundenen Person.</sub>

## Datenschutz zuerst

- Deine Daten liegen in einem eigenen Ordner `daten/`. Er ist ein **eigenes Git-Repo** und gehört nie in dieses öffentliche Repo, denn `.gitignore` schließt ihn aus.
- Standardmäßig bleibt `daten/` **nur auf deinem Rechner**. Wenn du ein Backup auf GitHub willst, dann nur in einem **privaten** Repo. Die Einrichtung prüft das.
- Die Inhalte gehen an Claude, wenn du mit Claude Code arbeitest, genau wie bei jeder anderen Datei, die du Claude zeigst.

## Voraussetzungen

- [Claude Code](https://claude.com/claude-code) (Abo Pro oder höher)
- Python ≥ 3.10
- git
- Chrome, Edge oder Chromium (für die PDF-Erzeugung)

Ein GitHub-Account ist **nicht** nötig. Was fehlt, meldet `einrichten.py` mit dem passenden Installationsbefehl für Windows, macOS oder Linux.

## Installation

### Einfach Claude fragen

Öffne Claude Code in einem beliebigen Ordner und sag:

> Installiere für mich https://github.com/S4mb0/bewerbungs-werkstatt

Claude liest diese Anleitung, fragt dich, wohin das System soll, klont es dorthin und führt `einrichten.py` aus. Fehlt etwas wie Python, git oder ein Browser, nennt Claude dir den Befehl zum Installieren. Befehle führt Claude erst nach deiner Bestätigung aus.

Danach **öffnest du den neuen Ordner `bewerbungs-werkstatt` in Claude Code**. Das geht in einem Terminal mit `cd bewerbungs-werkstatt` und `claude`, in der Desktop-App über einen neuen Chat in diesem Ordner. Die Skills der Werkstatt kennt Claude nur, wenn es in diesem Ordner gestartet wurde. Dort sagst du:

> Richte mich ein.

### Von Hand

```bash
git clone https://github.com/S4mb0/bewerbungs-werkstatt.git
cd bewerbungs-werkstatt
python einrichten.py        # macOS/Linux: python3 einrichten.py
```

Dann den Ordner in Claude Code öffnen und sagen:

> Richte mich ein.

### Danach

Der Skill `einrichten` führt durch alles Weitere. Halte am besten deinen bisherigen Lebenslauf (PDF oder Word) bereit, dazu Zeugnisse und ein Bewerbungsfoto, falls du eins verwenden willst. Du kannst jederzeit abbrechen und später weitermachen.

## Die Skills

Skills sind Abläufe, die Claude Code in diesem Ordner kennt. Du rufst sie nicht mit Befehlen auf, sondern sagst einfach, was du willst.

### `einrichten`: der erste Start

> Richte mich ein. · Hier ist mein alter Lebenslauf: ~/Dokumente/lebenslauf.pdf

Er legt `daten/` an, wahlweise nur lokal oder zusätzlich in einem privaten GitHub-Repo. Dann erfasst er Person und Foto und liest deinen bisherigen Lebenslauf und Zeugnisse ein. Ohne Dokumente fragt er im Interview ab. Was unklar ist, fragt er nach. Mit dir zusammen legt er **Schwerpunkte** fest, also die Richtungen, in die du dich bewirbst, und die **Kategorien** deiner Kenntnisse. Am Ende stehen ein Template und je Schwerpunkt ein **Standardlebenslauf**, den du freigibst. Auf Wunsch liest er auch deine **alten Anschreiben** ein, macht daraus wiederverwendbare Bausteine (Einstieg, Motivation, Schluss) und je Schwerpunkt ein **Standardanschreiben**.

### `lebenslauf-anpassen`: für eine konkrete Stelle

> Hier ist eine Stelle: https://example.org/jobs/123 · Kürz die Projekte, nimm dafür die Wundversorgung rein. · Schreib ein Anschreiben dazu. · Passt, freigeben.

Er speichert den Anzeigentext und wählt den passenden Schwerpunkt. In einer Nachricht zeigt er dir:
- das PDF
- die **Treffer**: Anforderung → was im Lebenslauf dafür steht
- die **Lücken** als Fragen
- was er beim Kürzen gestrichen hat

Danach fragt er, ob ein **Anschreiben** dazukommen soll. Es startet vom Standardanschreiben deines Schwerpunkts, erzählt die stärksten Treffer und fragt dich einmal, was dich an der Stelle reizt: Gründe erfindet er nicht. Das Anschreiben hat eine Seite, im selben Template wie der Lebenslauf.

Du korrigierst im Chat. Betrifft eine Korrektur nicht nur diese Stelle („ohne Profil“, „kein Foto“), fragt er, ob sie ab jetzt immer gelten soll, und merkt sie sich dann als **Vorliebe** in `daten/einstellungen.yaml`, auch für alle künftigen Gespräche. Bei der Freigabe legt er die Bewerbung unter `daten/bewerbungen/` ab und fragt, ob gelungene Formulierungen in die Stammdaten übernommen werden sollen. Ziel: höchstens 15 Minuten von der Anzeige bis zur Freigabe, mit Anschreiben 25.

### `stammdaten-pflegen`: Neues erfassen

> Ich habe letzte Woche die Weiterbildung zur Praxisanleiterin abgeschlossen. · Bei Klinikum X habe ich auch die Dienstplanung gemacht. · Der Eintrag zu Y ist veraltet. · Nie ein Foto im Lebenslauf. · Welche Vorlieben habe ich?

Du erzählst frei, er ordnet zu und fragt nur nach, was für Faktentreue und Pflichtfelder fehlt. Er zeigt dir die Änderung und schreibt sie erst nach deinem OK. Bei Bedarf legt er auch einen neuen Schwerpunkt an. Deine **Vorlieben** (z. B. ohne Profil, Positionen einzeln, höchstens 2 Projekte) zeigt und ändert er ebenfalls.

### `template-pflegen`: das Aussehen

> Mach mir ein Template mit Seitenleiste in Dunkelgrün. · Die Überschriften lieber mit Balken. · Nimm kopfband als Standard.

Ein **Template** ist ein Grundlayout (`klassisch`, `zwei-spalten`, `kopfband`) plus Farbe, Schrift, Fotoform und -position, Stil der Überschriften, Reihenfolge der Abschnitte und auf Wunsch ein fester Zeilenabstand. Bleibt auf der letzten Seite Platz, bekommt der Lebenslauf von selbst etwas **Luft**: mehr Abstand zwischen den Blöcken und Zeilen, in festen Grenzen und ohne neue Seite. Abschalten geht als Vorliebe („nie auffüllen“). Zu jedem Grundlayout gehört ein passendes Anschreiben. Der Skill zeigt dir eine Vorschau mit all deinen Standardlebensläufen und -anschreiben, bevor er etwas speichert. Eigene Templates liegen in `daten/templates/`.

## Was wo liegt

```
bewerbungs-werkstatt/            ← dieses Repo (öffentlich, das System)
├── render.py                    YAML → HTML → PDF und alle Prüfungen
├── einrichten.py                Umgebung, Daten-Repo, Migrationen, Updates
├── migrationen.py               Umstellung älterer Daten auf neue Versionen
├── templates/                   Grundlayouts, mitgelieferte Templates, Schriften
├── beispiel/                    Beispieldaten einer erfundenen Person
├── .claude/skills/              die Skills und ihre gemeinsamen Regeln
├── entwurf/, vorschau/          Arbeitsordner (gitignoriert)
└── daten/                       ← deine Daten: eigenes Git-Repo, gitignoriert
    ├── stammdaten/              Person, Foto, Berufserfahrung, Ausbildung, Projekte, Skills …
    ├── standard/<schwerpunkt>/  Standardlebensläufe und -anschreiben
    ├── bewerbungen/             versendete Bewerbungen mit Anzeigentext
    ├── anlagen/                 bereinigte Nachweise
    ├── templates/               eigene Templates
    └── einstellungen.yaml       Standard-Template, Vorlieben, Schemaversion
```

Alle Daten sind Textdateien (YAML). Du kannst sie auch von Hand bearbeiten; `python render.py --pruefen` sagt dir danach, ob alles stimmt.

## Ohne Claude: die Skripte

```bash
python render.py --pruefen                      # Stammdaten und Lebensläufe prüfen
python render.py daten/standard/<schwerpunkt>   # Lebenslauf (und Anschreiben, falls vorhanden) als PDF erzeugen
python render.py --vorschau kopfband            # alle Standardlebensläufe mit einem Template nach vorschau/
python render.py --daten beispiel beispiel/standard/devops   # mit den Beispieldaten ausprobieren
```

`render.py` startet sich selbst in der `.venv`, die `einrichten.py` angelegt hat. Findet es keinen Browser, hilft die Umgebungsvariable `CHROME` mit dem Pfad. In Containern braucht Chrome oft `CHROME_ARGS=--no-sandbox`.

## Updates

```bash
python einrichten.py --aktualisieren
```

Das holt die neue Version des Systems (`git pull`) und aktualisiert die Python-Pakete. Ändert sich mit dem Update die Struktur der Daten, stellt es `daten/` automatisch um und legt vorher eine Sicherung an: einen Commit in `daten/`, sonst eine Kopie. Deine Daten werden dabei nie überschrieben, weil System und Daten getrennt sind.

Meldet `render.py` „zuerst migrieren“, genügt `python einrichten.py --migrieren`.

Du musst nicht selbst daran denken: Zu Beginn jedes Skills schaut Claude mit `python einrichten.py --update-pruefen` nach, ob es ein Update gibt, und fragt dich, bevor es etwas holt. Ohne Netz wird die Prüfung still übersprungen.

## Mitentwickeln

- Tests: `python -m unittest discover -s tests` mit dem Python der `.venv` (`.venv/Scripts/python` bzw. `.venv/bin/python`). Die CI führt sie bei jedem PR auf Windows, macOS und Linux aus.
- **Regel für Datenänderungen:** Wer etwas ändert, das vorhandene Daten ungültig macht (Feld umbenannt, neues Pflichtfeld, Datei verschoben), erhöht die Schemaversion. Dazu gehören eine Migration in `migrationen.py` und Altdaten unter `tests/schemas/v<N>/`. Ein Test erzwingt das. Neue *optionale* Felder brauchen keine Migration.
- Entscheidungen und Begriffe: [SPEC.md](SPEC.md), [GLOSSARY.md](GLOSSARY.md). Die Regeln, an die sich die Skills halten: [.claude/skills/regeln.md](.claude/skills/regeln.md).
- Geplant: englische Unterlagen, Bewerbungsmappe als ein PDF, Anschreiben für bereits abgelegte Bewerbungen nachreichen.

## Für Claude: Installation auf Zuruf

Bittet dich jemand, dieses Repo zu installieren, und es gibt noch keinen Klon:

1. Frag, in welchen Ordner das System soll. Schlag einen Unterordner `bewerbungs-werkstatt` im aktuellen Arbeitsordner oder im Benutzerordner vor. Existiert dort schon ein Klon, nimm ihn und hol nur Updates (`python einrichten.py --aktualisieren`).
2. `git clone https://github.com/S4mb0/bewerbungs-werkstatt.git <ordner>`. Ein GitHub-Account ist dafür nicht nötig. Fehlt git, nenn den Installationsbefehl für das Betriebssystem (Windows: `winget install Git.Git`, macOS: `xcode-select --install`, Linux: `sudo apt install git`) und warte.
3. Im Klon `python einrichten.py` ausführen (macOS/Linux: `python3`). Was es als fehlend meldet, gibst du mit dem ausgegebenen Befehl an den Nutzer weiter. Installiere nichts auf Systemebene ohne seine Zustimmung.
4. Ist alles bereit, sag dem Nutzer, dass er Claude Code **im Klon-Ordner neu öffnen** soll, damit die Skills geladen werden, und dort „Richte mich ein.“ sagen soll. Leg keine persönlichen Daten an, bevor der Skill `einrichten` läuft.

## Lizenz

Code: [MIT](LICENSE). Die Schriften in `templates/schriften/` stehen unter der [SIL Open Font License](templates/schriften/inter/OFL.txt), siehe die `OFL.txt` je Schrift. Die Beispieldaten sind frei erfunden.

---
name: stammdaten-pflegen
description: Erfasst und ändert die Stammdaten des Nutzers (Tätigkeiten, Projekte, Skills, Abschlüsse, Formulierungen, Bausteine und Rahmendaten fürs Anschreiben) im Gespräch, legt neue Schwerpunkte an und pflegt seine Vorlieben für Lebenslauf und Anschreiben. Verwenden, wenn der Nutzer etwas Neues über seine Arbeit, Projekte oder Abschlüsse erzählt, einen Eintrag korrigieren oder veralten lassen will, wenn ein neuer Schwerpunkt gebraucht wird, oder wenn er eine dauerhafte Vorliebe äußert oder ansehen will (z. B. „nie ein Foto“, „immer ohne Profil“, „welche Vorlieben habe ich?“).
---

# Stammdaten pflegen

Der Nutzer erzählt frei, du machst daraus Einträge in `daten/stammdaten/*.yaml`. Es gibt drei Wege:

- **A. Erfassen und ändern**: neue Einträge, Ergänzungen, Korrekturen, `veraltet`
- **B. Neuer Schwerpunkt**: nur, wenn der Nutzer ihn ausdrücklich will oder `lebenslauf-anpassen` angehalten hat, weil kein Schwerpunkt passt
- **C. Vorlieben**: dauerhafte Wahl, wie Lebensläufe und Anschreiben aussehen oder entstehen

Vor dem ersten Schritt liest du [`../regeln.md`](../regeln.md). Sie gilt für jeden Eintrag, jede ID und jeden Commit. Begriffe: `GLOSSARY.md`. Alle Befehle laufen im Repo-Wurzelordner. Zuerst die Update-Prüfung aus `regeln.md` (Abschnitt „Umgebung“), einmal pro Gespräch.

`daten/stammdaten/offen.md` sammelt, was der Nutzer nachreichen will, und die Lücken aus Stellenausschreibungen. Lies sie mit: Erledigt die Erzählung des Nutzers einen Punkt, streichst du ihn im selben Commit. Was er gerade nicht weiß, trägst du dort ein, statt es zu raten.

## A. Erfassen und ändern

### 1. Zuordnen

Lies die betroffenen Stammdaten-Dateien und ordne jede Aussage des Nutzers zu:

- **Art**: Tätigkeit, Projekt, Skill, Abschluss, Formulierung zu einem bestehenden Eintrag, Korrektur oder `veraltet`. Fürs Anschreiben außerdem: **Baustein** (Einstieg, Motivation oder Schluss ohne Bezug auf eine bestimmte Firma, in `anschreiben.yaml`) oder **Rahmendaten** (Verfügbarkeit, Gehalt). Was der Nutzer über seine Erfahrung erzählt, wird nie ein Baustein, sondern eine Tätigkeit, ein Projekt oder eine Formulierung.
- **Ort**: bei einer Tätigkeit Arbeitgeber und Position (über den Zeitraum), bei einem Projekt der Kontext.
- **Neu oder Ergänzung**: Deckt ein bestehender Eintrag denselben Sachverhalt, ergänzt du ihn (Details, Formulierung, Skills). Seine ID bleibt.
- **Belege**: welche Skills der Eintrag belegt. Fehlt ein Skill in `skills.yaml`, legst du ihn mit an.

Fertig, wenn jede Aussage einem Ziel zugeordnet ist und du weißt, was davon noch fehlt.

### 2. Nachfragen

Frag in **einer** Nachricht nur, was für die Pflichtfelder oder für die Faktentreue fehlt, zum Beispiel:

- Zeitraum, wenn er die Position nicht eindeutig macht
- welches Werkzeug genau, statt „etc.“ oder „Tools“
- eigener Anteil oder Team, wenn die Aussage eine Verantwortung behauptet
- Niveau eines neuen Skills (`Grundlagen`, `gut`, `sehr gut`)
- Schwerpunkte, wenn sie nicht naheliegen

Was der Nutzer nicht gesagt hat, bleibt draußen. Zahlen, Ergebnisse und Verantwortungen schreibst du nur, wenn er sie nennt.

### 3. Vorschlag zeigen

Zeig die Änderung als YAML-Ausschnitt mit Ort, so wie sie in die Datei kommt:

- neue IDs nach den Mustern aus `regeln.md`, vorher mit `grep` auf Eindeutigkeit geprüft
- `kernaussage` als ein Satz in der Sache des Nutzers, mit `**fett**` für die ein, zwei wichtigsten Begriffe
- `details` mit allem, was er erzählt hat, auch was nicht in die Kernaussage passt
- bei Änderungen bestehender Einträge nur die geänderten Zeilen, alt und neu

Bei vielen Einträgen auf einmal schreibst du sie stattdessen gleich in die Dateien, ohne zu committen, lässt `render.py --pruefen` laufen und zeigst eine Übersicht: neue IDs, ergänzte IDs, neue Skills. Der Diff (`git diff daten/stammdaten/`) ist dann der Vorschlag.

Frag nach OK. Korrigiert der Nutzer, zeigst du den Ausschnitt neu. Lehnt er ab, setzt `git -C daten checkout -- stammdaten/` die Dateien zurück.

### 4. Schreiben und prüfen

Nach dem OK:

```bash
python render.py --pruefen
git -C daten status --short
```

Behebe Fehler in den Daten, bis die Prüfung mit Exit-Code 0 endet. Nenne dem Nutzer jede Warnung. `git -C daten status` zeigt nur Dateien unter `stammdaten/`. Dann committen nach `regeln.md`, zum Beispiel `Stammdaten: Tätigkeit taet-lasttests-k6 ergänzt`.

Fertig, wenn der Commit steht.

### 5. Standardlebensläufe

Prüf für jeden Ordner unter `daten/standard/`, ob die Änderung ihn betrifft:

- sein Lebenslauf oder Anschreiben zitiert eine geänderte oder veraltete ID (`grep -l <id> daten/standard/*/*.yaml`), oder
- ein neuer Eintrag trägt seinen Schwerpunkt.

Nenne die betroffenen Standardlebensläufe mit einem Satz, was sich ändern würde, und frag, ob du sie nachziehen sollst. Bei Ja: ändern, `render.py daten/standard/<schwerpunkt>` (Lebenslauf höchstens 2 Seiten, ohne Füllwarnung; ein Anschreiben genau 1 Seite), PDF mit dem Read-Tool ansehen, der Nutzer zeigen, nach Freigabe committen. Bei Nein bleibt der Standardlebenslauf, wie er ist.

## B. Neuer Schwerpunkt

### 1. Vorschlag in einer Runde

Zeig alles in einer Nachricht:

- **ID** (`^[a-z0-9]+(-[a-z0-9]+)*$`, kurz und sprechend) und ein Satz, wofür der Schwerpunkt steht
- **Profiltext** (`profil-<id>`), nur aus Fakten der Stammdaten, Länge wie die vorhandenen Profiltexte
- **Zuordnungen**: welche Tätigkeiten, Projekte und Skills den neuen Schwerpunkt zusätzlich bekommen, als Liste von IDs
- Abgrenzung zum nächstliegenden bestehenden Schwerpunkt in einem Satz

Der Nutzer bestätigt oder korrigiert. Neu zeigen musst du nur, was er geändert hat.

### 2. Schreiben

1. In `daten/stammdaten/profil.yaml` den Schwerpunkt mit Profiltext anlegen.
2. Bei den bestätigten Einträgen die ID in `schwerpunkte` ergänzen.
3. Die Liste der Schwerpunkte in `.claude/skills/regeln.md` (Abschnitt „Schwerpunkte“) und in `GLOSSARY.md` (Eintrag **Schwerpunkt**) nachziehen.
4. `render.py --pruefen`.

### 3. Standardlebenslauf

`daten/standard/<id>/lebenslauf.yaml` anlegen, mit dem nächstliegenden Standardlebenslauf als Vorlage:

- jede Aussage mit `quelle`, Umformuliertes mit `umformuliert: true`
- `schalter` der Vorlage übernimmst du nicht: Sie sind Abweichungen ihres Schwerpunkts. Es gelten die Vorlieben, außer der Nutzer will für den neuen Schwerpunkt ausdrücklich etwas anderes
- `render.py daten/standard/<id>`: höchstens 2 Seiten, Ziel 1, ohne Füllwarnung
- PDF mit dem Read-Tool ansehen, dann dem Nutzer zeigen, mit einem Satz Begründung zur Auswahl

Gibt es Standardanschreiben für andere Schwerpunkte, bietest du eins für den neuen an (Aufbau wie in `einrichten`, Schritt 8.3). Korrekturen einarbeiten, bis der Nutzer freigibt. Dann alles in einem Commit: `Schwerpunkt <id> angelegt`.

Fertig, wenn der Commit steht. Kam der Anlass aus `lebenslauf-anpassen`, geht es dort mit dem neuen Schwerpunkt in Schritt 3 weiter.

## C. Vorlieben

Für Vorlieben, die der Nutzer ohne laufenden Lebenslauf äußert oder sehen will. Regeln, Speicherort und Rangfolge stehen in `regeln.md`, Abschnitt „Vorlieben“. Mitten in `lebenslauf-anpassen` regelt das dort Schritt 7.

### 1. Ansehen

Fragt der Nutzer, welche Vorlieben gelten, zeig in einer Nachricht:

- die Schalter aus `daten/einstellungen.yaml`, jeweils mit Vorgabe, wenn keiner gesetzt ist
- die freien Vorlieben
- Standards, die selbst einen Schalter setzen (`grep -n "schalter" daten/standard/*/*.yaml`), als Abweichung ihres Schwerpunkts

### 2. Ändern oder entfernen

1. Ordne zu: Schalter (`profil`, `foto`, `positionen`, `ausfuellen`, `unterschrift`) oder freier Satz unter `vorlieben`. Ein fester Zeilenabstand ist kein Schalter, sondern gehört ins Template (`template-pflegen`). Personenweit, außer der Nutzer nennt ausdrücklich einen Schwerpunkt.
2. Zeig den Diff an `daten/einstellungen.yaml` (bzw. am Standard) und nenn die Standardlebensläufe, die sich dadurch ändern. Setzt ein Standard denselben Schalter anders, frag, ob diese Abweichung bleibt.
3. Nach OK schreiben, `python render.py --pruefen`, betroffene Standards neu rendern (`python render.py daten/standard/<schwerpunkt>`), PDFs mit dem Read-Tool ansehen, dem Nutzer zeigen.
4. Commit im Daten-Repo: `Vorlieben: <was> (<alle Schwerpunkte | schwerpunkt>)`, mit den neu gerenderten Standards.

Freigegebene Bewerbungen fasst du nicht an: Sie haben ihre Schalter festgeschrieben.

Fertig, wenn der Commit steht.

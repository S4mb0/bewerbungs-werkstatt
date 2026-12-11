# Bewerbung

System, um die eigenen Bewerbungsunterlagen aus geprüften Fakten schnell an einzelne Stellenausschreibungen anzupassen. Jeder Nutzer pflegt seine eigenen Daten in `daten/`.

## Language

**Stammdaten**:
Die eine vollständige Sammlung aller Inhalte über den Nutzer: Tätigkeiten, Skills, Erfahrungen, Projekte, Ausbildung, Abschlüsse. Nur Inhalte, keine Dokumente.
_Avoid_: Master-Profil, Sammlung, Datenbank

### Stammdaten

**Arbeitgeber**:
Ein Unternehmen, bei dem der Nutzer eine oder mehrere Positionen hatte.
_Avoid_: Firma, Station

**Position**:
Ein zusammenhängender Abschnitt bei einem Arbeitgeber mit eigenem Zeitraum, Art (Praktikum, Werkstudent, Ausbildung, Festanstellung) und Titel.
_Avoid_: Stelle, Job, Rolle

**Tätigkeit**:
Eine einzelne sachliche Aussage darüber, was der Nutzer in einer Position getan hat, mit Details und optional freigegebenen Formulierungen.
_Avoid_: Aufgabe, Bullet, Stichpunkt

**Projekt**:
Ein abgegrenztes Vorhaben mit Kontext privat, Studium oder beruflich; kann mehrere Repos bündeln.
_Avoid_: Repo, Hobbyprojekt

**Abschluss**:
Ein Schulabschluss, eine Berufsausbildung, ein Studium oder ein Zertifikat, abgeschlossen oder laufend.
_Avoid_: Bildung, Qualifikation

**Skill**:
Eine Fähigkeit mit Kategorie und Niveau, darunter auch gesprochene Sprachen und Arbeitsweise.
_Avoid_: Kenntnis, Kompetenz

**Beleg**:
Der Verweis einer Tätigkeit, eines Projekts oder einer Anlage auf einen Skill, der zeigt, dass der Skill wirklich vorhanden ist.
_Avoid_: Nachweis, Referenz

**Schwerpunkt**:
Eine Richtung, in die sich der Nutzer bewirbt (z. B. devops oder embedded); jeder Nutzer legt seine eigenen an.
_Avoid_: Tag, Kategorie, Profil

**Profiltext**:
Der einleitende Absatz eines Lebenslaufs; in den Stammdaten je Schwerpunkt als Ausgangstext hinterlegt.
_Avoid_: Summary, Über mich

### Lebenslauf und Bewerbung

**Lebenslauf**:
Eine konkrete Auswahl und Formulierung aus den Stammdaten, dargestellt im Template.
_Avoid_: CV, Resume

**Standardlebenslauf**:
Ein vom Nutzer freigegebener Lebenslauf für einen Schwerpunkt, ohne Bezug zu einer bestimmten Stellenausschreibung; Ausgangspunkt jeder Anpassung. Was für alle Schwerpunkte gelten soll, steht nicht in ihm, sondern als Vorliebe in den Einstellungen.
_Avoid_: Basis-CV, Default

**Lücke**:
Eine Anforderung einer Stellenausschreibung, für die es in den Stammdaten keine Entsprechung gibt.
_Avoid_: fehlender Skill, Gap

**Stellenausschreibung**:
Die Anzeige einer konkreten Stelle, an die ein Lebenslauf angepasst wird.
_Avoid_: Stellenbeschreibung, Job-Posting

**Template**:
Das Aussehen der Bewerbungsunterlagen, unabhängig vom Inhalt: ein Grundlayout plus Parameter wie Farbe, Schrift, Foto, Überschriften und Reihenfolge der Abschnitte. Es gibt mehrere, eins davon ist das Standard-Template.
_Avoid_: Vorlage, Design, Theme

**Grundlayout**:
Die Struktur, auf der ein Template aufbaut (z. B. einspaltig, zwei Spalten mit Seitenleiste, Kopfband). Legt fest, welche Parameter ein Template setzen darf.
_Avoid_: Layout, Basis-Template

**Einstellungen**:
Die persönlichen Vorgaben in `daten/einstellungen.yaml`: das Standard-Template und die Vorlieben.
_Avoid_: Konfiguration, Config

**Luft**:
Zusätzlicher Abstand im Lebenslauf, wenn auf der letzten Seite Platz bleibt: erst zwischen den Blöcken, dann zwischen den Zeilen, in festen Grenzen und ohne die Seitenzahl zu ändern. Schalter `ausfuellen`.
_Avoid_: Auffüllen, Padding, Streckung

**Vorliebe**:
Eine dauerhafte Wahl des Nutzers, wie seine Lebensläufe und Anschreiben aussehen oder entstehen: ein Schalter (Profil, Foto, Positionen, Unterschrift) oder ein freier Satz („höchstens 2 Projekte“). Steht in den Einstellungen und gilt für alle Schwerpunkte; ein Standardlebenslauf kann für seinen Schwerpunkt bewusst abweichen.
_Avoid_: Präferenz, Memory, Setting

**Daten-Repo**:
Der Ordner `daten/` mit allen persönlichen Daten als eigenes Git-Repo, lokal oder mit privatem Remote; getrennt vom System.
_Avoid_: Datenbank, Profil-Repo

**Kategorie**:
Die Gruppe, unter der ein Skill bei „Kenntnisse“ erscheint (z. B. Programmiersprachen); jeder Nutzer legt seine eigenen an, `gesprochene-sprache` und `arbeitsweise` haben eine feste Bedeutung.
_Avoid_: Bereich, Rubrik

**Entwurf**:
Ein angepasster Lebenslauf, den der Nutzer noch nicht freigegeben hat; wird erst mit der Freigabe zur Bewerbung.
_Avoid_: Draft, Zwischenstand

**Bewerbung**:
Ein tatsächlich versendeter Lebenslauf, gegebenenfalls mit Anschreiben, zusammen mit seiner Stellenausschreibung, Firma und Datum.
_Avoid_: Versand, Version, Application

**Anschreiben**:
Der Brief zu einer Bewerbung, eine Seite, im selben Template wie ihr Lebenslauf. Besteht aus Absätzen; jede Aussage über den Nutzer ist durch Stammdaten gedeckt, Bezüge auf Firma und Stelle kommen aus der Stellenausschreibung, die Motivation vom Nutzer.
_Avoid_: Motivationsschreiben, Cover Letter

**Standardanschreiben**:
Ein vom Nutzer freigegebenes Anschreiben für einen Schwerpunkt, mit Platzhaltern statt Firma und Stelle; Ausgangspunkt jedes Anschreibens einer Bewerbung.
_Avoid_: Musteranschreiben, Vorlage

**Baustein**:
Ein freigegebener Absatz fürs Anschreiben ohne Bezug auf eine bestimmte Firma: Einstieg, Motivation oder Schluss. Gehört zu den Stammdaten. Aussagen über die eigene Erfahrung sind nie Bausteine, sondern Tätigkeiten, Projekte oder Formulierungen.
_Avoid_: Textbaustein-Sammlung, Snippet

**Anlage**:
Ein Nachweis-Dokument (Zeugnis, Urkunde), das einer Bewerbung beiliegt. Keine Stammdaten.
_Avoid_: Zertifikat-Datei, Attachment

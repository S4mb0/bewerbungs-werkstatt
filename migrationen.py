"""Migrationen der Datenstruktur in daten/.

Regel: Jede Änderung am System, die vorhandene Daten ungültig macht (Feld umbenannt, neues Pflichtfeld,
Datei verschoben …), erhöht SCHEMAVERSION und bringt hier eine Migration von N nach N+1 mit. Neue optionale
Felder brauchen keine. Für jede alte Version liegen Beispieldaten unter tests/schemas/v<N>/; der Test
migriert sie und prüft sie mit render.py.

Migrationen arbeiten textbasiert und nur mit der Standardbibliothek, damit Kommentare in den YAML-Dateien
erhalten bleiben. Aufruf normalerweise über `python einrichten.py --migrieren` (legt vorher eine Sicherung an).

    python migrationen.py [--daten <ordner>]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Callable

REPO = Path(__file__).resolve().parent
VERSION_MUSTER = re.compile(r"^schemaversion:\s*(\d+)\s*(#.*)?$", re.M)


def einstellungen(daten: Path) -> Path:
    return daten / "einstellungen.yaml"


def lies_version(daten: Path) -> int:
    """Schemaversion der Daten; ohne einstellungen.yaml oder ohne Feld gilt 0."""
    pfad = einstellungen(daten)
    if not pfad.exists():
        return 0
    treffer = VERSION_MUSTER.search(pfad.read_text(encoding="utf-8"))
    return int(treffer.group(1)) if treffer else 0


def setze_version(daten: Path, version: int) -> None:
    pfad = einstellungen(daten)
    zeile = f"schemaversion: {version}  # nicht von Hand ändern, siehe einrichten.py --migrieren"
    if not pfad.exists():
        pfad.write_text("# Persönliche Einstellungen.\n" + zeile + "\n", encoding="utf-8")
        return
    text = pfad.read_text(encoding="utf-8")
    if VERSION_MUSTER.search(text):
        text = VERSION_MUSTER.sub(zeile, text, count=1)
    else:
        # nach den Kopfkommentaren einfügen
        zeilen = text.splitlines(keepends=True)
        i = 0
        while i < len(zeilen) and zeilen[i].lstrip().startswith("#"):
            i += 1
        zeilen.insert(i, zeile + "\n")
        text = "".join(zeilen)
    pfad.write_text(text, encoding="utf-8")


# --------------------------------------------------------------------------- Migrationen

def migration_0_auf_1(daten: Path) -> list[str]:
    """Skill-Kategorien kommen aus stammdaten/kategorien.yaml statt aus render.py; schemaversion wird eingeführt."""
    erledigt = []
    kategorien = daten / "stammdaten" / "kategorien.yaml"
    if not kategorien.exists():
        kategorien.write_text(
            "# Kategorien der Skills, in der Reihenfolge, in der sie unter „Kenntnisse“ erscheinen.\n"
            "# gesprochene-sprache und arbeitsweise haben eine feste Bedeutung und müssen bleiben.\n"
            "# (angelegt von Migration 0 → 1 mit den bis dahin fest eingebauten Kategorien)\n"
            "kategorien:\n"
            "  - {id: programmiersprache, name: Programmiersprachen}\n"
            "  - {id: embedded-elektronik, name: Embedded & Elektronik}\n"
            "  - {id: cloud-betrieb, name: Cloud & Betrieb}\n"
            "  - {id: werkzeug-os, name: Tools & Systeme}\n"
            "  - {id: arbeitsweise, name: Arbeitsweise}\n"
            "  - {id: gesprochene-sprache, name: Sprachen}\n",
            encoding="utf-8")
        erledigt.append("stammdaten/kategorien.yaml mit den bisherigen Kategorien angelegt")
    return erledigt


SCHALTER_KOPF = re.compile(r"^schalter:[ \t]*(\{(?P<fluss>.*)\})?[ \t]*(#.*)?$")
SCHALTER_KIND = re.compile(r"^(?P<einzug>[ \t]+)(?P<k>[a-z]+):[ \t]*(?P<v>[^#\s]+)")
# Vorgabe der Schalter bis Schema 1 (ohne Vorlieben galten sie überall), als YAML-Text
LEBENSLAUF_VORGABE = {"profil": "true", "foto": "true", "positionen": "zusammengefasst"}
ANSCHREIBEN_VORGABE = {"unterschrift": "true"}


def _schalter_block(zeilen: list[str]):
    """(start, ende, werte, fluss) des Blocks 'schalter:' auf oberster Ebene, sonst None. werte als YAML-Text."""
    for i, z in enumerate(zeilen):
        m = SCHALTER_KOPF.match(z.rstrip("\r\n"))
        if not m:
            continue
        if m.group("fluss") is not None:
            werte = {}
            for teil in m.group("fluss").split(","):
                if ":" in teil:
                    k, v = teil.split(":", 1)
                    werte[k.strip()] = v.strip()
            return i, i + 1, werte, True
        j, werte = i + 1, {}
        while j < len(zeilen) and (zeilen[j].strip() == "" or zeilen[j][0] in " \t"):
            mk = SCHALTER_KIND.match(zeilen[j])
            if mk:
                werte[mk["k"]] = mk["v"]
            j += 1
        while j > i + 1 and zeilen[j - 1].strip() == "":
            j -= 1   # Leerzeilen nach dem Block gehören nicht dazu
        return i, j, werte, False
    return None


def _fluss(werte: dict[str, str]) -> str:
    return "schalter: {" + ", ".join(f"{k}: {v}" for k, v in werte.items()) + "}\n"


def ohne_vorgabe_schalter(pfad: Path, vorgabe: dict[str, str]) -> list[str]:
    """Entfernt Schalter, die genau der Vorgabe entsprechen. Gibt die entfernten Schlüssel zurück."""
    zeilen = pfad.read_text(encoding="utf-8").splitlines(keepends=True)
    block = _schalter_block(zeilen)
    if block is None:
        return []
    start, ende, werte, fluss = block
    weg = [k for k, v in werte.items() if vorgabe.get(k) == v.lower()]
    if not weg:
        return []
    rest = {k: v for k, v in werte.items() if k not in weg}
    if not rest:
        neu = []
    elif fluss:
        neu = [_fluss(rest)]
    else:
        neu = [zeilen[start]] + [z for z in zeilen[start + 1:ende]
                                 if not ((m := SCHALTER_KIND.match(z)) and m["k"] in weg)]
    zeilen[start:ende] = neu
    pfad.write_text("".join(zeilen), encoding="utf-8")
    return weg


def mit_allen_schaltern(pfad: Path, vorgabe: dict[str, str], vor: str, schema: int = 2) -> list[str]:
    """Trägt fehlende Schalter mit dem Vorgabewert ein (ohne Block: neuer Block vor der Zeile, die mit vor beginnt).
    Gibt die eingetragenen Schlüssel zurück."""
    zeilen = pfad.read_text(encoding="utf-8").splitlines(keepends=True)
    block = _schalter_block(zeilen)
    if block is None:
        fehlt = dict(vorgabe)
        neu = [f"schalter:  # bei der Migration auf Schema {schema} festgeschrieben\n"] + \
              [f"  {k}: {v}\n" for k, v in fehlt.items()]
        i = next((i for i, z in enumerate(zeilen) if z.startswith(vor)), len(zeilen))
        if i == len(zeilen) and zeilen and not zeilen[-1].endswith("\n"):
            zeilen[-1] += "\n"
        zeilen[i:i] = neu
    else:
        start, ende, werte, fluss = block
        fehlt = {k: v for k, v in vorgabe.items() if k not in werte}
        if not fehlt:
            return []
        if fluss:
            zeilen[start:ende] = [_fluss({**werte, **fehlt})]
        else:
            einzug = next((m["einzug"] for z in zeilen[start + 1:ende] if (m := SCHALTER_KIND.match(z))), "  ")
            if not zeilen[ende - 1].endswith("\n"):
                zeilen[ende - 1] += "\n"
            zeilen[ende:ende] = [f"{einzug}{k}: {v}\n" for k, v in fehlt.items()]
    pfad.write_text("".join(zeilen), encoding="utf-8")
    return list(fehlt)


def migration_1_auf_2(daten: Path) -> list[str]:
    """Vorlieben: Schalter können jetzt in einstellungen.yaml stehen, ein Lebenslauf bzw. Anschreiben schlägt sie.

    - Standardlebensläufe und -anschreiben verlieren Schalter, die nur die Vorgabe wiederholen. Sonst würde eine
      Vorliebe (z. B. foto: false) dort nie greifen. Am Ergebnis ändert das nichts.
    - Bewerbungen bekommen alle Schalter mit ihrem bisherigen Wert, damit spätere Vorlieben sie nicht verändern.
    """
    erledigt = []
    for ordner in sorted(p for p in (daten / "standard").glob("*") if p.is_dir()):
        for datei, vorgabe in (("lebenslauf.yaml", LEBENSLAUF_VORGABE), ("anschreiben.yaml", ANSCHREIBEN_VORGABE)):
            pfad = ordner / datei
            if pfad.exists() and (weg := ohne_vorgabe_schalter(pfad, vorgabe)):
                erledigt.append(f"standard/{ordner.name}/{datei}: Vorgabe-Schalter entfernt ({', '.join(weg)})")
    for ordner in sorted(p for p in (daten / "bewerbungen").glob("*") if p.is_dir()):
        for datei, vorgabe, vor in (("lebenslauf.yaml", LEBENSLAUF_VORGABE, "berufserfahrung:"),
                                    ("anschreiben.yaml", ANSCHREIBEN_VORGABE, "absaetze:")):
            pfad = ordner / datei
            if pfad.exists() and (dazu := mit_allen_schaltern(pfad, vorgabe, vor)):
                erledigt.append(f"bewerbungen/{ordner.name}/{datei}: Schalter festgeschrieben ({', '.join(dazu)})")
    return erledigt


def migration_2_auf_3(daten: Path) -> list[str]:
    """Luft: Der neue Schalter ausfuellen ist standardmäßig an.

    - Bewerbungen bekommen ausfuellen: false, damit sie beim Neu-Rendern so aussehen wie versendet.
    - Standardlebensläufe bekommen nichts, sie sollen Luft bekommen. Ihre PDFs rendert der Skill danach neu.
    """
    erledigt = []
    for ordner in sorted(p for p in (daten / "bewerbungen").glob("*") if p.is_dir()):
        pfad = ordner / "lebenslauf.yaml"
        if pfad.exists() and mit_allen_schaltern(pfad, {"ausfuellen": "false"}, "berufserfahrung:", schema=3):
            erledigt.append(f"bewerbungen/{ordner.name}/lebenslauf.yaml: ausfuellen: false festgeschrieben")
    if any((daten / "standard").glob("*/lebenslauf.yaml")):
        erledigt.append("Standardlebensläufe bekommen Luft: neu rendern (render.py daten/standard/<schwerpunkt>) "
                        "und committen")
    return erledigt


# Version N -> Funktion, die von N nach N+1 migriert
MIGRATIONEN: dict[int, Callable[[Path], list[str]]] = {
    0: migration_0_auf_1,
    1: migration_1_auf_2,
    2: migration_2_auf_3,
}
SCHEMAVERSION = len(MIGRATIONEN)


def migriere(daten: Path, ausgabe=print) -> int:
    """Migriert daten/ auf SCHEMAVERSION. Gibt die Version vorher zurück. Wirft ValueError bei zu neuen Daten."""
    vorher = lies_version(daten)
    if vorher > SCHEMAVERSION:
        raise ValueError(f"Die Daten haben Schema {vorher}, dieses System kennt nur bis {SCHEMAVERSION} – "
                         f"System aktualisieren (python einrichten.py --aktualisieren)")
    for v in range(vorher, SCHEMAVERSION):
        for zeile in MIGRATIONEN[v](daten):
            ausgabe(f"MIGRATION {v} → {v + 1}: {zeile}")
        setze_version(daten, v + 1)
    if vorher == SCHEMAVERSION:
        ausgabe(f"MIGRATION nicht nötig, Schema {SCHEMAVERSION} ist aktuell")
    else:
        ausgabe(f"MIGRATION Schema {vorher} → {SCHEMAVERSION} fertig")
    return vorher


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Daten auf die aktuelle Schemaversion migrieren (ohne Sicherung).")
    ap.add_argument("--daten", type=Path, default=REPO / "daten")
    args = ap.parse_args(argv)
    if not (args.daten / "stammdaten").is_dir():
        print(f"FEHLER   {args.daten / 'stammdaten'} fehlt")
        return 1
    try:
        migriere(args.daten)
    except ValueError as e:
        print(f"FEHLER   {e}")
        return 1
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

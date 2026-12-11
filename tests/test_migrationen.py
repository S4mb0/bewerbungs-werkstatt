"""Tests für Schemaversion, Migrationen und einrichten.py.

Aufruf: python -m unittest discover -s tests -v   (mit dem Python der .venv)
"""

import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
import einrichten  # noqa: E402
import migrationen  # noqa: E402
import render  # noqa: E402

SCHEMAS = REPO / "tests" / "schemas"


def still(funktion, *argumente):
    aus = io.StringIO()
    with contextlib.redirect_stdout(aus):
        ergebnis = funktion(*argumente)
    return ergebnis, aus.getvalue()


class Migrationen(unittest.TestCase):

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="migration-test-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_migrationen_lueckenlos(self):
        """Jede Version unter SCHEMAVERSION hat eine Migration und Altdaten in tests/schemas/v<N>/."""
        self.assertEqual(set(migrationen.MIGRATIONEN), set(range(migrationen.SCHEMAVERSION)))
        for v in range(migrationen.SCHEMAVERSION):
            self.assertTrue((SCHEMAS / f"v{v}" / "stammdaten").is_dir(),
                            f"tests/schemas/v{v}/ fehlt – Altdaten für die Migration {v} → {v + 1} ablegen")

    def test_altdaten_jeder_version_werden_gueltig(self):
        for ordner in sorted(SCHEMAS.glob("v*")):
            with self.subTest(schema=ordner.name):
                daten = self.tmp / ordner.name
                shutil.copytree(ordner, daten)
                self.assertEqual(migrationen.lies_version(daten), int(ordner.name[1:]))
                code, aus = still(render.main, ["--daten", str(daten), "--pruefen"])
                self.assertEqual(code, 1, aus)
                self.assertIn("zuerst migrieren", aus)
                _, aus = still(migrationen.migriere, daten)
                self.assertEqual(migrationen.lies_version(daten), migrationen.SCHEMAVERSION)
                code, aus = still(render.main, ["--daten", str(daten), "--pruefen"])
                self.assertEqual(code, 0, aus)

    def test_migration_1_auf_2_schalter(self):
        daten = self.tmp / "daten"
        shutil.copytree(SCHEMAS / "v1", daten)
        (daten / "standard" / "devops" / "anschreiben.yaml").write_text(
            "schalter: {unterschrift: true}\nabsaetze: []\n", encoding="utf-8")   # Flussform, nur Vorgabe
        aus = "\n".join(migrationen.migration_1_auf_2(daten))   # nur dieser Schritt, spätere fügen Schalter hinzu
        lies = lambda pfad: (daten / pfad).read_text(encoding="utf-8")  # noqa: E731

        # Standard: Schalter, die nur die Vorgabe wiederholen, fallen weg (samt leerem Block)
        standard = lies("standard/devops/lebenslauf.yaml")
        self.assertNotIn("schalter:", standard)
        self.assertIn("profil:\n  quelle: profil-devops\nberufserfahrung:", standard)
        self.assertNotIn("schalter", lies("standard/devops/anschreiben.yaml"))
        self.assertIn("Vorgabe-Schalter entfernt (foto, positionen)", aus)

        # Bewerbung ohne Schalter: alle festgeschrieben, vor berufserfahrung bzw. absaetze
        b1 = "bewerbungen/2026-03-05_beispiel_devops-engineer"
        self.assertIn("schalter:  # bei der Migration auf Schema 2 festgeschrieben\n  profil: true\n  foto: true\n"
                      "  positionen: zusammengefasst\nberufserfahrung:", lies(f"{b1}/lebenslauf.yaml"))
        self.assertIn("  unterschrift: true\nabsaetze:", lies(f"{b1}/anschreiben.yaml"))

        # Bewerbung mit eigenem Schalter in Flussform: der bleibt, die übrigen kommen dazu
        b2 = "bewerbungen/2026-04-01_muster_cloud-engineer"
        self.assertIn("schalter: {positionen: einzeln, profil: true, foto: true}\n", lies(f"{b2}/lebenslauf.yaml"))

        # zweiter Lauf ändert nichts; nach allen Migrationen gültig
        vorher = {p: p.read_text(encoding="utf-8") for p in daten.rglob("*.yaml")}
        self.assertEqual(migrationen.migration_1_auf_2(daten), [])
        self.assertEqual({p: p.read_text(encoding="utf-8") for p in daten.rglob("*.yaml")}, vorher)
        still(migrationen.migriere, daten)
        code, aus = still(render.main, ["--daten", str(daten), "--pruefen",
                                        str(daten / b1), str(daten / b2), str(daten / "standard" / "devops")])
        self.assertEqual(code, 0, aus)

    def test_migration_2_auf_3_luft(self):
        daten = self.tmp / "daten"
        shutil.copytree(SCHEMAS / "v2", daten)
        standard_vorher = (daten / "standard" / "devops" / "lebenslauf.yaml").read_text(encoding="utf-8")
        _, aus = still(migrationen.migriere, daten)
        lies = lambda pfad: (daten / pfad).read_text(encoding="utf-8")  # noqa: E731

        # Bewerbungen: ausfuellen: false dazu, in Block- wie in Flussform; Standards bleiben, wie sie sind
        self.assertIn("  positionen: zusammengefasst\n  ausfuellen: false\nberufserfahrung:",
                      lies("bewerbungen/2026-05-04_beispiel_devops-engineer/lebenslauf.yaml"))
        self.assertIn("schalter: {profil: false, foto: true, positionen: einzeln, ausfuellen: false}\n",
                      lies("bewerbungen/2026-06-10_muster_platform-engineer/lebenslauf.yaml"))
        self.assertEqual(lies("standard/devops/lebenslauf.yaml"), standard_vorher)
        self.assertIn("Standardlebensläufe bekommen Luft", aus)

        # gültig, und die Bewerbungen haben wirklich keine Luft mehr
        ordner = sorted((daten / "bewerbungen").glob("*"))
        code, aus = still(render.main, ["--daten", str(daten), "--pruefen", *map(str, ordner)])
        self.assertEqual(code, 0, aus)
        b = render.Befunde()
        sd = render.lade_stammdaten(daten / "stammdaten", b)
        for o in ordner:
            self.assertFalse(render.lebenslauf_schalter(render.pruefe_lebenslauf(sd, o, b), None)["ausfuellen"])

        # zweiter Lauf ändert an den Bewerbungen nichts
        vorher = {p: p.read_text(encoding="utf-8") for p in daten.rglob("*.yaml")}
        migrationen.migration_2_auf_3(daten)
        self.assertEqual({p: p.read_text(encoding="utf-8") for p in daten.rglob("*.yaml")}, vorher)

    def test_migration_1_auf_2_behaelt_abweichungen(self):
        daten = self.tmp / "daten"
        shutil.copytree(SCHEMAS / "v1", daten)
        pfad = daten / "standard" / "devops" / "lebenslauf.yaml"
        pfad.write_text(pfad.read_text(encoding="utf-8").replace("  foto: true\n", "  foto: false  # ohne Foto\n"),
                        encoding="utf-8")
        still(migrationen.migriere, daten)
        text = pfad.read_text(encoding="utf-8")
        self.assertIn("schalter:\n  foto: false  # ohne Foto\nberufserfahrung:", text)

    def test_beispiel_ist_aktuell(self):
        self.assertEqual(migrationen.lies_version(REPO / "beispiel"), migrationen.SCHEMAVERSION)

    def test_zu_neue_daten(self):
        daten = self.tmp / "daten"
        shutil.copytree(REPO / "beispiel", daten)
        migrationen.setze_version(daten, migrationen.SCHEMAVERSION + 1)
        code, aus = still(render.main, ["--daten", str(daten), "--pruefen"])
        self.assertEqual(code, 1, aus)
        self.assertIn("System aktualisieren", aus)
        with self.assertRaises(ValueError):
            still(migrationen.migriere, daten)

    def test_setze_version_behaelt_kommentare(self):
        daten = self.tmp / "daten"
        daten.mkdir()
        (daten / "einstellungen.yaml").write_text("# Kopf\n# zweite Zeile\ntemplate: kopfband  # mein Template\n",
                                                  encoding="utf-8")
        migrationen.setze_version(daten, 3)
        text = (daten / "einstellungen.yaml").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Kopf\n# zweite Zeile\nschemaversion: 3"), text)
        self.assertIn("template: kopfband  # mein Template", text)
        migrationen.setze_version(daten, 4)
        self.assertEqual(migrationen.lies_version(daten), 4)
        self.assertEqual((daten / "einstellungen.yaml").read_text(encoding="utf-8").count("schemaversion"), 1)

    def test_ohne_einstellungen_gilt_version_0(self):
        self.assertEqual(migrationen.lies_version(self.tmp), 0)


class Einrichten(unittest.TestCase):

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="einrichten-test-"))
        self.alt = (einrichten.REPO, einrichten.DATEN)
        einrichten.REPO = self.tmp
        einrichten.DATEN = self.tmp / "daten"
        shutil.copytree(SCHEMAS / "v0", einrichten.DATEN)

    def tearDown(self):
        einrichten.REPO, einrichten.DATEN = self.alt
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_sicherung_ohne_git_ist_eine_kopie(self):
        ok, aus = still(einrichten.sicherung)
        self.assertTrue(ok, aus)
        kopien = list(self.tmp.glob("daten-sicherung-*"))
        self.assertEqual(len(kopien), 1)
        self.assertTrue((kopien[0] / "stammdaten" / "person.yaml").exists())

    @unittest.skipUnless(shutil.which("git"), "git fehlt")
    def test_sicherung_mit_git_ist_ein_commit(self):
        d = einrichten.DATEN
        for argumente in (["init", "-q"], ["config", "user.name", "Test"], ["config", "user.email", "test@example.org"],
                          ["add", "-A"], ["commit", "-q", "-m", "Start"]):
            einrichten.befehl("git", *argumente, cwd=d, pruefen=True)
        (d / "stammdaten" / "notiz.md").write_text("ungespeichert\n", encoding="utf-8")
        ok, aus = still(einrichten.sicherung)
        self.assertTrue(ok, aus)
        self.assertIn("git -C daten reset --hard", aus)
        log = einrichten.befehl("git", "log", "--format=%s", cwd=d).stdout
        self.assertEqual(log.splitlines()[0], "Sicherung vor Migration")

    @unittest.skipUnless(shutil.which("git"), "git fehlt")
    def test_daten_anlegen(self):
        shutil.rmtree(einrichten.DATEN)
        ok, aus = still(einrichten.daten_anlegen, "Test Person", "lokal@bewerbungs-werkstatt")
        self.assertTrue(ok, aus)
        d = einrichten.DATEN
        self.assertTrue((d / ".git").exists())
        self.assertEqual(migrationen.lies_version(d), migrationen.SCHEMAVERSION)
        self.assertTrue((d / "stammdaten" / "offen.md").exists())
        self.assertEqual(einrichten.befehl("git", "log", "--format=%s", cwd=d).stdout.strip(), "Daten-Repo angelegt")
        self.assertEqual(einrichten.befehl("git", "config", "user.email", cwd=d).stdout.strip(),
                         "lokal@bewerbungs-werkstatt")
        # erneut aufrufen: nichts wird überschrieben, kein neuer Commit
        (d / "einstellungen.yaml").write_text(
            (d / "einstellungen.yaml").read_text(encoding="utf-8").replace("klassisch", "kopfband"), encoding="utf-8")
        einrichten.befehl("git", "commit", "-qam", "eigenes Template", cwd=d)
        ok, aus = still(einrichten.daten_anlegen)
        self.assertTrue(ok, aus)
        self.assertIn("kopfband", (d / "einstellungen.yaml").read_text(encoding="utf-8"))
        self.assertEqual(einrichten.befehl("git", "log", "--format=%s", cwd=d).stdout.splitlines(),
                         ["eigenes Template", "Daten-Repo angelegt"])

    def test_hinweise_fuer_alle_systeme(self):
        for system in einrichten.HINWEISE.values():
            self.assertEqual(set(system), {"python", "git", "chrome", "venv"})


if __name__ == "__main__":
    unittest.main()

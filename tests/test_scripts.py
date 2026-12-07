"""Tests des scripts (bibliothèque standard uniquement) : python3 -m unittest discover tests"""
import csv
import json
import os
import subprocess
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRS = os.path.join(RACINE, ".claude/skills/mandarin-vocabulaire/scripts/srs.py")
ANKI = os.path.join(RACINE, ".claude/skills/mandarin-flashcards/scripts/export_anki.py")
DATA = os.path.join(RACINE, ".claude/skills/mandarin-vocabulaire/data")


def run(script, *args, ok=True):
    p = subprocess.run([sys.executable, script, *args], capture_output=True, text=True, encoding="utf-8")
    if ok and p.returncode != 0:
        raise AssertionError(p.stderr)
    return p


class Donnees(unittest.TestCase):
    def test_listes(self):
        ids = set()
        for n, attendu in ((1, 150), (2, 147)):
            with open(os.path.join(DATA, "hsk%d.csv" % n), encoding="utf-8") as f:
                lignes = list(csv.DictReader(f))
            self.assertEqual(len(lignes), attendu)
            for l in lignes:
                self.assertTrue(all(l.values()), l)
                self.assertEqual(len(l["tons"].split("-")), len(l["hanzi"]), l)
                ids.add(l["id"])
        self.assertEqual(len(ids), 297)
        with open(os.path.join(DATA, "hsk.json"), encoding="utf-8") as f:
            self.assertEqual(len(json.load(f)), 297)


class Srs(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def srs(self, date, *args, **kw):
        return run(SRS, "--progression", self.d, "--date", date, *args, **kw)

    def etat(self):
        with open(os.path.join(self.d, "srs.json"), encoding="utf-8") as f:
            return json.load(f)["cartes"]

    def test_cycle_sm2(self):
        self.srs("2026-01-01", "apprendre", "hsk1-001", "hsk1-002")
        self.assertIn("hsk1-001", self.srs("2026-01-01", "dus").stdout)
        self.srs("2026-01-01", "noter", "hsk1-001:5", "hsk1-002:1")
        c = self.etat()
        self.assertEqual((c["hsk1-001"]["intervalle"], c["hsk1-001"]["echeance"]), (1, "2026-01-02"))
        self.assertEqual(c["hsk1-002"]["oublis"], 1)
        self.srs("2026-01-02", "noter", "hsk1-001:5")
        self.assertEqual(self.etat()["hsk1-001"]["intervalle"], 6)
        self.srs("2026-01-08", "noter", "hsk1-001:4")
        c = self.etat()["hsk1-001"]
        self.assertEqual(c["intervalle"], round(6 * 2.7))
        self.assertGreaterEqual(c["ef"], 1.3)
        dus = self.srs("2026-01-08", "dus").stdout
        self.assertIn("hsk1-002", dus)
        self.assertNotIn("hsk1-001", dus)
        with open(os.path.join(self.d, "historique.csv"), encoding="utf-8") as f:
            self.assertEqual(len(f.readlines()), 1 + 4)

    def test_nouveaux_ordre_et_json(self):
        out = json.loads(run(SRS, "--progression", self.d, "--json", "nouveaux", "-n", "3").stdout)
        self.assertEqual([m["id"] for m in out], ["hsk1-001", "hsk1-002", "hsk1-003"])

    def test_erreurs(self):
        self.assertNotEqual(self.srs("2026-01-01", "noter", "hsk1-001:7", ok=False).returncode, 0)
        self.assertNotEqual(self.srs("2026-01-01", "noter", "inconnu:3", ok=False).returncode, 0)
        self.assertNotEqual(self.srs("2026-01-01", "apprendre", "inconnu", ok=False).returncode, 0)

    def test_ef_plancher(self):
        for i in range(10):
            self.srs("2026-01-%02d" % (i + 1), "noter", "hsk1-010:0")
        self.assertEqual(self.etat()["hsk1-010"]["ef"], 1.3)


class Anki(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def lire(self, chemin):
        with open(chemin, encoding="utf-8") as f:
            lignes = f.read().splitlines()
        entetes = [l for l in lignes if l.startswith("#")]
        return entetes, list(csv.reader(l for l in lignes if not l.startswith("#")))

    def test_rien_a_exporter(self):
        self.assertEqual(run(ANKI, "--progression", self.d, "-o", self.d + "/x.csv", ok=False).returncode, 1)

    def test_export_appris(self):
        run(SRS, "--progression", self.d, "apprendre", "hsk1-076", "hsk2-001")
        sortie = os.path.join(self.d, "a.csv")
        run(ANKI, "--progression", self.d, "-o", sortie)
        entetes, rangs = self.lire(sortie)
        self.assertIn("#separator:Comma", entetes)
        self.assertIn("#tags column:3", entetes)
        self.assertEqual(len(rangs), 2)
        self.assertIn("朋友", rangs[0][0])
        self.assertIn("péngyou", rangs[0][1])
        self.assertEqual(rangs[0][2], "HSK1 en-apprentissage")

    def test_export_tous_detaille(self):
        sortie = os.path.join(self.d, "b.csv")
        run(ANKI, "--progression", self.d, "-o", sortie, "--tous", "--detaille", "--niveau", "2")
        _, rangs = self.lire(sortie)
        self.assertEqual(len(rangs), 147)
        self.assertEqual({len(r) for r in rangs}, {9})


if __name__ == "__main__":
    unittest.main()

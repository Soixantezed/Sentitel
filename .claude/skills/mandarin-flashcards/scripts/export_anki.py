#!/usr/bin/env python3
"""Exporte les mots appris vers un CSV importable dans Anki (Fichier > Importer).

Aucune dépendance : bibliothèque standard Python 3.8+ uniquement.

Par défaut, exporte les mots introduits dans la révision espacée
(progression/srs.json), avec deux champs prêts pour le type de note
« Basique » ou « Basique (et carte inversée) » d'Anki :
    Recto = 汉字 (en grand)      Verso = pinyin + français + exemple
et une 3e colonne d'étiquettes (HSK1, HSK2, statut).

Exemples :
    python3 export_anki.py                       # mots introduits -> exports/anki-mandarin.csv
    python3 export_anki.py --acquis              # seulement les mots acquis (intervalle ≥ 21 j)
    python3 export_anki.py --tous --niveau 1     # tout le HSK 1, même non étudié
    python3 export_anki.py --detaille            # une colonne par champ (hanzi, pinyin, ...)
    python3 export_anki.py -o ~/Bureau/chinois.csv
"""
import argparse
import csv
import html
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.dirname(os.path.dirname(ICI))
DATA = os.path.join(SKILLS, "mandarin-vocabulaire", "data")
RACINE = os.path.dirname(os.path.dirname(SKILLS))
PROGRESSION_DEFAUT = os.environ.get("MANDARIN_PROGRESSION", os.path.join(RACINE, "progression"))
SORTIE_DEFAUT = os.path.join(RACINE, "exports", "anki-mandarin.csv")


def charger_mots():
    mots = []
    for n in (1, 2):
        with open(os.path.join(DATA, "hsk%d.csv" % n), encoding="utf-8", newline="") as f:
            mots.extend(csv.DictReader(f))
    return mots


def charger_cartes(dossier):
    p = os.path.join(dossier, "srs.json")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f).get("cartes", {})


def statut(carte):
    if carte is None:
        return "non-etudie"
    if carte["repetitions"] == 0:
        return "en-apprentissage"
    return "acquis" if carte["intervalle"] >= 21 else "en-revision"


def verso(m):
    def e(s):
        return html.escape(s, quote=False)

    return (
        '<div style="font-size:1.4em">%s</div>'
        '<div>%s</div>'
        '<div style="color:#888">tons : %s</div><hr>'
        '<div style="font-size:1.2em">%s</div><div>%s</div><div><i>%s</i></div>'
        % (e(m["pinyin"]), e(m["francais"]), e(m["tons"]),
           e(m["exemple"]), e(m["exemple_pinyin"]), e(m["exemple_fr"]))
    )


def main(argv=None):
    p = argparse.ArgumentParser(description="Export des mots appris vers un CSV pour Anki.")
    p.add_argument("-o", "--sortie", default=SORTIE_DEFAUT, help="fichier CSV produit")
    p.add_argument("--progression", default=PROGRESSION_DEFAUT, help="dossier de progression")
    p.add_argument("--niveau", type=int, choices=(1, 2), help="limiter à un niveau HSK")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--tous", action="store_true", help="exporter tous les mots, même non étudiés")
    g.add_argument("--acquis", action="store_true", help="seulement les mots acquis (intervalle ≥ 21 j)")
    p.add_argument("--detaille", action="store_true",
                   help="colonnes séparées : id, hanzi, pinyin, tons, français, exemple…, étiquettes")
    p.add_argument("--paquet", default="Mandarin::HSK", help="nom du paquet Anki (défaut Mandarin::HSK)")
    args = p.parse_args(argv)

    cartes = charger_cartes(os.path.abspath(args.progression))
    choisis = []
    for m in charger_mots():
        if args.niveau and int(m["hsk"]) != args.niveau:
            continue
        c = cartes.get(m["id"])
        if not args.tous and c is None:
            continue
        if args.acquis and statut(c) != "acquis":
            continue
        choisis.append((m, c))

    if not choisis:
        print("Aucun mot à exporter. Étudie d'abord quelques mots (mandarin-vocabulaire) "
              "ou utilise --tous.", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(os.path.abspath(args.sortie)), exist_ok=True)
    with open(args.sortie, "w", encoding="utf-8", newline="") as f:
        # En-têtes reconnus par Anki ≥ 2.1.55 (ignorés comme commentaires sinon).
        f.write("#separator:Comma\n#html:true\n#deck:%s\n" % args.paquet)
        w = csv.writer(f)
        if args.detaille:
            f.write("#columns:ID,Hanzi,Pinyin,Tons,Francais,Exemple,ExemplePinyin,ExempleFr,Tags\n")
            f.write("#tags column:9\n")
            for m, c in choisis:
                w.writerow([m["id"], m["hanzi"], m["pinyin"], m["tons"], m["francais"], m["exemple"],
                            m["exemple_pinyin"], m["exemple_fr"], "HSK%s %s" % (m["hsk"], statut(c))])
        else:
            f.write("#columns:Recto,Verso,Tags\n#tags column:3\n")
            for m, c in choisis:
                recto = '<div style="font-size:3em">%s</div>' % html.escape(m["hanzi"])
                w.writerow([recto, verso(m), "HSK%s %s" % (m["hsk"], statut(c))])

    print("%d mot(s) exporté(s) vers %s" % (len(choisis), os.path.abspath(args.sortie)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

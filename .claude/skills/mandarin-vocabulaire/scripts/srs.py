#!/usr/bin/env python3
"""Révision espacée (algorithme SM-2) des listes HSK 1 et HSK 2.

Aucune dépendance : bibliothèque standard Python 3.8+ uniquement.

Données (lecture seule) : ../data/hsk1.csv, ../data/hsk2.csv
État (versionné)        : <racine du dépôt>/progression/srs.json
Historique (versionné)  : <racine du dépôt>/progression/historique.csv

Exemples :
    python3 srs.py statut
    python3 srs.py nouveaux -n 5            # propose les 5 prochains mots
    python3 srs.py apprendre hsk1-001 hsk1-002
    python3 srs.py dus                      # cartes à réviser aujourd'hui
    python3 srs.py noter hsk1-001:5 hsk1-002:2
    python3 srs.py faibles                  # mots les plus difficiles
    python3 srs.py chercher 朋友
    python3 srs.py mot hsk1-075

Options globales : --date AAAA-MM-JJ (simuler un autre jour),
--progression DOSSIER (autre dossier de progression), --json (sortie JSON).

Notes SM-2 (0 à 5) :
    0 = trou noir, 1 = faux mais reconnu à la correction, 2 = faux mais presque,
    3 = juste avec difficulté, 4 = juste après hésitation, 5 = juste et immédiat.
Une note < 3 remet le mot au début (révision demain) et compte un « oubli ».
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(ICI), "data")
RACINE = os.path.abspath(os.path.join(ICI, "..", "..", "..", ".."))
PROGRESSION_DEFAUT = os.environ.get("MANDARIN_PROGRESSION", os.path.join(RACINE, "progression"))
NIVEAUX = (1, 2)
EF_INITIAL = 2.5
EF_MIN = 1.3
HISTO_MAX = 20


# --------------------------------------------------------------------------- données
def charger_mots():
    mots = {}
    for n in NIVEAUX:
        chemin = os.path.join(DATA, "hsk%d.csv" % n)
        with open(chemin, encoding="utf-8", newline="") as f:
            for ligne in csv.DictReader(f):
                ligne["hsk"] = int(ligne["hsk"])
                mots[ligne["id"]] = ligne
    return mots


def chemin_etat(dossier):
    return os.path.join(dossier, "srs.json")


def etat_vide():
    return {"version": 1, "algorithme": "SM-2", "cartes": {}}


def charger_etat(dossier):
    p = chemin_etat(dossier)
    if not os.path.exists(p):
        return etat_vide()
    with open(p, encoding="utf-8") as f:
        etat = json.load(f)
    etat.setdefault("cartes", {})
    return etat


def ecrire_json_atomique(chemin, donnees):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(chemin), suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, chemin)


def sauver_etat(dossier, etat):
    ecrire_json_atomique(chemin_etat(dossier), etat)


def journaliser(dossier, lignes):
    p = os.path.join(dossier, "historique.csv")
    neuf = not os.path.exists(p)
    with open(p, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if neuf:
            w.writerow(["date", "id", "hanzi", "note", "intervalle_jours", "prochaine"])
        w.writerows(lignes)


# --------------------------------------------------------------------------- SM-2
def nouvelle_carte(jour):
    return {
        "ef": EF_INITIAL,
        "intervalle": 0,
        "repetitions": 0,
        "echeance": jour.isoformat(),
        "introduite": jour.isoformat(),
        "derniere": None,
        "oublis": 0,
        "historique": [],
    }


def appliquer_sm2(carte, note, jour):
    """Met à jour une carte selon SM-2 (Wozniak, 1987)."""
    if not 0 <= note <= 5:
        raise ValueError("la note doit être entre 0 et 5")
    if note < 3:
        carte["repetitions"] = 0
        carte["intervalle"] = 1
        carte["oublis"] += 1
    else:
        carte["repetitions"] += 1
        if carte["repetitions"] == 1:
            carte["intervalle"] = 1
        elif carte["repetitions"] == 2:
            carte["intervalle"] = 6
        else:
            carte["intervalle"] = max(1, round(carte["intervalle"] * carte["ef"]))
    ef = carte["ef"] + (0.1 - (5 - note) * (0.08 + (5 - note) * 0.02))
    carte["ef"] = round(max(EF_MIN, ef), 3)
    carte["derniere"] = jour.isoformat()
    carte["echeance"] = (jour + dt.timedelta(days=carte["intervalle"])).isoformat()
    carte["historique"] = (carte["historique"] + [[jour.isoformat(), note]])[-HISTO_MAX:]
    return carte


def statut_carte(carte):
    if carte["repetitions"] == 0:
        return "en apprentissage"
    if carte["intervalle"] >= 21:
        return "acquis"
    return "en révision"


# --------------------------------------------------------------------------- affichage
def fiche(m, carte=None):
    s = "%s  %s  %s [tons %s] — %s" % (m["id"], m["hanzi"], m["pinyin"], m["tons"], m["francais"])
    if carte:
        s += "  (échéance %s, EF %.2f, %s)" % (carte["echeance"], carte["ef"], statut_carte(carte))
    return s


def sortie(args, objet, texte):
    if args.json:
        print(json.dumps(objet, ensure_ascii=False, indent=1))
    else:
        print(texte)


# --------------------------------------------------------------------------- commandes
def cmd_statut(args, mots, etat, jour):
    cartes = etat["cartes"]
    par_niveau = {}
    for n in NIVEAUX:
        ids = [i for i, m in mots.items() if m["hsk"] == n]
        vus = [i for i in ids if i in cartes]
        par_niveau[n] = {
            "total": len(ids),
            "introduits": len(vus),
            "acquis": sum(1 for i in vus if statut_carte(cartes[i]) == "acquis"),
        }
    dus = [i for i, c in cartes.items() if c["echeance"] <= jour.isoformat()]
    res = {
        "date": jour.isoformat(),
        "dus_aujourdhui": len(dus),
        "introduits": len(cartes),
        "niveaux": par_niveau,
        "revisions_totales": sum(len(c["historique"]) for c in cartes.values()),
    }
    lignes = ["Progression au %s" % jour.isoformat()]
    for n, d in par_niveau.items():
        lignes.append("  HSK %d : %d/%d mots introduits, %d acquis (intervalle ≥ 21 j)"
                      % (n, d["introduits"], d["total"], d["acquis"]))
    lignes.append("  À réviser aujourd'hui : %d" % len(dus))
    if not cartes:
        lignes.append("  Aucun mot encore introduit : commence avec « nouveaux » puis « apprendre ».")
    sortie(args, res, "\n".join(lignes))


def prochains_nouveaux(mots, etat, n, niveau=None):
    res = []
    for i in sorted(mots, key=lambda k: (mots[k]["hsk"], k)):
        if i in etat["cartes"]:
            continue
        if niveau and mots[i]["hsk"] != niveau:
            continue
        # l'ordre (hsk, id) fait passer tout le HSK 1 avant le HSK 2
        res.append(i)
        if len(res) >= n:
            break
    return res


def cmd_nouveaux(args, mots, etat, jour):
    ids = prochains_nouveaux(mots, etat, args.n, args.niveau)
    sortie(args, [mots[i] for i in ids],
           "\n".join(fiche(mots[i]) for i in ids) or "Tous les mots sont déjà introduits.")


def cmd_apprendre(args, mots, etat, jour):
    faits = []
    for i in args.ids:
        if i not in mots:
            sys.exit("Identifiant inconnu : %s" % i)
        if i not in etat["cartes"]:
            etat["cartes"][i] = nouvelle_carte(jour)
            faits.append(i)
    sauver_etat(args.progression, etat)
    sortie(args, faits, "Introduits (%d) : %s" % (len(faits), " ".join(
        "%s %s" % (i, mots[i]["hanzi"]) for i in faits) or "aucun (déjà connus)"))


def cmd_dus(args, mots, etat, jour):
    dus = sorted((c["echeance"], i) for i, c in etat["cartes"].items() if c["echeance"] <= jour.isoformat())
    ids = [i for _, i in dus][: args.limite]
    objet = [dict(mots[i], carte=etat["cartes"][i]) for i in ids]
    texte = "\n".join(fiche(mots[i], etat["cartes"][i]) for i in ids) or "Rien à réviser aujourd'hui."
    if len(dus) > len(ids):
        texte += "\n… et %d autres." % (len(dus) - len(ids))
    sortie(args, objet, texte)


def cmd_noter(args, mots, etat, jour):
    journal, res = [], []
    for paire in args.notes:
        try:
            i, note = paire.rsplit(":", 1)
            note = int(note)
        except ValueError:
            sys.exit("Format attendu ID:NOTE, par ex. hsk1-001:4 (reçu « %s »)" % paire)
        if i not in mots:
            sys.exit("Identifiant inconnu : %s" % i)
        if not 0 <= note <= 5:
            sys.exit("Note hors limites pour %s : %d (0 à 5)" % (i, note))
        carte = etat["cartes"].get(i) or nouvelle_carte(jour)
        appliquer_sm2(carte, note, jour)
        etat["cartes"][i] = carte
        journal.append([jour.isoformat(), i, mots[i]["hanzi"], note, carte["intervalle"], carte["echeance"]])
        res.append({"id": i, "hanzi": mots[i]["hanzi"], "note": note,
                    "prochaine": carte["echeance"], "ef": carte["ef"]})
    sauver_etat(args.progression, etat)
    journaliser(args.progression, journal)
    sortie(args, res, "\n".join("%s %s : note %d → prochaine révision le %s (EF %.2f)"
                                % (r["id"], r["hanzi"], r["note"], r["prochaine"], r["ef"]) for r in res))


def cmd_faibles(args, mots, etat, jour):
    cartes = etat["cartes"]
    ids = sorted((i for i in cartes if cartes[i]["historique"]),
                 key=lambda i: (-cartes[i]["oublis"], cartes[i]["ef"]))[: args.n]
    sortie(args, [dict(mots[i], carte=cartes[i]) for i in ids],
           "\n".join("%s (oublis : %d)" % (fiche(mots[i], cartes[i]), cartes[i]["oublis"]) for i in ids)
           or "Pas encore assez de révisions pour repérer des points faibles.")


def cmd_chercher(args, mots, etat, jour):
    q = args.texte.lower()
    ids = [i for i, m in mots.items()
           if q in m["hanzi"] or q in m["pinyin"].lower() or q in m["francais"].lower() or q == i]
    sortie(args, [mots[i] for i in ids],
           "\n".join(fiche(mots[i], etat["cartes"].get(i)) for i in ids) or "Aucun résultat.")


def cmd_mot(args, mots, etat, jour):
    if args.id not in mots:
        sys.exit("Identifiant inconnu : %s" % args.id)
    m, c = mots[args.id], etat["cartes"].get(args.id)
    texte = "%s\n  exemple : %s\n            %s\n            %s" % (
        fiche(m, c), m["exemple"], m["exemple_pinyin"], m["exemple_fr"])
    sortie(args, dict(m, carte=c), texte)


def main(argv=None):
    p = argparse.ArgumentParser(description="Révision espacée SM-2 du vocabulaire HSK 1-2.")
    p.add_argument("--date", help="date du jour à simuler (AAAA-MM-JJ)")
    p.add_argument("--progression", default=PROGRESSION_DEFAUT, help="dossier de progression")
    p.add_argument("--json", action="store_true", help="sortie JSON")
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("statut", help="résumé de la progression")
    s = sp.add_parser("nouveaux", help="prochains mots à introduire (sans rien modifier)")
    s.add_argument("-n", type=int, default=5)
    s.add_argument("--niveau", type=int, choices=NIVEAUX)
    s = sp.add_parser("apprendre", help="introduire des mots dans la révision")
    s.add_argument("ids", nargs="+")
    s = sp.add_parser("dus", help="cartes à réviser aujourd'hui")
    s.add_argument("--limite", type=int, default=20)
    s = sp.add_parser("noter", help="enregistrer des réponses : ID:NOTE (0-5)")
    s.add_argument("notes", nargs="+")
    s = sp.add_parser("faibles", help="mots les plus souvent oubliés")
    s.add_argument("-n", type=int, default=10)
    s = sp.add_parser("chercher", help="chercher par hanzi, pinyin ou français")
    s.add_argument("texte")
    s = sp.add_parser("mot", help="fiche complète d'un mot")
    s.add_argument("id")
    args = p.parse_args(argv)

    jour = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    args.progression = os.path.abspath(args.progression)
    mots = charger_mots()
    etat = charger_etat(args.progression)
    globals()["cmd_" + args.cmd](args, mots, etat, jour)


if __name__ == "__main__":
    main()

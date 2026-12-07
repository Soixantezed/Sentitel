# Dossier de progression

Ce dossier est **versionné** : il permet de reprendre l'apprentissage là où il s'est arrêté, d'une
session à l'autre et d'une machine à l'autre. Pensez à le committer après chaque séance :

```bash
git add progression && git commit -m "Séance du AAAA-MM-JJ"
```

| Fichier | Contenu | Modifié par |
|---|---|---|
| `profil.md` | niveau, leçon suivante, points acquis / faibles, préférences, journal | Claude (skills mandarin-*) |
| `srs.json` | état de révision espacée SM-2 de chaque mot introduit | uniquement `srs.py` |
| `historique.csv` | une ligne par réponse notée (date, mot, note, prochain passage) | uniquement `srs.py` |
| `plan.md` | objectif et plan hebdomadaire (créé à la demande) | skill study-planner |

Pour repartir de zéro : remettre `srs.json` à `{"cartes": {}, "version": 1, "algorithme": "SM-2"}`,
ne garder que la ligne d'en-tête de `historique.csv` et réinitialiser `profil.md`.

---
name: mandarin-flashcards
description: Exporte les mots chinois appris (ou toute la liste HSK 1-2) vers un fichier CSV importable dans Anki, avec 汉字 au recto et pinyin, traduction française, tons et phrase d'exemple au verso. Utiliser quand l'utilisateur veut des flashcards, un paquet Anki ou un export de son vocabulaire (« exporte mes mots pour Anki », « fais-moi un paquet Anki du HSK 1 », « je veux réviser sur mon téléphone »).
---

# Mandarin — export de flashcards Anki

Script : `scripts/export_anki.py` (Python 3, sans dépendance). Il lit les listes de
`.claude/skills/mandarin-vocabulaire/data/` et la progression `progression/srs.json`.

## Utilisation (depuis la racine du dépôt)
```bash
E=.claude/skills/mandarin-flashcards/scripts/export_anki.py
python3 $E                          # mots introduits dans la révision → exports/anki-mandarin.csv
python3 $E --acquis                 # seulement les mots acquis (intervalle ≥ 21 jours)
python3 $E --tous --niveau 1        # tout le HSK 1, même non étudié
python3 $E --detaille               # une colonne par champ (pour un type de note personnalisé)
python3 $E --paquet "Chinois::HSK1" -o exports/hsk1.csv
```

## Format produit
- En-têtes Anki (≥ 2.1.55) : `#separator:Comma`, `#html:true`, `#deck:…`, `#columns:…`, `#tags column:…`.
- Mode par défaut : 3 colonnes `Recto, Verso, Tags`
  - Recto : 汉字 en grand ;
  - Verso : pinyin, français, tons (ex. `2-5`), puis l'exemple (汉字 / pinyin / français) ;
  - Tags : `HSK1`/`HSK2` + statut (`en-apprentissage`, `en-revision`, `acquis`, `non-etudie`).
- Mode `--detaille` : `ID, Hanzi, Pinyin, Tons, Francais, Exemple, ExemplePinyin, ExempleFr, Tags`.

## Marche à suivre à expliquer à l'utilisateur (en français)
1. Lancer l'export, indiquer le chemin et le nombre de mots exportés.
2. Dans Anki : **Fichier → Importer…** → choisir le CSV. Anki lit les en-têtes : séparateur virgule,
   HTML activé, paquet. Choisir le type de note **« Basique (et carte inversée) »** pour réviser dans
   les deux sens (汉字 → français et français → 汉字), vérifier que Recto → Recto, Verso → Verso,
   colonne 3 → Étiquettes, puis **Importer**.
3. Réimporter plus tard le même fichier met à jour les cartes existantes (même recto) au lieu de les
   dupliquer si l'option « Mettre à jour les notes existantes » est choisie.
4. Le dossier `exports/` est versionné : proposer un commit si l'utilisateur veut le retrouver ailleurs.

Si aucun mot n'est encore introduit, le script s'arrête avec un message : proposer une séance de
vocabulaire (skill `mandarin-vocabulaire`) ou l'option `--tous`.

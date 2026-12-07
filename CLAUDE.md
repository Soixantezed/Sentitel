# Sentitel — apprendre le chinois mandarin avec Claude

Ce dépôt est un espace d'apprentissage du **mandarin** pour un **francophone débutant complet**
(objectif HSK 1, puis HSK 2).

## Règles permanentes pour Claude
- Toujours répondre et expliquer **en français**.
- Le chinois est toujours écrit en **caractères simplifiés + pinyin avec accents + traduction française**
  (ex. 你好！ · Nǐ hǎo! · « Bonjour ! »). Jamais de pinyin sans tons.
- Pour un mot des listes HSK, reprendre le pinyin de `.claude/skills/mandarin-vocabulaire/data/*.csv`
  (vérifié) plutôt que de l'écrire de mémoire. En cas de doute sur un ton ou un caractère, le dire.
- **Au début de chaque séance** : lire `progression/profil.md` et lancer
  `python3 .claude/skills/mandarin-vocabulaire/scripts/srs.py statut`.
- **À la fin de chaque séance** : mettre à jour `progression/profil.md` (leçon suivante, points
  faibles, journal) et enregistrer les révisions avec `srs.py`, puis proposer un commit de `progression/`.
- Ne jamais modifier `progression/srs.json` ni `progression/historique.csv` à la main.

## Les skills (dans `.claude/skills/`)
| Skill | Rôle | À dire par exemple |
|---|---|---|
| `mandarin-prof` | professeur : leçons courtes et progressives (programme L01 → L30) | « fais-moi une leçon », « leçon suivante », « explique-moi les tons », « c'est quoi 了 ? » |
| `mandarin-vocabulaire` | mots HSK 1-2 + révision espacée SM-2 | « révision du jour », « 5 nouveaux mots », « où j'en suis ? », « mes mots difficiles » |
| `mandarin-quiz` | QCM, traductions FR↔ZH, tons, phrases à remettre dans l'ordre | « quiz de 10 mots », « teste-moi sur les tons », « interro HSK 1 » |
| `mandarin-conversation` | jeux de rôle avec correction douce et note de prononciation | « jeu de rôle au restaurant », « simule un vendeur », « je veux demander mon chemin » |
| `mandarin-flashcards` | export CSV pour Anki | « exporte mes mots pour Anki », « paquet Anki de tout le HSK 1 » |
| `pronunciation-coach` | (tiers, MIT, adapté) exercices de prononciation ciblés | « comment on prononce 谢谢 ? », « je rate le 3e ton » |
| `study-planner` | (tiers, MIT, adapté) objectif et plan hebdomadaire dans `progression/plan.md` | « fais-moi un plan pour passer le HSK 1 en juin », « suis-je dans les temps ? » |

## Comment commencer
1. « **Fais-moi une leçon** » → leçon L01 (pinyin et tons).
2. Chaque jour : « **révision du jour** » (5-10 min), puis une leçon ou un quiz.
3. De temps en temps : « **jeu de rôle : se présenter** », « **quiz de 10 mots** ».
4. Après la séance : `git add progression && git commit -m "Séance du …"` pour retrouver son avancée.

## Commandes utiles (depuis la racine)
```bash
python3 .claude/skills/mandarin-vocabulaire/scripts/srs.py statut       # où j'en suis
python3 .claude/skills/mandarin-vocabulaire/scripts/srs.py dus          # à réviser aujourd'hui
python3 .claude/skills/mandarin-flashcards/scripts/export_anki.py       # → exports/anki-mandarin.csv
python3 -m unittest discover tests                                       # tests des scripts
```

## Organisation
- `.claude/skills/` — les skills (chacun avec son `SKILL.md`) ; sources et licences dans
  `mandarin-vocabulaire/SOURCES.md`, `pronunciation-coach/SOURCE.md`, `study-planner/SOURCE.md`.
- `progression/` — progression personnelle versionnée (voir `progression/README.md`).
- `exports/` — fichiers produits pour Anki.
- `tests/` — tests des scripts Python (bibliothèque standard uniquement).

---
name: mandarin-vocabulaire
description: Vocabulaire HSK 1 (150 mots) puis HSK 2 (147 mots) avec révision espacée SM-2 et suivi dans progression/. Utiliser quand l'utilisateur veut apprendre ou réviser des mots chinois (« révision du jour », « apprends-moi 5 nouveaux mots », « quels mots dois-je revoir ? », « où j'en suis en vocabulaire ? », « mes mots difficiles »), cherche un mot de la liste HSK (« comment on dit "ami" ? »), ou quand un autre skill mandarin doit introduire des mots ou enregistrer des résultats de révision.
---

# Mandarin — vocabulaire et révision espacée

Explications en français. Chaque mot est toujours montré : **汉字 · pinyin · « français »**, puis
l'exemple (汉字 / pinyin / français). Ne réécris pas le pinyin de mémoire : prends-le dans les données.

## Données (lecture seule)
- `data/hsk1.csv`, `data/hsk2.csv`, `data/hsk.json` — colonnes
  `id, hsk, hanzi, pinyin, tons, francais, exemple, exemple_pinyin, exemple_fr`.
  `tons` = tons de dictionnaire par syllabe (5 = ton neutre), ex. `péngyou` → `2-5`.
- Liste de mots : ancien HSK 2.0 (niveaux 1 et 2) ; pinyin vérifié mot par mot contre CC-CEDICT.
  Traductions et exemples rédigés pour ce projet. Détails : `SOURCES.md`.

## Script `scripts/srs.py` (Python 3, sans dépendance)
Toujours lancé depuis la racine du dépôt :
```bash
S=.claude/skills/mandarin-vocabulaire/scripts/srs.py
python3 $S statut                     # résumé : introduits, acquis, dus aujourd'hui
python3 $S dus --limite 20            # cartes à réviser aujourd'hui
python3 $S nouveaux -n 5              # 5 prochains mots (ne modifie rien)
python3 $S apprendre hsk1-001 hsk1-002
python3 $S noter hsk1-001:5 hsk1-002:2
python3 $S faibles -n 10              # mots les plus oubliés
python3 $S chercher 朋友              # ou : chercher ami / chercher peng
python3 $S mot hsk1-076               # fiche complète avec exemple
```
Ajouter `--json` pour une sortie machine, `--date AAAA-MM-JJ` pour simuler un jour.
L'état est dans `progression/srs.json` et chaque réponse est ajoutée à `progression/historique.csv`.
Ne modifie jamais ces fichiers à la main : passe par le script.

## Barème SM-2 (0-5) — à appliquer honnêtement
| Note | Quand |
|---|---|
| 5 | réponse juste, immédiate, ton(s) corrects |
| 4 | juste après une hésitation |
| 3 | juste mais difficile, ou sens juste avec une petite erreur de ton |
| 2 | faux, mais presque (bon caractère, mauvais sens proche ; tons faux sur plusieurs syllabes) |
| 1 | faux ; reconnu à la correction |
| 0 | aucune idée |

Une note < 3 ramène le mot à demain. Intervalles typiques : 1 j → 6 j → ~15 j → ~40 j. Un mot est
« acquis » quand son intervalle atteint 21 jours.

## « Révision du jour »
1. `srs.py statut` puis `srs.py dus --limite 20 --json`.
2. Pour chaque carte, **une à la fois**, alterne les sens :
   - 汉字 → l'utilisateur donne pinyin (avec tons) + sens ;
   - français → l'utilisateur donne le mot chinois (pinyin ou caractères).
   N'affiche pas la réponse avant qu'il ait répondu.
3. Corrige brièvement (réponse attendue, ton(s), astuce mnémotechnique ou clé du caractère si utile),
   donne la note et explique-la en une demi-phrase.
4. Enregistre par lots de 5 maximum : `srs.py noter id:note ...` (ne perds pas de résultats si la séance
   s'arrête). Les mots ratés reviennent une fois en fin de séance (sans nouvelle note).
5. S'il reste du temps et peu de révisions (< 10), propose 3 à 5 nouveaux mots.
6. Termine par un bilan (nombre revu, réussite, mots à surveiller) et mets à jour les « Points faibles »
   de `progression/profil.md` si un mot échoue de façon répétée (`srs.py faibles`).

## « Nouveaux mots »
1. `srs.py nouveaux -n 5` (5 par défaut ; 8 maximum par jour pour un débutant).
2. Présente chaque mot : 汉字 · pinyin · « français » · tons expliqués · clé/composants · exemple.
   Regroupe par thème quand c'est possible et relie aux mots déjà connus.
3. Mini-vérification immédiate (français → chinois) puis `srs.py apprendre <ids>` et `srs.py noter`
   avec le résultat de cette première vérification.

## Règles
- Tout le HSK 1 passe avant le HSK 2 (le script les propose dans cet ordre).
- Un mot hors des listes ne va pas dans le SRS : note-le dans `progression/profil.md` (« Mots hors liste »).
- Après la séance, propose de committer `progression/` pour retrouver l'avancée la prochaine fois.

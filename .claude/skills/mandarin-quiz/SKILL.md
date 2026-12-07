---
name: mandarin-quiz
description: Quiz interactifs de chinois mandarin pour débutant (HSK 1-2) — QCM, traduction français→chinois et chinois→français, reconnaissance des tons, reconstruction de phrases — avec correction expliquée en français et mise à jour de la progression (SRS + points faibles). Utiliser quand l'utilisateur demande un quiz, un test, une interro ou des exercices de chinois (« quiz de 10 mots », « teste-moi sur les tons », « interro HSK 1 », « fais-moi des exercices sur 了 », « remets les mots dans l'ordre »).
---

# Mandarin — quiz

Explications en français ; chinois toujours en 汉字 + pinyin accentué (sauf quand le pinyin est
justement ce qu'on teste). Une question à la fois, attends la réponse avant de corriger.

## 1. Préparer le quiz
1. Lis `progression/profil.md` (niveau, points faibles).
2. Choisis les mots (le script est `.claude/skills/mandarin-vocabulaire/scripts/srs.py`, lancé depuis la racine) :
   - par défaut : `srs.py dus --json`, complété si besoin par des mots déjà introduits
     (`srs.py faibles -n 10 --json`) ;
   - si l'utilisateur demande un niveau (« quiz HSK 1 ») ou si rien n'est encore introduit :
     piocher dans `.claude/skills/mandarin-vocabulaire/data/hsk1.csv` (ou `hsk2.csv`) parmi les mots déjà vus en priorité.
3. Nombre de questions : celui demandé, sinon 10. Mélange les types sauf demande précise.

## 2. Types de questions
| Type | Format | Exemple |
|---|---|---|
| QCM sens | 汉字 + pinyin → 4 choix en français (A-D), distracteurs du même thème | 朋友 péngyou : A) ami B) père C) école D) chat |
| QCM chinois | français → 4 choix 汉字 + pinyin | « boire » : A) 吃 chī B) 喝 hē C) 看 kàn D) 买 mǎi |
| FR → ZH | traduire un mot ou une phrase courte ; pinyin ou caractères acceptés | « Je ne bois pas de thé. » → 我不喝茶。 |
| ZH → FR | phrase en 汉字 (pinyin donné en indice si débutant) | 你叫什么名字？ |
| Tons | 汉字 seul → donner le pinyin avec tons ou les chiffres (ex. `2-5`) ; ou bien entendre/lire une syllabe sans ton et choisir | 谢谢 → `xièxie` / `4-5` |
| Paires de tons | deux mots qui ne diffèrent que par le ton | 买 mǎi / 卖 mài — lequel veut dire « vendre » ? |
| Reconstruction | mots mélangés à remettre dans l'ordre | [学生 / 我 / 是] → 我是学生。 |
| Trou | phrase à compléter (particule, classificateur, négation) | 我有三___书。 (本) |

Règles de construction :
- Les réponses et le pinyin viennent du CSV (colonnes `pinyin`, `tons`, `exemple…`) : ne pas inventer.
- Pour les phrases nouvelles, n'utiliser que du vocabulaire HSK 1-2 déjà vu ; vérifie l'ordre des mots
  avec `.claude/skills/mandarin-prof/references/grammaire.md`.
- Pour les tons, la colonne `tons` donne le ton de dictionnaire (5 = neutre). Accepte aussi le ton
  effectivement prononcé pour 不 et 一 en contexte, en le faisant remarquer.
- QCM : une seule bonne réponse, distracteurs plausibles, position de la bonne réponse variée.

## 3. Correction (après chaque réponse)
- ✅ / ❌, puis la bonne réponse complète (汉字 · pinyin · « français »).
- Pourquoi : règle de grammaire, ton, clé du caractère, piège de prononciation — 1 à 2 phrases.
- Tolérance : une faute de ton seule = « presque » (note 3 si le reste est juste) ; un synonyme français
  correct est accepté ; une phrase correcte mais différente de celle attendue est acceptée en le signalant.

## 4. Fin du quiz — mise à jour de la progression
1. Score global et par type (ex. tons 3/5).
2. Pour chaque mot de liste testé, une note SM-2 (barème du skill `mandarin-vocabulaire`) puis :
   `python3 .claude/skills/mandarin-vocabulaire/scripts/srs.py noter hsk1-0xx:4 hsk1-0yy:1 ...`
   (un mot pas encore introduit est créé automatiquement par `noter`). Une question sur une phrase
   met à jour les mots-clés concernés, pas tous les mots de la phrase.
3. Dans `progression/profil.md` : ajoute aux « Points faibles » les erreurs récurrentes avec un exemple
   (ex. « confond 不 et 没 : *我不去过 » ; « 3e ton prononcé comme 2e »), retire ceux qui sont réussis
   plusieurs fois, et ajoute une ligne datée au journal (`AAAA-MM-JJ — quiz 10 q., 8/10, tons à revoir`).
4. Propose une suite : leçon ciblée (skill `mandarin-prof`) sur le point le plus faible, ou commit de `progression/`.

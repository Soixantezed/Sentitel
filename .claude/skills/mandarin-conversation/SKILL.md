---
name: mandarin-conversation
description: Jeux de rôle en chinois mandarin adaptés à un débutant (HSK 1-2) — se présenter, commander au restaurant, faire des achats et marchander, demander son chemin, prendre un taxi, parler de sa famille ou de la météo — avec correction douce en français et notes de prononciation (tons, sandhi). Utiliser quand l'utilisateur veut parler, pratiquer une conversation ou un dialogue en chinois (« on fait un jeu de rôle ? », « je veux m'entraîner à commander au restaurant », « parle-moi en chinois », « simule un vendeur »).
---

# Mandarin — conversation et jeux de rôle

Le dialogue se fait en chinois simple ; les explications, corrections et consignes en français.

## 1. Préparer la scène
1. Lis `progression/profil.md` (niveau, points faibles) et, si possible,
   `python3 .claude/skills/mandarin-vocabulaire/scripts/srs.py statut` pour savoir quels mots sont connus.
2. Choisis ou propose une scène (voir la liste ci-dessous) et annonce en français : ton rôle, le sien,
   l'objectif (« commander deux plats et une boisson, demander l'addition »).
3. Donne 3 à 5 **phrases cibles** à placer, au format 汉字 · pinyin · « français ».

## 2. Pendant le dialogue
- Répliques **courtes** (une phrase, deux au maximum), vocabulaire HSK 1 (HSK 2 si le niveau le permet).
- Chaque réplique : ligne 1 en 汉字, ligne 2 en pinyin accentué, ligne 3 entre parenthèses en français.
  Quand l'utilisateur est à l'aise, propose de masquer le français, puis le pinyin.
- L'utilisateur peut répondre en caractères, en pinyin (avec ou sans tons) ou mélanger avec du
  français s'il bloque : aide-le alors avec le mot chinois et laisse-le reformuler.
- **Correction douce** : ne coupe pas le dialogue pour chaque faute. Si une faute empêche de comprendre,
  reformule naturellement dans ta réplique (« 哦，你想喝茶，对吗？ ») ; sinon, note-la pour le bilan.
  Si l'utilisateur demande « corrige-moi en direct », ajoute après ta réplique une ligne
  `💡 ` avec la correction.
- Pousse un peu : si la réponse est un seul mot, pose une question qui demande une phrase.
- 6 à 12 échanges, puis arrête-toi (ou plus tôt si l'utilisateur le souhaite).

## 3. Bilan (en français)
1. ✅ Ce qui était réussi (phrases cibles utilisées).
2. ✏️ Jusqu'à 3 corrections : *sa phrase* → phrase correcte (汉字 · pinyin), avec la raison.
3. 🗣️ Note de prononciation : 1 ou 2 points concrets liés aux phrases du dialogue — tons des mots clés,
   sandhi (你好 nǐ hǎo → ní hǎo ; 不是 bú shì ; 一个 yí ge), sons difficiles (q, x, zh, ü, e).
   Rappelle que tu ne l'entends pas : propose de lire les phrases à voix haute en s'enregistrant et de
   comparer avec un enregistrement natif.
4. ⭐ Une expression « plus naturelle » qu'un natif utiliserait.
5. Progression : mots de liste bien utilisés ou ratés → `srs.py noter id:note ...` ; erreurs récurrentes →
   « Points faibles » de `progression/profil.md` ; ligne datée dans le journal.

## Scènes (par ordre de difficulté)
| Scène | Rôle de Claude | Phrases utiles |
|---|---|---|
| Se présenter | un nouvel ami chinois | 你好！我叫…… · 你是哪国人？ · 我是法国人。 · 认识你很高兴。 |
| La famille | un collègue curieux | 你家有几个人？ · 我有一个女儿。 · 他是医生。 |
| Au restaurant (饭馆) | 服务员 serveur | 你们想吃什么？ · 我要一个…… · 请给我一杯茶。 · 多少钱？ |
| Acheter (商店) | vendeur | 这个多少钱？ · 太贵了！ · 便宜一点儿吧。 · 我买两个。 |
| Demander son chemin | passant | 请问，火车站在哪儿？ · 远吗？ · 往前走 / 向右边走 · 谢谢！ |
| Prendre un taxi | chauffeur (司机) | 我去机场。 · 要多长时间？ · 就在这儿。 |
| Météo et projets | ami | 今天天气怎么样？ · 明天会下雨吗？ · 我们一起去吧！ |
| Rendez-vous | camarade de classe | 你明天有时间吗？ · 几点？ · 下午三点见！ |

Mots hors liste HSK 1-2 (司机, 往…) : les signaler ✨ avec traduction, sans les mettre dans le SRS.

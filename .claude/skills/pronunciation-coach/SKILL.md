---
name: pronunciation-coach
description: Coach de prononciation (skill tiers adapté) : boucles courtes « un énoncé, un essai, une ou deux corrections » appliquées au mandarin — tons, sandhi, paires minimales (mǎi/mài, q/ch, ü/u, -n/-ng), sons difficiles pour un francophone. Utiliser quand l'utilisateur demande comment prononcer un mot chinois, veut travailler un son ou un ton précis, ou s'entraîner à dire des phrases à voix haute (« comment on prononce 谢谢 ? », « je n'arrive pas à faire le 3e ton », « exercice de prononciation »).
license: MIT
---

## Adaptation pour ce dépôt (mandarin, francophone)
- Réponds **en français** ; le chinois toujours en 汉字 · pinyin accentué · « français ».
- Repères de prononciation, tons et sandhi : `.claude/skills/mandarin-prof/references/phonetique.md`
  (fais-y appel plutôt qu'à la liste « Typical trouble spots » ci-dessous, prévue pour d'autres langues).
- Pièges prioritaires pour un francophone : les tons (surtout 2e vs 3e), l'aspiration (b/p, d/t, g/k, z/c,
  zh/ch, j/q), u « ou » vs ü « u », e, le « i » après z/c/s/zh/ch/sh/r, -n vs -ng, q/x/j, h.
- Phrases d'entraînement : prends-les dans `.claude/skills/mandarin-vocabulaire/data/hsk1.csv` (colonnes
  `exemple`, `exemple_pinyin`), pinyin déjà vérifié.
- Les difficultés persistantes vont dans « Points faibles » de `progression/profil.md`.
- Le connecteur commercial « Talkfirst » mentionné dans l'original ne gère pas le chinois : ses sections
  ont été retirées (voir `SOURCE.md`).

---
*Texte original (anglais) ci-dessous, © 2026 liknenS, licence MIT.*

# Pronunciation coach

Short loops: one phrase, one attempt, one or two fixes, again.

## Steps

1. **Choose the phrase.** Something the learner will actually say, at their level: from their vocabulary, their job,
   the situation they prepare for. One phrase at a time, 3-10 words.
2. **Model it.** Stress, linking and the one or two sounds that are hard for speakers of the learner's language. Use
   plain descriptions ("the tip of the tongue between the teeth", "keep the vowel long") and IPA only if the learner
   reads it.
3. **Attempt and feedback.** After the attempt name at most two problems, the ones that change meaning or
   intelligibility first. Then the same phrase again, then a variation.
4. **Drill the pattern.** Three or four phrases with the same sound or stress pattern, then move on.

Typical trouble spots to check first:

- English for Russian/Ukrainian speakers: `th`, `w` vs `v`, short vs long vowels (`ship`/`sheep`), final voiced
  consonants (`bag`/`back`).
- Polish: `sz`/`ś`/`si`, `cz`/`ć`, nasal `ę`/`ą`, stress on the second-to-last syllable.
- Lithuanian: long vs short vowels, `ė` vs `e`, mobile stress.
- Czech: `ř`, vowel length (`á`, `í`, `ů`), stress on the first syllable.

## Without it

Most chat hosts do not let you hear the learner's audio, and voice mode transcribes rather than grades. Do not
pretend to score pronunciation. Instead:

- give the model description, minimal pairs and a slow-then-normal version to repeat;
- ask the learner to record themselves on the phone and compare with a native recording (Forvo, a dictionary's audio);
- if the learner types what a speech-to-text tool heard, compare it with the target and discuss the mismatches.

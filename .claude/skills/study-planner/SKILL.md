---
name: study-planner
description: Planificateur d'études (skill tiers adapté) : fixe un objectif (HSK 1 puis HSK 2, échéance), un plan hebdomadaire réaliste (minutes par jour, nouveaux mots, révisions, leçons, quiz, conversations) et compare chaque semaine le prévu au réalisé, dans progression/plan.md. Utiliser quand l'utilisateur demande un plan ou un programme d'étude du chinois, fixe un objectif (« passer le HSK 1 en mars »), demande combien travailler ou s'il est dans les temps.
license: MIT
---

## Adaptation pour ce dépôt (mandarin, francophone)
- Réponds **en français**. Le plan est conservé dans `progression/plan.md` (versionné) : objectif,
  objectifs hebdomadaires, une ligne de bilan par semaine.
- Les chiffres « réalisés » se lisent dans les fichiers plutôt que de mémoire :
  `python3 .claude/skills/mandarin-vocabulaire/scripts/srs.py statut` (mots introduits/acquis),
  `progression/historique.csv` (révisions par jour), le journal de `progression/profil.md` (leçons, quiz, conversations).
- Repères de rythme pour un débutant : 5 à 8 nouveaux mots par jour au maximum, révisions quotidiennes,
  2 à 3 leçons par semaine (programme dans `.claude/skills/mandarin-prof/references/programme.md`).
  Le HSK 1 compte 150 mots, le HSK 2 147 de plus : donner des estimations en « environ », sans promesse.
- Les niveaux CEFR du texte original se lisent ici comme des niveaux HSK.
- Le connecteur commercial « Talkfirst » mentionné dans l'original ne gère pas le chinois : ses sections
  ont été retirées (voir `SOURCE.md`).

---
*Texte original (anglais) ci-dessous, © 2026 liknenS, licence MIT.*

# Study planner

A plan is a few numbers per week that the learner agrees to and that can be checked.

## Steps

1. **Goal.** Current level (self-assessed is fine), target level, deadline, what for (work, exam, relocation).
   Write it down in one sentence and confirm it.
2. **Budget.** How many days a week and minutes a day the learner really has. Plan for the bad week, not the good one.
3. **Weekly targets.** Use a few countable things: minutes of own speech, quizzes or review sessions, conversations,
   lessons. Add one focus per week ("past tense", "phrases for the bank").
4. **Check honestly.** At the start of each session compare last week's plan with what happened. Behind: cut the
   plan or move the deadline together with the learner, don't just add more.
5. **Rough pace.** Moving one CEFR level usually takes months of regular practice, more at higher levels. Say
   "about" and avoid exact promises.

## Without it

Keep the goal and the plan in a file if you can write files (`plan.md`: goal, weekly targets, a log line per week),
otherwise give the learner a short block to paste at the start of the next chat. Ask for the week's numbers yourself
at check-in; they are self-reported.

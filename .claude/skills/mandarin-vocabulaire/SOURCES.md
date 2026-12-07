# Sources des listes de vocabulaire

| Élément | Source | Licence |
|---|---|---|
| Liste des mots HSK 1 (150) et HSK 2 (147), ancien HSK 2.0 | [drkameleon/complete-hsk-vocabulary](https://github.com/drkameleon/complete-hsk-vocabulary), fichiers `wordlists/exclusive/old/1.json` et `2.json` (commit `7ac65bf`), eux-mêmes issus de [clem109/hsk-vocabulary](https://github.com/clem109/hsk-vocabulary) | MIT — voir `data/LICENSE-complete-hsk-vocabulary.txt` |
| Contrôle du pinyin et des tons | lectures CC-CEDICT incluses dans le même jeu de données ([MDBG / CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict)) | CC BY-SA 4.0 (utilisé pour la vérification, aucun texte de définition copié) |
| Contrôle croisé du pinyin des phrases d'exemple | [pypinyin](https://github.com/mozillazg/python-pinyin) 0.55 (outil, non inclus) | MIT |
| Traductions françaises, phrases d'exemple, colonne `tons` | rédigées pour ce dépôt | même licence que le dépôt |

## Méthode de vérification
1. Les 297 mots du CSV correspondent exactement aux 297 entrées de la source (aucun manquant, aucun ajout).
2. Chaque pinyin du CSV a été découpé en syllabes et comparé aux lectures CC-CEDICT du mot.
   Écarts restants, tous volontaires :
   - 小姐 `xiǎojiě` : graphie de la liste officielle HSK (CC-CEDICT donne `xiǎojie`) ;
   - 一起 `yìqǐ` : graphie HSK avec le changement de ton de 一 (CC-CEDICT : `yīqǐ`).
3. Le pinyin de chaque phrase d'exemple a été comparé à pypinyin ; les seules différences sont les
   tons neutres (CC-CEDICT/manuels), les changements de 不/一 notés comme dans les manuels HSK,
   l'erhua (哪儿 nǎr) et des erreurs connues de pypinyin (长 cháng, 谁 shéi).

Remarque : la liste HSK 2 de la source compte 147 mots (et non 150) ; elle n'a pas été complétée pour
rester fidèle à la source.

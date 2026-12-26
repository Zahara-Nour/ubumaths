Dans la nuit du 14 au 15 avril 1912, le paquebot Titanic a fait naufrage. D'après les rapports d'enquête, $2\,201$ personnes étaient à bord. Les sources diffèrent de quelques unités.

On croise deux caractères : la **catégorie** (1re classe, 2e classe, 3e classe, équipage) et le **sort** (rescapé, mort). Les données sont réelles, sauf dans la question 6. Dans tout l'exercice, arrondir les pourcentages à ~0.1~ %.

1. Le tableau croisé des effectifs est incomplet.

   | | Rescapés | Morts | Total |
   | --- | --- | --- | --- |
   | 1re classe | | | $325$ |
   | 2e classe | $118$ | | $285$ |
   | 3e classe | | $528$ | $706$ |
   | Équipage | | | |
   | Total | $711$ | | $2\,201$ |

   a. On sait aussi que ~62.5~ % des personnes de 1re classe ont survécu (valeur arrondie à ~0.1~ %). Trouver le nombre de rescapés de 1re classe. Vérifier qu'un seul nombre entier convient.
   b. Recopier et compléter le tableau.
2. Dans quel sens lire le tableau ?
   a. Calculer la fréquence marginale des rescapés, c'est-à-dire leur fréquence parmi toutes les personnes à bord. Calculer ensuite la fréquence des rescapés parmi les personnes de chaque catégorie.
   b. Une personne écrit : « ~28.6~ % des personnes de 1re classe ont survécu. » De quel calcul vient ce nombre ? Corriger la phrase, puis calculer la même proportion pour les trois autres catégories.
   c. Une autre personne écrit : « L'équipage est la catégorie qui compte le plus de rescapés, donc c'est la mieux sauvée. » Qu'est-ce qui est vrai, et qu'est-ce qui est faux ?
3. « Les femmes et les enfants d'abord » : les données vont-elles dans ce sens ? Ici, « femmes » désigne toutes les personnes de sexe féminin et « hommes » toutes celles de sexe masculin, enfants compris.
   a. Il y avait ~470~ femmes à bord, et ~344~ ont survécu. Calculer la fréquence des rescapés parmi les femmes, puis parmi les hommes.
   b. Calculer la part des femmes parmi les personnes à bord, puis parmi les rescapés.
   c. Il y avait ~109~ enfants, filles et garçons, et ~57~ ont survécu. Comparer la fréquence des rescapés parmi les enfants et parmi les adultes.
   d. D'après ces rapports, les ~30~ enfants de 1re et de 2e classe ont tous survécu. Tous les autres enfants voyageaient en 3e classe. Calculer la fréquence des rescapés parmi les enfants de 3e classe. Que penser de la phrase de départ ?
4. Croiser trois caractères : la catégorie, le sexe et le sort. Voici les effectifs des femmes.

   | Femmes | Rescapées | Total |
   | --- | --- | --- |
   | 1re classe | $141$ | $145$ |
   | 2e classe | $93$ | $106$ |
   | 3e classe | $90$ | $196$ |
   | Équipage | $20$ | $23$ |

   a. À l'aide de la question 1, faire le même tableau pour les hommes.
   b. Pour chaque catégorie, calculer la fréquence des rescapés parmi les femmes, puis parmi les hommes.
   c. Le sexe suffit-il à expliquer les différences entre les catégories ?
5. Une surprise.
   a. Comparer la 3e classe et l'équipage. Où la fréquence des rescapés est-elle la plus grande : parmi toutes les personnes de la catégorie ? parmi les femmes ? parmi les hommes ?
   b. Calculer la part des femmes dans la 3e classe, puis dans l'équipage. Expliquer la surprise.
6. Compter avec un programme. Voici un petit fichier **inventé** de ~12~ personnes, écrit dans deux listes.

   ```python
   classe = [1, 3, 3, 2, 1, 3,
             2, 3, 1, 2, 3, 3]
   survie = ["oui", "non", "non", "non",
             "oui", "oui", "oui", "non",
             "non", "non", "non", "oui"]

   def effectif(c, s):
       n = 0
       for i in range(12):
           if classe[i] == ...... and ......:
               n = n + 1
       return n

   def frequence(c):
       oui = effectif(c, "oui")
       non = effectif(c, "non")
       return ......
   ```

   `classe[i]` est la valeur de rang `i` de la liste `classe`, et on compte les rangs à partir de ~0~. Ainsi, `classe[0]` vaut ~1~, `classe[1]` vaut ~3~ et `survie[1]` vaut `"non"` : la personne de rang ~1~ voyageait en 3e classe et n'a pas survécu.

   a. La fonction `effectif(c, s)` doit compter les personnes de la classe `c` dont la survie est `s`. Compléter ses pointillés.
   b. Donner le tableau croisé de ce fichier, avec ses totaux.
   c. La fonction `frequence(c)` doit renvoyer la fréquence des rescapés parmi les personnes de la classe `c`. Compléter la dernière ligne. Que valent `frequence(1)`, `frequence(2)` et `frequence(3)` ?
   d. On remplace `and` par `or`. Quelles personnes `effectif(1, "oui")` compte-t-elle alors ? Combien y en a-t-il ?

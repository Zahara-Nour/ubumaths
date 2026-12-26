Dans la nuit du 14 au 15 avril 1912, le paquebot Titanic a fait naufrage. D'après les rapports d'enquête, $2\,201$ personnes étaient à bord. Les sources diffèrent de quelques unités.

On croise deux caractères : la **catégorie** (1re classe, 2e classe, 3e classe, équipage) et le **sort** (rescapé, mort). Les données sont réelles, sauf dans la question 4. Dans tout l'exercice, arrondir les pourcentages à ~0.1~ %.

1. Recopier et compléter le tableau croisé des effectifs. On sait aussi que ~62.5~ % des personnes de 1re classe ont survécu (valeur arrondie à ~0.1~ %).

   | | Rescapés | Morts | Total |
   | --- | --- | --- | --- |
   | 1re classe | | | $325$ |
   | 2e classe | $118$ | | $285$ |
   | 3e classe | | $528$ | $706$ |
   | Équipage | | | |
   | Total | $711$ | | $2\,201$ |

2. Chacune de ces deux phrases contient une erreur. L'expliquer en calculant les fréquences utiles pour les quatre catégories, puis corriger la phrase.
   a. « ~28.6~ % des personnes de 1re classe ont survécu. »
   b. « L'équipage est la catégorie qui compte le plus de rescapés, donc c'est la mieux sauvée. »
3. On ajoute un troisième caractère, le sexe. Voici les effectifs des femmes, enfants compris.

   | Femmes | Rescapées | Total |
   | --- | --- | --- |
   | 1re classe | $141$ | $145$ |
   | 2e classe | $93$ | $106$ |
   | 3e classe | $90$ | $196$ |
   | Équipage | $20$ | $23$ |

   a. Calculer la fréquence des rescapés parmi toutes les femmes, puis parmi tous les hommes. Faire ensuite ces deux calculs dans chaque catégorie. Le sexe suffit-il à expliquer les différences entre les catégories ?
   b. Comparer la 3e classe et l'équipage : au total, puis parmi les femmes, puis parmi les hommes. Qu'y a-t-il de surprenant ? L'expliquer par un calcul.
4. Compter avec un programme. Voici un petit fichier **inventé** de ~12~ personnes, écrit dans deux listes.

   ```python
   classe = [1, 3, 3, 2, 1, 3,
             2, 3, 1, 2, 3, 3]
   survie = ["oui", "non", "non", "non",
             "oui", "oui", "oui", "non",
             "non", "non", "non", "oui"]
   ```

   `classe[i]` est la valeur de rang `i` de la liste `classe`, et on compte les rangs à partir de ~0~, donc jusqu'à ~11~. Ainsi, `classe[1]` vaut ~3~ et `survie[1]` vaut `"non"` : la personne de rang ~1~ voyageait en 3e classe et n'a pas survécu.

   a. Écrire une fonction `effectif(c, s)` qui renvoie le nombre de personnes de la classe `c` dont la survie est `s`. En déduire une fonction `frequence(c)` qui renvoie la fréquence des rescapés parmi les personnes de la classe `c`.
   b. Donner le tableau croisé de ce fichier et les trois fréquences. Combien de personnes sont en 1re classe **ou** rescapées ?

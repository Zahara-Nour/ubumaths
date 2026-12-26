Un glacier propose ~5~ parfums. Une coupe contient ~3~ boules. On peut prendre plusieurs fois le même parfum, et l'ordre des boules ne compte pas. Un élève compte les coupes : « Il y a $5^3$ façons de choisir trois boules dans l'ordre. L'ordre ne compte pas, donc je divise par $3!$. » On va corriger son erreur et compter, plus généralement, les **combinaisons avec répétition**.

**L'outil : les étoiles et les barres.** On passe devant les bacs dans l'ordre, du parfum ~1~ au parfum ~5~. On écrit la lettre E (une étoile) pour chaque boule prise, et la lettre B (une barre) chaque fois que l'on passe au bac suivant. *Exemple.* Le mot EEBBEBB contient ~3~ étoiles et ~4~ barres : deux boules du parfum ~1~, aucune du parfum ~2~, une du parfum ~3~, aucune des parfums ~4~ et ~5~.

1. **Compter les coupes.** Montrer que le résultat de l'élève est impossible, et expliquer son erreur. À l'aide des étoiles et des barres, déterminer le nombre de coupes. Démontrer ensuite que, pour tous entiers $n\geqslant1$ et $k\geqslant1$, le nombre de façons de choisir ~k~ objets parmi ~n~ sortes, avec répétition et sans ordre, est :

   $$\dbinom{n+k-1}{k}$$

2. **Partager des bonbons.** De combien de façons peut-on distribuer ~10~ bonbons identiques à ~4~ enfants ? Et si chaque enfant doit en recevoir au moins un ?
3. **Lancer trois dés.** On lance trois dés équilibrés identiques et on note les trois nombres obtenus, sans tenir compte de l'ordre. Combien y a-t-il de résultats possibles ? Un élève en déduit la probabilité d'obtenir un ~1~, un ~2~ et un ~3~ en divisant ~1~ par ce nombre. Expliquer son erreur et calculer la bonne probabilité. La comparer à la probabilité d'obtenir trois ~1~.

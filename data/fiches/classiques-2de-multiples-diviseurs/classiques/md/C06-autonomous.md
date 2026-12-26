Dans l'Égypte antique, les scribes multipliaient deux entiers sans table de multiplication : il leur suffisait de savoir doubler et additionner.

Voici leur méthode pour ~13*24~. On part de ~24~ et on double à chaque ligne.

| Nombre de fois | Résultat |
| --- | --- |
| $1$ | $24$ |
| $2$ | $48$ |
| $4$ | $96$ |
| $8$ | $192$ |

Comme ~13=8+4+1~, on additionne les résultats des lignes ~8~, ~4~ et ~1~ : ~192+96+24=312~. Donc ~13*24=312~.

Les nombres ~1~, ~2~, ~4~, ~8~, ~16~… sont les **puissances de ~2~** : $1=2^0$, $2=2^1$, $4=2^2$, et ainsi de suite.

1. Calculer ~23*37~ par cette méthode, puis expliquer pourquoi la méthode donne le bon résultat.
2. La méthode demande d'écrire le premier facteur comme une somme de puissances de ~2~ toutes différentes.
   a. Écrire ~100~ de cette façon.
   b. Démontrer que c'est possible pour tout entier ~n>=1~. On pourra retirer de ~n~ la plus grande puissance de ~2~ possible, puis recommencer avec le reste.
3. La fonction Python `produit(a, b)` calcule un produit par une méthode voisine. Rappel : `a // 2` donne le quotient de la division euclidienne de `a` par `2`, et `a % 2` donne son reste.

   ```python
   def produit(a, b):
       s = 0
       while a > 0:
           if a % 2 == 1:
               s = s + b
           a = a // 2
           b = 2 * b
       return s
   ```

   a. Donner les valeurs de `a`, `b` et `s` au départ, puis à la fin de chaque tour de boucle, quand on exécute `produit(13, 24)`.
   b. Au début d'un tour, les variables valent ~a~, ~b~ et ~s~. Montrer que le nombre ~ab+s~ est le même à la fin du tour. On distinguera deux cas.
   c. En déduire que la fonction renvoie toujours le produit des deux entiers naturels de départ.
   d. Combien de tours de boucle fait `produit(1000, 24)` ?

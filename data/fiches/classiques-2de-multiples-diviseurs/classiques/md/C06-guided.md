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

1. Multiplier comme un scribe.
   a. Calculer ~23*37~ par cette méthode.
   b. Quelle propriété de la multiplication justifie la méthode ? L'expliquer sur l'exemple de ~13*24~.
2. Écrire un entier avec des puissances de ~2~. La méthode demande d'écrire le premier facteur comme une somme de puissances de ~2~ toutes différentes.
   a. Écrire ~100~ de cette façon. On retirera à chaque étape la plus grande puissance de ~2~ possible.
   b. Soit ~n~ un entier, avec ~n>=1~. On note ~2^k~ la plus grande puissance de ~2~ inférieure ou égale à ~n~. On a donc ~2^k<=n<2*2^k~. Montrer que ~n-2^k<2^k~.
   c. On recommence avec le reste ~n-2^k~. Expliquer pourquoi la puissance de ~2~ suivante est différente de ~2^k~, et pourquoi on finit par arriver à ~0~. Que vient-on de démontrer ?
   d. Pour écrire un nombre en **base deux**, on passe en revue les puissances de ~2~, de la plus grande utilisée jusqu'à ~1~. On écrit ~1~ si elle est utilisée et ~0~ sinon. Par exemple, ~5=4+1~ s'écrit 101 : ~4~ est utilisé, ~2~ ne l'est pas, ~1~ est utilisé. Écrire ~13~ et ~100~ en base deux.
3. Diviser comme un scribe. On veut diviser ~437~ par ~19~.
   a. Doubler ~19~ plusieurs fois, sans dépasser ~437~. Écrire ensuite ~437~ comme une somme de résultats du tableau.
   b. En déduire le quotient de ~437~ par ~19~.
   c. Avec le même tableau, trouver le quotient et le reste de la division euclidienne de ~450~ par ~19~.
4. La variante « du paysan ». On écrit les deux facteurs côte à côte. À chaque ligne, on remplace le nombre de gauche par son quotient dans la division euclidienne par ~2~, et on double le nombre de droite. On s'arrête quand le nombre de gauche est ~1~. On additionne enfin les nombres de droite des lignes où le nombre de gauche est **impair**.
   a. Recopier et compléter le tableau pour ~13*24~, puis faire l'addition.

      | Gauche | Droite |
      | --- | --- |
      | $13$ | $24$ |
      | $6$ | $48$ |
      | … | … |
      | … | … |

   b. Calculer ~23*37~ par cette méthode.
   c. Combien de lignes obtient-on si le premier facteur est ~1000~ ?
5. En Python, `a // 2` donne le quotient de la division euclidienne de `a` par `2`, et `a % 2` donne son reste. La fonction `produit(a, b)` applique la méthode du paysan à deux entiers naturels.

   ```python
   def produit(a, b):
       s = 0
       while a > 0:
           if a % 2 == 1:
               s = ......
           a = a // 2
           b = ......
       return s
   ```

   a. Compléter les pointillés.
   b. On exécute `produit(13, 24)`. Recopier et compléter le tableau des valeurs des variables.

      | Tours effectués | `a` | `b` | `s` |
      | --- | --- | --- | --- |
      | $0$ | $13$ | $24$ | $0$ |
      | $1$ | … | … | … |
      | $2$ | … | … | … |
      | $3$ | … | … | … |
      | $4$ | … | … | … |

   c. Au début d'un tour de boucle, les variables valent ~a~, ~b~ et ~s~. Montrer que le nombre ~ab+s~ est le même à la fin du tour. On étudiera deux cas : ~a~ pair (~a=2m~), puis ~a~ impair (~a=2m+1~).
   d. En déduire que la fonction renvoie bien le produit des deux nombres de départ.
6. La même idée sert pour les puissances. On veut calculer ~x^13~, où ~x~ est un nombre.
   a. Combien de multiplications fait-on en calculant ~x*x~, puis en multipliant encore par ~x~ jusqu'à ~x^13~ ?
   b. On calcule ~x^2~, puis ~x^4=x^2*x^2~, puis ~x^8=x^4*x^4~. Finir le calcul de ~x^13~. Combien de multiplications a-t-on faites en tout ?

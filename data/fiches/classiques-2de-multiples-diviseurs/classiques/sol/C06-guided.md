Tout repose sur une idée : un entier est une somme de puissances de ~2~, et on multiplie par une puissance de ~2~ en doublant plusieurs fois.

1.
   a. On double ~37~ :

      | Nombre de fois | Résultat |
      | --- | --- |
      | $1$ | $37$ |
      | $2$ | $74$ |
      | $4$ | $148$ |
      | $8$ | $296$ |
      | $16$ | $592$ |

      Comme ~23=16+4+2+1~, on additionne les lignes ~16~, ~4~, ~2~ et ~1~ :

      $$\begin{align*} 23\times37 &= 592+148+74+37 \\ &= 851 \end{align*}$$

   b. C'est la **distributivité** de la multiplication sur l'addition. Sur l'exemple :

      $$\begin{align*} 13\times24 &= (8+4+1)\times24 \\ &= 8\times24+4\times24+1\times24 \\ &= 192+96+24 \\ &= 312 \end{align*}$$

      Les produits ~4*24~ et ~8*24~ s'obtiennent en doublant ~24~ deux fois, puis trois fois.

2.
   a. La plus grande puissance de ~2~ inférieure à ~100~ est ~64~, et ~100-64=36~. Pour ~36~, c'est ~32~, et ~36-32=4~. Enfin ~4~ est une puissance de ~2~. Donc **~100=64+32+4~**.
   b. On sait que ~n<2*2^k~, c'est-à-dire ~n<2^k+2^k~. On soustrait ~2^k~ des deux côtés : ~n-2^k<2^k~.
   c. Le reste ~n-2^k~ est strictement plus petit que ~2^k~. La puissance de ~2~ suivante est inférieure ou égale à ce reste, donc elle est strictement plus petite que ~2^k~ : **elle est différente**.

      À chaque étape, on retire au moins ~1~ : les restes sont des entiers naturels de plus en plus petits. On ne peut pas continuer sans fin, donc on arrive à ~0~.

      On a démontré que **tout entier ~n>=1~ est une somme de puissances de ~2~ toutes différentes**.

   d. ~13=8+4+1~ : on utilise ~8~ et ~4~, pas ~2~, puis ~1~. **~13~ s'écrit 1101.**

      ~100=64+32+4~ : on utilise ~64~ et ~32~, pas ~16~ ni ~8~, puis ~4~, et ni ~2~ ni ~1~. **~100~ s'écrit 1100100.**

3.
   a. On double ~19~. La ligne suivante donnerait ~608~, qui dépasse ~437~.

      | Nombre de fois | Résultat |
      | --- | --- |
      | $1$ | $19$ |
      | $2$ | $38$ |
      | $4$ | $76$ |
      | $8$ | $152$ |
      | $16$ | $304$ |

      On retire à chaque fois le plus grand résultat possible : ~437-304=133~, puis ~133-76=57~, puis ~57-38=19~, puis ~19-19=0~. Donc **~437=304+76+38+19~**.

   b. Ces résultats correspondent à ~16~, ~4~, ~2~ et ~1~ fois ~19~. Donc :

      $$\begin{align*} 437 &= (16+4+2+1)\times19 \\ &= 23\times19 \end{align*}$$

      **Le quotient est ~23~**, et la division tombe juste.

   c. On retire de même : ~450-304=146~, ~146-76=70~, ~70-38=32~ et ~32-19=13~. On ne peut plus rien retirer, car ~13<19~. On a utilisé ~16+4+2+1=23~ fois ~19~. Donc ~450=19*23+13~, avec ~0<=13<19~ : **le quotient est ~23~ et le reste est ~13~**.

4.
   a. On obtient :

      | Gauche | Droite | Gauche impair ? |
      | --- | --- | --- |
      | $13$ | $24$ | oui |
      | $6$ | $48$ | non |
      | $3$ | $96$ | oui |
      | $1$ | $192$ | oui |

      On additionne les nombres de droite des lignes où le nombre de gauche est impair : ~24+96+192=312~. On retrouve ~13*24=312~.

   b. On obtient :

      | Gauche | Droite | Gauche impair ? |
      | --- | --- | --- |
      | $23$ | $37$ | oui |
      | $11$ | $74$ | oui |
      | $5$ | $148$ | oui |
      | $2$ | $296$ | non |
      | $1$ | $592$ | oui |

      Donc ~23*37=37+74+148+592=851~.

   c. Les nombres de gauche sont ~1000~, ~500~, ~250~, ~125~, ~62~, ~31~, ~15~, ~7~, ~3~ et ~1~. Il y a **~10~ lignes** seulement.

5.
   a. Quand `a` est impair, on ajoute `b` à la somme. Ensuite, `b` est doublé.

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

   b. On obtient :

      | Tours effectués | `a` | `b` | `s` |
      | --- | --- | --- | --- |
      | $0$ | $13$ | $24$ | $0$ |
      | $1$ | $6$ | $48$ | $24$ |
      | $2$ | $3$ | $96$ | $24$ |
      | $3$ | $1$ | $192$ | $120$ |
      | $4$ | $0$ | $384$ | $312$ |

   c. On compare les valeurs au début et à la fin du tour.

      **Si ~a~ est pair**, il existe un entier ~m~ tel que ~a=2m~. À la fin du tour, `a` vaut ~m~, `b` vaut ~2b~ et `s` vaut toujours ~s~. Le nombre étudié devient :

      $$m\times2b+s=2mb+s=ab+s$$

      **Si ~a~ est impair**, il existe un entier ~m~ tel que ~a=2m+1~. À la fin du tour, `a` vaut ~m~, `b` vaut ~2b~ et `s` vaut ~s+b~. Le nombre étudié devient :

      $$\begin{align*} m\times2b+s+b &= 2mb+b+s \\ &= (2m+1)b+s \\ &= ab+s \end{align*}$$

      Dans les deux cas, **~ab+s~ n'a pas changé**.

   d. Au départ, `s` vaut ~0~, donc ~ab+s~ est le produit des deux nombres de départ. Ce nombre ne change jamais. La boucle s'arrête quand `a` vaut ~0~, ce qui arrive toujours, car `a` est un entier naturel qui diminue à chaque tour. À ce moment, ~ab+s=0*b+s=s~. **La valeur renvoyée est donc le produit cherché.** Sur l'exemple, on trouve bien ~312~.

6.
   a. La première multiplication donne ~x^2~, la deuxième donne ~x^3~, et ainsi de suite : il faut **~12~ multiplications** pour arriver à ~x^13~.
   b. Comme ~13=8+4+1~, on a ~x^13=x^8*x^4*x~. Il faut ~3~ multiplications pour calculer ~x^2~, ~x^4~ et ~x^8~, puis ~2~ pour le produit final : **~5~ multiplications** en tout.

Tout repose sur une idée : un entier est une somme de puissances de ~2~, et on multiplie par une puissance de ~2~ en doublant plusieurs fois.

1. On double ~37~ :

   | Nombre de fois | Résultat |
   | --- | --- |
   | $1$ | $37$ |
   | $2$ | $74$ |
   | $4$ | $148$ |
   | $8$ | $296$ |
   | $16$ | $592$ |

   Comme ~23=16+4+2+1~, on additionne les lignes ~16~, ~4~, ~2~ et ~1~. Le résultat est juste grâce à la **distributivité** :

   $$\begin{align*} 23\times37 &= (16+4+2+1)\times37 \\ &= 16\times37+4\times37+2\times37+1\times37 \\ &= 592+148+74+37 \\ &= 851 \end{align*}$$

   Chaque produit par une puissance de ~2~ s'obtient en doublant ~37~ plusieurs fois.

2.
   a. On retire à chaque étape la plus grande puissance de ~2~ possible : ~100-64=36~, puis ~36-32=4~, et ~4~ est une puissance de ~2~. Donc **~100=64+32+4~**.
   b. Soit ~n~ un entier, avec ~n>=1~. On note ~2^k~ la plus grande puissance de ~2~ inférieure ou égale à ~n~. La puissance suivante, ~2*2^k~, est plus grande que ~n~. Donc ~n<2^k+2^k~, et ~n-2^k<2^k~.

      Le reste ~n-2^k~ est strictement plus petit que ~2^k~. S'il n'est pas nul, on recommence avec lui. La nouvelle puissance de ~2~ est inférieure ou égale à ce reste, donc strictement plus petite que ~2^k~ : elle est différente de la précédente.

      Les restes sont des entiers naturels de plus en plus petits, donc on finit par arriver à ~0~. Alors ~n~ est la somme des puissances retirées. **Tout entier ~n>=1~ est une somme de puissances de ~2~ toutes différentes.**

3.
   a. On obtient :

      | Tours effectués | `a` | `b` | `s` |
      | --- | --- | --- | --- |
      | $0$ | $13$ | $24$ | $0$ |
      | $1$ | $6$ | $48$ | $24$ |
      | $2$ | $3$ | $96$ | $24$ |
      | $3$ | $1$ | $192$ | $120$ |
      | $4$ | $0$ | $384$ | $312$ |

   b. **Si ~a~ est pair**, il existe un entier ~m~ tel que ~a=2m~. À la fin du tour, `a` vaut ~m~, `b` vaut ~2b~ et `s` n'a pas changé. Le nombre étudié devient :

      $$m\times2b+s=2mb+s=ab+s$$

      **Si ~a~ est impair**, il existe un entier ~m~ tel que ~a=2m+1~. À la fin du tour, `a` vaut ~m~, `b` vaut ~2b~ et `s` vaut ~s+b~. Le nombre étudié devient :

      $$\begin{align*} m\times2b+s+b &= 2mb+b+s \\ &= (2m+1)b+s \\ &= ab+s \end{align*}$$

      Dans les deux cas, **~ab+s~ n'a pas changé**.

   c. Au départ, `s` vaut ~0~, donc ~ab+s~ est le produit des deux nombres de départ. Ce nombre ne change jamais. La boucle s'arrête quand `a` vaut ~0~, ce qui arrive toujours, car `a` est un entier naturel qui diminue à chaque tour. À ce moment, ~ab+s=0*b+s=s~. **La valeur renvoyée est donc le produit cherché.**

   d. Au début de chaque tour, `a` vaut ~1000~, ~500~, ~250~, ~125~, ~62~, ~31~, ~15~, ~7~, ~3~, puis ~1~. Après ce dernier tour, `a` vaut ~0~. Il y a donc **~10~ tours de boucle**.

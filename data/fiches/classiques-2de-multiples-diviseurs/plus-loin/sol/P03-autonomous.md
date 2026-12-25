Chiffrer, c'est calculer avec des numéros en ne gardant que le reste dans la division par ~26~. Déchiffrer, c'est annuler ce calcul : c'est possible quand ~a~ a un inverse.

1. Si $x\equiv y\ [26]$, il existe un entier ~n~ tel que ~x-y=26n~. Alors ~kx-ky=k(x-y)=26kn~. Comme ~kn~ est un entier, c'est un multiple de ~26~, donc $kx\equiv ky\ [26]$.

   Pour chiffrer MATHS, on calcule ~5x+8~, puis son reste :

   | Lettre | M | A | T | H | S |
   | --- | --- | --- | --- | --- | --- |
   | $x$ | $12$ | $0$ | $19$ | $7$ | $18$ |
   | $5x+8$ | $68$ | $8$ | $103$ | $43$ | $98$ |
   | $y$ | $16$ | $8$ | $25$ | $17$ | $20$ |
   | Chiffrée | Q | I | Z | R | U |

   Par exemple, $68=2\times26+16$ et $103=3\times26+25$. MATHS devient **QIZRU**.

2.
   a. A, de numéro ~0~, est chiffrée par ~b~. N, de numéro ~13~, donne ~13a+b~. Si ~a~ est pair, il existe un entier ~n~ tel que ~a=2n~, donc ~13a=26n~ est un multiple de ~26~ : $13a+b\equiv b\ [26]$. A et N sont chiffrées par la même lettre : **la clé est mauvaise**.

      Pour ~a=13~, la lettre C, de numéro ~2~, donne $13\times2+b=26+b\equiv b\ [26]$. A et C sont chiffrées par la même lettre : **la clé est mauvaise**.

   b. Soit ~c~ un inverse de ~a~. On suppose que deux lettres, de numéros ~x~ et ~z~, sont chiffrées par la même lettre, et on montre que ce sont les mêmes lettres. On a :

      $$ax+b\equiv az+b\ [26]$$

      On ajoute ~-b~ des deux côtés : $ax\equiv az\ [26]$. On multiplie par ~c~, grâce à la question 1) : $acx\equiv acz\ [26]$. Comme $ac\equiv1\ [26]$, on obtient $x\equiv z\ [26]$.

      Donc ~x-z~ est un multiple de ~26~. Or ~x~ et ~z~ sont compris entre ~0~ et ~25~, donc ~x-z~ est compris entre ~-25~ et ~25~. Le seul multiple de ~26~ possible est ~0~ : ~x=z~.

      Deux lettres différentes sont donc toujours chiffrées par deux lettres différentes : **la clé est bonne**.

   c. On calcule :

      $$\begin{align*} 5\times21 &= 105=4\times26+1 \\ 7\times15 &= 105=4\times26+1 \\ 11\times19 &= 209=8\times26+1 \\ 17\times23 &= 391=15\times26+1 \\ 25\times25 &= 625=24\times26+1 \end{align*}$$

      Tous ces produits sont congrus à ~1~. De plus, $1\times1=1$ et $3\times9\equiv1\ [26]$. Un inverse se lit dans les deux sens :

      | $a$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $1$ | $9$ | $21$ | $15$ | $3$ | $19$ |

      | $a$ | $15$ | $17$ | $19$ | $21$ | $23$ | $25$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $7$ | $23$ | $11$ | $5$ | $17$ | $25$ |

      Tous les nombres impairs de ~1~ à ~25~, sauf ~13~, ont un inverse : ils conviennent. Les nombres pairs et ~13~ ne conviennent pas, d'après la question 2) a). Il y a donc **~12~ bonnes valeurs de ~a~**.

      Pour chacune, il y a ~26~ valeurs possibles de ~b~. Il y a donc $12\times26=312$ **bonnes clés**.

      Une clé ne change rien si chaque lettre est chiffrée par elle-même. Pour A, il faut ~b=0~. Pour B, il faut alors ~a=1~. Seule cette clé ne change rien : **~311~ clés changent vraiment le message**.

3. On part de $y\equiv5x+8\ [26]$. On ajoute ~-8~ des deux côtés : $y-8\equiv5x\ [26]$. Un inverse de ~5~ est ~21~. On multiplie par ~21~ : $21(y-8)\equiv105x\ [26]$. Comme $105\equiv1\ [26]$, on a $105x\equiv x\ [26]$. On obtient :

   $$x\equiv21(y-8)\ [26]$$

   On déchiffre QIZRU :

   | Lettre | Q | I | Z | R | U |
   | --- | --- | --- | --- | --- | --- |
   | $y$ | $16$ | $8$ | $25$ | $17$ | $20$ |
   | $21(y-8)$ | $168$ | $0$ | $357$ | $189$ | $252$ |
   | $x$ | $12$ | $0$ | $19$ | $7$ | $18$ |
   | Déchiffrée | M | A | T | H | S |

   Par exemple, $168=6\times26+12$ et $357=13\times26+19$. On retrouve bien **MATHS**.

4. A, de numéro ~0~, est devenu I, de numéro ~8~ : $a\times0+b\equiv8\ [26]$, donc **~b=8~**.

   E, de numéro ~4~, est devenu C, de numéro ~2~ : $4a+8\equiv2\ [26]$. On ajoute ~-8~ des deux côtés : $4a\equiv-6\ [26]$. Or $-6\equiv20\ [26]$, donc $4a\equiv20\ [26]$.

   On calcule le reste de ~4a~ pour les ~12~ bonnes valeurs de ~a~ :

   | $a$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
   | --- | --- | --- | --- | --- | --- | --- |
   | reste de $4a$ | $4$ | $12$ | $20$ | $2$ | $10$ | $18$ |

   | $a$ | $15$ | $17$ | $19$ | $21$ | $23$ | $25$ |
   | --- | --- | --- | --- | --- | --- | --- |
   | reste de $4a$ | $8$ | $16$ | $24$ | $6$ | $14$ | $22$ |

   Seul ~a=5~ donne ~20~. **La clé est ~a=5~ et ~b=8~.** Il suffit donc de deviner deux lettres pour casser ce chiffre. Si le texte obtenu n'avait pas de sens, on ferait une autre supposition sur les deux lettres.

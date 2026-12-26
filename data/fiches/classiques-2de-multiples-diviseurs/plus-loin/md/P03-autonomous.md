D'après l'historien Suétone, Jules César écrivait ses messages secrets en décalant chaque lettre de trois rangs dans l'alphabet : A devient D, B devient E, et ainsi de suite. Il suffit d'essayer les ~25~ décalages possibles pour lire un tel message. On étudie ici une méthode plus difficile à deviner.

**Numéroter les lettres.** Chaque lettre a un numéro, de ~0~ pour A à ~25~ pour Z. Dans le tableau, on ajoute le nombre du début de la ligne et celui du haut de la colonne. *Exemple.* R est sur la ligne ~12~, dans la colonne ~+5~ : son numéro est ~12+5=17~.

| | $+0$ | $+1$ | $+2$ | $+3$ | $+4$ | $+5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | A | B | C | D | E | F |
| $6$ | G | H | I | J | K | L |
| $12$ | M | N | O | P | Q | R |
| $18$ | S | T | U | V | W | X |
| $24$ | Y | Z | | | | |

**Un outil nouveau : la congruence.** Deux entiers ~x~ et ~y~ sont **congrus modulo ~26~** quand ~x-y~ est un multiple de ~26~. On écrit $x\equiv y\ [26]$. *Exemples.* $60\equiv8\ [26]$, car $60-8=52=2\times26$. De même $-1\equiv25\ [26]$, car ~-1-25=-26~. Tout entier naturel est congru à son reste dans la division euclidienne par ~26~.

On peut enchaîner deux congruences : si $x\equiv y\ [26]$ et $y\equiv z\ [26]$, alors $x\equiv z\ [26]$, car ~x-z=(x-y)+(y-z)~ est la somme de deux multiples de ~26~. On peut aussi ajouter un même entier ~k~ des deux côtés : si $x\equiv y\ [26]$, alors $x+k\equiv y+k\ [26]$, car la différence ne change pas.

**Le chiffrement affine.** On choisit une **clé**, formée de deux entiers ~a~ et ~b~ compris entre ~0~ et ~25~. La lettre de numéro ~x~ est remplacée par celle dont le numéro ~y~ est le reste de ~ax+b~ dans la division par ~26~. On a donc $y\equiv ax+b\ [26]$. *Exemple.* Avec ~a=3~ et ~b=1~, la lettre K, de numéro ~10~, donne $3\times10+1=31\equiv5\ [26]$ : K devient F.

**L'inverse d'un nombre.** Un entier ~c~ est un **inverse** de ~a~ modulo ~26~ quand $ac\equiv1\ [26]$. *Exemple.* $3\times9=27\equiv1\ [26]$, donc ~9~ est un inverse de ~3~, et ~3~ est un inverse de ~9~. Multiplier par ~9~ annule l'effet d'une multiplication par ~3~.

1. Soit ~k~ un entier. Démontrer que, si $x\equiv y\ [26]$, alors $kx\equiv ky\ [26]$. Chiffrer ensuite le mot MATHS avec la clé ~a=5~ et ~b=8~.
2. Une clé est bonne si deux lettres différentes sont toujours chiffrées par deux lettres différentes.
   a. Démontrer qu'une clé où ~a~ est pair est mauvaise, en comparant les lettres A et N. Démontrer qu'une clé où ~a=13~ est mauvaise aussi.
   b. Démontrer que, si ~a~ a un inverse modulo ~26~, alors la clé est bonne.
   c. Calculer $5\times21$, $7\times15$, $11\times19$, $17\times23$ et $25\times25$. En déduire toutes les bonnes valeurs de ~a~, puis le nombre de bonnes clés. Combien d'entre elles changent vraiment le message ?
3. Pour la clé ~a=5~ et ~b=8~, exprimer ~x~ en fonction de ~y~ à l'aide d'une congruence. Déchiffrer le mot trouvé à la question 1) pour vérifier.
4. On intercepte un long message français, chiffré avec une bonne clé inconnue. En étudiant les lettres les plus fréquentes, on suppose que E est devenu C et que A est devenu I. Retrouver la clé.

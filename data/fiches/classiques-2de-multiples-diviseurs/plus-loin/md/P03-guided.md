D'après l'historien Suétone, Jules César écrivait ses messages secrets en décalant chaque lettre de trois rangs dans l'alphabet. On étudie cette méthode, puis une autre plus difficile à deviner.

**Numéroter les lettres.** Chaque lettre a un numéro, de ~0~ pour A à ~25~ pour Z. Dans le tableau, on ajoute le nombre du début de la ligne et celui du haut de la colonne. *Exemple.* R est sur la ligne ~12~, dans la colonne ~+5~ : son numéro est ~12+5=17~.

| | $+0$ | $+1$ | $+2$ | $+3$ | $+4$ | $+5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | A | B | C | D | E | F |
| $6$ | G | H | I | J | K | L |
| $12$ | M | N | O | P | Q | R |
| $18$ | S | T | U | V | W | X |
| $24$ | Y | Z | | | | |

**Un outil nouveau : la congruence.** Deux entiers ~x~ et ~y~ sont **congrus modulo ~26~** quand ~x-y~ est un multiple de ~26~. On écrit $x\equiv y\ [26]$. *Exemples.* $60\equiv8\ [26]$, car $60-8=52=2\times26$. De même $-1\equiv25\ [26]$, car ~-1-25=-26~. Tout entier naturel est congru à son reste dans la division euclidienne par ~26~. Si $x\equiv y\ [26]$ et $y\equiv z\ [26]$, alors $x\equiv z\ [26]$, car ~x-z=(x-y)+(y-z)~ est la somme de deux multiples de ~26~.

1. Deux règles de calcul. Soit ~k~ un entier. On suppose que $x\equiv y\ [26]$.
   a. Démontrer que $x+k\equiv y+k\ [26]$.
   b. Démontrer que $kx\equiv ky\ [26]$.
2. Le chiffre de César. La lettre de numéro ~x~ est remplacée par la lettre dont le numéro ~y~ est le reste de ~x+3~ dans la division par ~26~. *Exemple.* Y a pour numéro ~24~, et $24+3=27\equiv1\ [26]$ : Y devient B.
   a. Chiffrer le mot MATHS.
   b. Montrer que $x\equiv y+23\ [26]$. Déchiffrer le message ODFOHHVWFDFKHH.
   c. On remplace ~3~ par un autre décalage, inconnu. Combien de décalages changent vraiment le message ? Comment retrouver le message sans connaître le décalage ?
3. Le chiffrement affine. On choisit une **clé**, formée de deux entiers ~a~ et ~b~ compris entre ~0~ et ~25~. La lettre de numéro ~x~ est remplacée par celle dont le numéro ~y~ est le reste de ~ax+b~ dans la division par ~26~. On a donc $y\equiv ax+b\ [26]$. *Exemple.* Avec ~a=3~ et ~b=1~, la lettre K, de numéro ~10~, donne $3\times10+1=31\equiv5\ [26]$ : K devient F.
   a. Chiffrer le mot MATHS avec la clé ~a=5~ et ~b=8~.
   b. Avec la clé ~a=4~ et ~b=1~, chiffrer les lettres A et N. Pourquoi cette clé est-elle mauvaise ?
   c. Montrer que A et N sont toujours chiffrées par la même lettre quand ~a~ est pair. Montrer que, pour ~a=13~, les lettres A et C sont chiffrées par la même lettre.
4. Déchiffrer. Un entier ~c~ est un **inverse** de ~a~ modulo ~26~ quand $ac\equiv1\ [26]$. *Exemple.* $3\times9=27\equiv1\ [26]$, donc ~9~ est un inverse de ~3~, et ~3~ est un inverse de ~9~. Multiplier par ~9~ annule l'effet d'une multiplication par ~3~.
   a. Vérifier que ~21~ est un inverse de ~5~. Pour la clé ~a=5~ et ~b=8~, en déduire que $x\equiv21(y-8)\ [26]$.
   b. Déchiffrer le mot trouvé à la question 3) a), et vérifier que l'on retrouve MATHS.
   c. On suppose que ~a~ a un inverse ~c~. Démontrer que deux lettres différentes sont toujours chiffrées par deux lettres différentes.
5. Compter les bonnes clés. Une clé est bonne si deux lettres différentes sont toujours chiffrées par deux lettres différentes.
   a. Calculer $7\times15$, $11\times19$, $17\times23$ et $25\times25$, puis compléter le tableau des inverses.

      | $a$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $\ldots$ | $9$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

      | $a$ | $15$ | $17$ | $19$ | $21$ | $23$ | $25$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

   b. Quelles sont toutes les bonnes valeurs de ~a~ ? Combien y a-t-il de bonnes clés ? Combien d'entre elles changent vraiment le message ?
6. Programmer et casser le chiffre.
   a. En Python, `n % 26` donne le reste de la division euclidienne de `n` par ~26~. L'instruction `ord("A")` donne ~65~, `ord("B")` donne ~66~, et ainsi de suite ; `chr(65)` donne `"A"`, `chr(66)` donne `"B"`. La boucle `for lettre in mot` prend une par une les lettres du mot, de gauche à droite. Le signe `+` met deux textes bout à bout. Compléter les pointillés, puis vérifier avec `code_mot("MATHS", 5, 8)`.

      ```python
      def chiffre(x, a, b):
          return ..................

      def code_mot(mot, a, b):
          resultat = ""
          for lettre in mot:
              x = ord(lettre) - ......
              y = ..................
              resultat = resultat + chr(y + 65)
          return resultat
      ```

   b. On intercepte un long message français, chiffré avec une bonne clé inconnue. En étudiant les lettres les plus fréquentes, on suppose que E est devenu C et que A est devenu I. Trouver ~b~, puis montrer que $4a\equiv20\ [26]$. Retrouver la clé en essayant toutes les bonnes valeurs de ~a~.

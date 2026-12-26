L'idée : avant de multiplier une inéquation par un nombre, il faut connaitre le signe de ce nombre. Si on ne le connait pas, on sépare deux cas ou on compare à zéro.

1.
   a. On essaie ~x=-1~. Son inverse est ~-1~, et $-1\leqslant1$ : le nombre ~-1~ est solution. Pourtant, il n'est pas dans l'intervalle $[1\,;+\infty[$. **Le nombre ~-1~ est un contre-exemple.** Tout autre nombre strictement négatif convient aussi.
   b. **Quand on multiplie les deux membres d'une inégalité par un nombre strictement négatif, le sens change.** Par exemple, on part de ~2<3~. En multipliant par ~5~, on obtient ~10<15~. En multipliant par ~-5~, on obtient ~-10> -15~. La copie multiplie par ~x~ sans changer le sens : elle suppose que ~x>0~, sans le dire.

2.
   a. On regarde les deux cas l'un après l'autre.

      **Cas ~x>0~.** On multiplie par ~x~, qui est strictement positif : le sens ne change pas. On obtient $1\leqslant x$. Dans ce cas, les solutions sont les nombres de $[1\,;+\infty[$.

      **Cas ~x<0~.** On multiplie par ~x~, qui est strictement négatif : le sens change. On obtient $1\geqslant x$. C'est vrai pour tous les nombres négatifs. Dans ce cas, tous les nombres de $]-\infty\,;0[$ sont solutions.

      On réunit les deux cas. **L'ensemble des solutions est $]-\infty\,;0[\,\cup\,[1\,;+\infty[$.** La copie a oublié tous les nombres strictement négatifs.

   b. On met les deux termes sur le même dénominateur ~x~, qui n'est pas nul :

      $$\begin{align*} \dfrac{1}{x}-1 &= \dfrac{1}{x}-\dfrac{x}{x} \\ &= \dfrac{1-x}{x} \end{align*}$$

      On cherche le signe de chaque facteur. ~1-x>0~ équivaut à ~x<1~ : ~1-x~ est positif avant ~1~, nul en ~1~, négatif après. Le dénominateur ~x~ est négatif avant ~0~, positif après. Il ne doit pas être nul : ~0~ est une valeur interdite. On applique ensuite la règle des signes dans chaque colonne.

      ```variation
      variable: x
      domain: -inf, 0, 1, +inf

      sign: 1-x
        -inf,0: +
        0,1: +
        1: z
        1,+inf: -

      sign: x
        -inf,0: -
        0: z
        0,1: +
        1,+inf: +

      sign: \dfrac{1-x}{x}
        -inf,0: -
        0: ||
        0,1: +
        1: z
        1,+inf: -
      ```

      $\dfrac{1}{x}\leqslant1$ équivaut à $\dfrac{1-x}{x}\leqslant0$. On garde donc les colonnes « moins » et le zéro. Le nombre ~1~ est compris, car le quotient y est nul. Le nombre ~0~ est exclu, car c'est la valeur interdite.

      **On retrouve $]-\infty\,;0[\,\cup\,[1\,;+\infty[$.**

3.
   a. On ne multiplie pas par ~x-3~, car son signe dépend de ~x~. On compare à zéro :

      $$\begin{align*} \dfrac{2x+1}{x-3}-1 &= \dfrac{2x+1}{x-3}-\dfrac{x-3}{x-3} \\ &= \dfrac{2x+1-(x-3)}{x-3} \\ &= \dfrac{2x+1-x+3}{x-3} \\ &= \dfrac{x+4}{x-3} \end{align*}$$

      L'inéquation équivaut donc à $\dfrac{x+4}{x-3}\geqslant0$. ~x+4>0~ équivaut à ~x> -4~, et ~x-3>0~ équivaut à ~x>3~. Le nombre ~3~ est la valeur interdite.

      ```variation
      variable: x
      domain: -inf, -4, 3, +inf

      sign: x+4
        -inf,-4: -
        -4: z
        -4,3: +
        3,+inf: +

      sign: x-3
        -inf,-4: -
        -4,3: -
        3: z
        3,+inf: +

      sign: \dfrac{x+4}{x-3}
        -inf,-4: +
        -4: z
        -4,3: -
        3: ||
        3,+inf: +
      ```

      On garde les colonnes « plus » et le zéro. Le nombre ~-4~ est compris, car le quotient y est nul. Le nombre ~3~ est exclu, car c'est la valeur interdite. **L'ensemble des solutions est $]-\infty\,;-4]\,\cup\,]3\,;+\infty[$.**

   b. On ne divise pas par ~x~, car son signe dépend de ~x~. L'inéquation équivaut à ~x^2-3x>0~, c'est-à-dire à ~x(x-3)>0~. Le facteur ~x~ est positif après ~0~, et le facteur ~x-3~ est positif après ~3~.

      ```variation
      variable: x
      domain: -inf, 0, 3, +inf

      sign: x
        -inf,0: -
        0: z
        0,3: +
        3,+inf: +

      sign: x-3
        -inf,0: -
        0,3: -
        3: z
        3,+inf: +

      sign: x(x-3)
        -inf,0: +
        0: z
        0,3: -
        3: z
        3,+inf: +
      ```

      On garde les colonnes « plus ». Les nombres ~0~ et ~3~ sont exclus, car l'inégalité est stricte et le produit y est nul. **L'ensemble des solutions est $]-\infty\,;0[\,\cup\,]3\,;+\infty[$.**

4.
   a. Pour ~x~ non nul, on a ~x^2>0~, que ~x~ soit positif ou négatif. **On multiplie donc par un nombre strictement positif : le sens ne change pas.** Pour ~x~ non nul, chaque ligne équivaut à la précédente :

      $$\begin{align*} \dfrac{1}{x} &\leqslant 1 \\ \dfrac{1}{x}\times x^2 &\leqslant x^2 \\ x &\leqslant x^2 \\ 0 &\leqslant x^2-x \\ 0 &\leqslant x(x-1) \end{align*}$$

      On dresse le tableau de signes du produit. Le facteur ~x~ est positif après ~0~, et le facteur ~x-1~ est positif après ~1~.

      ```variation
      variable: x
      domain: -inf, 0, 1, +inf

      sign: x
        -inf,0: -
        0: z
        0,1: +
        1,+inf: +

      sign: x-1
        -inf,0: -
        0,1: -
        1: z
        1,+inf: +

      sign: x(x-1)
        -inf,0: +
        0: z
        0,1: -
        1: z
        1,+inf: +
      ```

      On garde les colonnes « plus » et le nombre ~1~, où le produit est nul. Le produit est nul aussi en ~0~, mais ~0~ est exclu depuis le début, car il n'a pas d'inverse. **On retrouve $]-\infty\,;0[\,\cup\,[1\,;+\infty[$.**

   b. On regarde d'abord le signe de ~x^2+1~.

      Pour tout réel ~x~, on a $x^2\geqslant0$, donc $x^2+1\geqslant1$. Le nombre ~x^2+1~ est toujours strictement positif : on peut multiplier par ce nombre, et le sens ne change jamais. Chaque ligne équivaut à la précédente :

      $$\begin{align*} \dfrac{4}{x^2+1} &\geqslant 2 \\ 4 &\geqslant 2(x^2+1) \\ 4 &\geqslant 2x^2+2 \\ 2 &\geqslant 2x^2 \\ 1 &\geqslant x^2 \end{align*}$$

      Les nombres dont le carré est au plus ~1~ sont les nombres compris entre ~-1~ et ~1~. Ces deux bornes sont comprises, car leur carré est égal à ~1~. **L'ensemble des solutions est $[-1\,;1]$.**

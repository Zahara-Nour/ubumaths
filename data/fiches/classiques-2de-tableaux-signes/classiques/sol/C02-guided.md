L'idée : avant de multiplier une inéquation par un nombre, il faut connaitre le signe de ce nombre. Si on ne le connait pas, on sépare deux cas ou on compare à zéro.

1.
   a. On calcule l'inverse de chaque nombre.

      - Pour ~x=2~ : $\dfrac{1}{2}\leqslant1$. L'inéquation est **vraie**.
      - Pour $x=\dfrac{1}{2}$ : l'inverse est ~2~, et $2\leqslant1$ est faux. L'inéquation est **fausse**.
      - Pour ~x=-1~ : l'inverse est ~-1~, et $-1\leqslant1$. L'inéquation est **vraie**.

   b. Le nombre ~-1~ est une solution de l'inéquation, mais il n'est pas dans l'intervalle $[1\,;+\infty[$. **Le contre-exemple est ~-1~** : la copie a perdu au moins une solution.

2.
   a. En multipliant par ~5~, on obtient ~10~ et ~15~ : ~10<15~. Le sens est le même. En multipliant par ~-5~, on obtient ~-10~ et ~-15~ : ~-10> -15~. Le sens a changé.
   b. Il faut connaitre **le signe de ce nombre**. S'il est strictement positif, le sens de l'inéquation ne change pas. S'il est strictement négatif, le sens change.
   c. La copie multiplie par ~x~ sans changer le sens. **Elle suppose donc que ~x>0~**, sans le dire. Or ~x~ peut être négatif.

3.
   a. On regarde les deux cas l'un après l'autre.

      **Cas ~x>0~.** On multiplie par ~x~, qui est strictement positif : le sens ne change pas. On obtient $1\leqslant x$. Dans ce cas, les solutions sont les nombres de $[1\,;+\infty[$.

      **Cas ~x<0~.** On multiplie par ~x~, qui est strictement négatif : le sens change. On obtient $1\geqslant x$. C'est vrai pour tous les nombres négatifs. Dans ce cas, tous les nombres de $]-\infty\,;0[$ sont solutions.

   b. On réunit les solutions des deux cas. **L'ensemble des solutions est $]-\infty\,;0[\,\cup\,[1\,;+\infty[$.** La copie a oublié **tous les nombres strictement négatifs**.

   c. On met les deux termes sur le même dénominateur ~x~, qui n'est pas nul :

      $$\begin{align*} \dfrac{1}{x}-1 &= \dfrac{1}{x}-\dfrac{x}{x} \\ &= \dfrac{1-x}{x} \end{align*}$$

   d. Un tableau de signes demande un quotient ou un produit, comparé à zéro.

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

4.
   a. On obtient $2x+1\geqslant x-3$. On soustrait ~x~, puis ~1~ : $x\geqslant-4$. On trouve les nombres supérieurs ou égaux à ~-4~, sauf ~3~.
   b. Pour ~x=0~, le quotient vaut $\dfrac{1}{-3}=-\dfrac{1}{3}$, qui est plus petit que ~1~. Donc ~0~ n'est pas solution, alors que $0\geqslant-4$.

      Pour ~x=-5~, le quotient vaut $\dfrac{-9}{-8}=\dfrac{9}{8}$, qui est plus grand que ~1~. Donc ~-5~ est solution, alors que ~-5< -4~.

      **La réponse de la question a) est fausse deux fois** : elle contient un nombre qui ne convient pas, et elle oublie un nombre qui convient.

   c. On écrit ~1~ avec le dénominateur ~x-3~, qui n'est pas nul. Attention à la parenthèse :

      $$\begin{align*} \dfrac{2x+1}{x-3}-1 &= \dfrac{2x+1}{x-3}-\dfrac{x-3}{x-3} \\ &= \dfrac{2x+1-(x-3)}{x-3} \\ &= \dfrac{2x+1-x+3}{x-3} \\ &= \dfrac{x+4}{x-3} \end{align*}$$

   d. On compare à zéro.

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

5.
   a. Pour ~x=-1~ : ~x^2=1~ et ~3x=-3~. Or ~1> -3~, donc ~-1~ est solution. Mais ~-1~ n'est pas plus grand que ~3~ : **cette solution a été perdue**. On a divisé par ~x~ comme si ~x~ était positif.
   b. On factorise : ~x^2-3x=x(x-3)~. L'inéquation ~x^2>3x~ équivaut à ~x(x-3)>0~. Le facteur ~x~ est positif après ~0~, et le facteur ~x-3~ est positif après ~3~.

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

   c. L'équation équivaut à ~x(x-3)=0~. Un produit est nul quand un de ses facteurs est nul : ~x=0~ ou ~x=3~. **Les solutions sont ~0~ et ~3~.** En divisant par ~x~, on trouve seulement ~x=3~ : **on perd la solution ~0~**, car on ne peut pas diviser par ~0~.
   d. On regarde d'abord le signe de ~x^2+1~.

      Pour tout réel ~x~, on a $x^2\geqslant0$, donc $x^2+1\geqslant1$. Le nombre ~x^2+1~ est toujours strictement positif : on peut multiplier par ce nombre, et le sens ne change jamais. Chaque ligne équivaut à la précédente :

      $$\begin{align*} \dfrac{4}{x^2+1} &\geqslant 2 \\ 4 &\geqslant 2(x^2+1) \\ 4 &\geqslant 2x^2+2 \\ 2 &\geqslant 2x^2 \\ 1 &\geqslant x^2 \end{align*}$$

      Les nombres dont le carré est au plus ~1~ sont les nombres compris entre ~-1~ et ~1~. Ces deux bornes sont comprises, car leur carré est égal à ~1~. **L'ensemble des solutions est $[-1\,;1]$.**

6.
   a. Le programme teste les nombres de ~-3~ à ~3~, avec un pas de ~0.1~, sauf ~0~. Cela fait ~60~ nombres. On écarte ~0~, car il n'a pas d'inverse : le calcul `1 / x` donnerait une erreur.
   b. Un nombre est affiché quand les deux fonctions ne sont pas d'accord. D'après la question 3), cela arrive pour les nombres strictement négatifs : `vraie(x)` renvoie `True` et `copie(x)` renvoie `False`. Pour les nombres strictement positifs, les deux réponses sont les mêmes. **Le programme affiche `-3.0`, `-2.9`, et ainsi de suite jusqu'à `-0.1`. Il y a ~30~ nombres.**
   c. **Les nombres affichés sont exactement les nombres négatifs testés.** La copie a raison pour les nombres positifs, et tort pour tous les négatifs testés. C'est bien le cas ~x<0~ qu'elle a oublié.
   d. **Non.** Un tel programme ne teste qu'un nombre limité de valeurs, ici ~60~. Il peut manquer un contre-exemple qui n'est pas dans la liste. Un seul contre-exemple suffit pour prouver qu'une réponse est fausse, mais des essais ne suffisent pas pour prouver qu'elle est juste.

L'idée : pour comparer deux nombres, on étudie le signe de leur différence. Ici, chaque différence est un quotient dont on connait le signe.

1.
   a. Par exemple, $S\left(\dfrac{1}{4}\right)=\dfrac{1}{4}+4=\dfrac{17}{4}$, car l'inverse de $\dfrac{1}{4}$ est ~4~.

      | $x$ | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $1$ | $2$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $S(x)$ | $\dfrac{17}{4}$ | $\dfrac{5}{2}$ | $2$ | $\dfrac{5}{2}$ | $\dfrac{17}{4}$ |

   b. **Deux nombres inverses l'un de l'autre donnent le même résultat.** Démonstration : l'inverse de $\dfrac{1}{x}$ est ~x~, donc :

      $$S\left(\dfrac{1}{x}\right)=\dfrac{1}{x}+x=S(x)$$

   c. $S(-2)=-2-\dfrac{1}{2}=-\dfrac{5}{2}$. Ce nombre est plus petit que ~2~ : **la phrase est fausse**, et ~-2~ est un contre-exemple. Dans le tableau, les nombres sont strictement positifs et tous les résultats sont au moins égaux à ~2~. **Conjecture : un nombre strictement positif plus son inverse vaut toujours au moins ~2~.**

2.
   a. On met tout sur le dénominateur ~x~, puis on reconnait une identité remarquable :

      $$\begin{align*} S(x)-2 &= x+\dfrac{1}{x}-2 \\ &= \dfrac{x^2+1-2x}{x} \\ &= \dfrac{x^2-2x+1}{x} \\ &= \dfrac{(x-1)^2}{x} \end{align*}$$

   b. Un carré est positif ou nul : $(x-1)^2\geqslant0$. De plus, ~x>0~. Le quotient est donc positif ou nul : $S(x)-2\geqslant0$. **Pour tout ~x>0~, on a $S(x)\geqslant2$.** La conjecture est démontrée.
   c. Il y a égalité quand le quotient est nul, c'est-à-dire quand ~(x-1)^2=0~. Cela donne ~x=1~ seulement. **Le minimum de $S$ sur $]0\,;+\infty[$ est ~2~, atteint en ~1~.**

3.
   a. On fait le même calcul avec ~+2~ :

      $$\begin{align*} S(x)+2 &= x+\dfrac{1}{x}+2 \\ &= \dfrac{x^2+2x+1}{x} \\ &= \dfrac{(x+1)^2}{x} \end{align*}$$

   b. On a $(x+1)^2\geqslant0$, mais cette fois ~x<0~. Le quotient est donc négatif ou nul : $S(x)+2\leqslant0$. **Pour tout ~x<0~, on a $S(x)\leqslant-2$.** Il y a égalité quand ~(x+1)^2=0~, c'est-à-dire **pour ~x=-1~ seulement**.
   c. Si ~x>0~, alors $S(x)\geqslant2$. Si ~x<0~, alors $S(x)\leqslant-2$. Il n'y a pas d'autre cas, car ~x~ n'est pas nul. **Donc $S$ ne prend aucune valeur strictement comprise entre ~-2~ et ~2~.** En particulier, **aucun nombre ~x~ ne vérifie $S(x)=1$**.

      La courbe de $S$ confirme ce résultat : elle ne passe jamais entre les droites d'équations ~y=-2~ et ~y=2~.

      ```courbe
      x: -5 ; 5
      y: -6 ; 6
      grille: 1 ; 1
      S(x) = x+1/x   bleu
      g(x) = 2   rouge pointillé
      h(x) = -2   rouge pointillé
      points: A(1 ; 2), B(-1 ; -2)
      taille: moyenne
      description: La courbe de S, en bleu, est formée de deux morceaux. Pour x positif, elle est au-dessus de la droite y = 2 et la touche au point A(1 ; 2). Pour x négatif, elle est sous la droite y = -2 et la touche au point B(-1 ; -2).
      ```

4.
   a. On développe :

      $$\begin{align*} (2x-1)(x-2) &= 2x^2-4x-x+2 \\ &= 2x^2-5x+2 \end{align*}$$

   b. On met tout sur le dénominateur ~2x~, qui n'est pas nul. On utilise ensuite la question a) :

      $$\begin{align*} S(x)-\dfrac{5}{2} &= x+\dfrac{1}{x}-\dfrac{5}{2} \\ &= \dfrac{2x^2}{2x}+\dfrac{2}{2x}-\dfrac{5x}{2x} \\ &= \dfrac{2x^2-5x+2}{2x} \\ &= \dfrac{(2x-1)(x-2)}{2x} \end{align*}$$

   c. On compare à zéro.

      $S(x)\leqslant\dfrac{5}{2}$ équivaut à $\dfrac{(2x-1)(x-2)}{2x}\leqslant0$. On cherche le signe de chaque facteur. ~2x-1>0~ équivaut à $x>\dfrac{1}{2}$, ~x-2>0~ équivaut à ~x>2~, et ~2x>0~ équivaut à ~x>0~. Le nombre ~0~ est la valeur interdite.

      ```variation
      variable: x
      domain: -inf, 0, 1/2, 2, +inf

      sign: 2x-1
        -inf,0: -
        0,1/2: -
        1/2: z
        1/2,2: +
        2,+inf: +

      sign: x-2
        -inf,0: -
        0,1/2: -
        1/2,2: -
        2: z
        2,+inf: +

      sign: 2x
        -inf,0: -
        0: z
        0,1/2: +
        1/2,2: +
        2,+inf: +

      sign: \dfrac{(2x-1)(x-2)}{2x}
        -inf,0: -
        0: ||
        0,1/2: +
        1/2: z
        1/2,2: -
        2: z
        2,+inf: +
      ```

      On garde les colonnes « moins » et les zéros. Les nombres $\dfrac{1}{2}$ et ~2~ sont compris, car le quotient y est nul. Le nombre ~0~ est exclu, car c'est la valeur interdite. **L'ensemble des solutions est $]-\infty\,;0[\,\cup\left[\dfrac{1}{2}\,;2\right]$.**

   d. **Les nombres strictement positifs qui conviennent sont ceux de l'intervalle $\left[\dfrac{1}{2}\,;2\right]$.** Dans le tableau de la question 1) a), les bornes $\dfrac{1}{2}$ et ~2~ donnent exactement $\dfrac{5}{2}$. Ces deux nombres sont inverses l'un de l'autre. Les nombres $\dfrac{1}{4}$ et ~4~, hors de l'intervalle, donnent un résultat plus grand.

5.
   a. L'aire est le produit des deux côtés. **L'autre côté mesure donc $\dfrac{9}{x}$ m.** Le périmètre est le double de la somme des deux côtés, soit $2\left(x+\dfrac{9}{x}\right)$ mètres.
   b. On met tout sur le dénominateur ~x~ :

      $$\begin{align*} x+\dfrac{9}{x}-6 &= \dfrac{x^2+9-6x}{x} \\ &= \dfrac{x^2-6x+9}{x} \\ &= \dfrac{(x-3)^2}{x} \end{align*}$$

      Or $(x-3)^2\geqslant0$ et ~x>0~, donc ce quotient est positif ou nul. On en déduit $x+\dfrac{9}{x}\geqslant6$. On multiplie par ~2~, qui est positif : le périmètre est au moins égal à ~12~ m. Il y a égalité seulement quand ~x-3=0~, c'est-à-dire ~x=3~. L'autre côté mesure alors ~9/3=3~ m. **Le plus petit périmètre est ~12~ m, et l'enclos est alors un carré de côté ~3~ m.**

   c. On traduit la phrase par une inéquation.

      Le périmètre doit être au plus égal à ~20~ m. On divise par ~2~, qui est positif, puis on compare à zéro. Chaque ligne équivaut à la précédente :

      $$\begin{align*} 2\left(x+\dfrac{9}{x}\right) &\leqslant 20 \\ x+\dfrac{9}{x} &\leqslant 10 \\ x+\dfrac{9}{x}-10 &\leqslant 0 \\ \dfrac{x^2-10x+9}{x} &\leqslant 0 \end{align*}$$

   d. On développe :

      $$\begin{align*} (x-1)(x-9) &= x^2-9x-x+9 \\ &= x^2-10x+9 \end{align*}$$

      On cherche donc les nombres ~x>0~ tels que $\dfrac{(x-1)(x-9)}{x}\leqslant0$. Comme ~x>0~, ce quotient a le même signe que ~(x-1)(x-9)~. On dresse le tableau de signes de ce produit pour ~x>0~. Le facteur ~x-1~ est positif après ~1~, et le facteur ~x-9~ est positif après ~9~.

      ```variation
      variable: x
      domain: 0, 1, 9, +inf

      sign: x-1
        0,1: -
        1: z
        1,9: +
        9,+inf: +

      sign: x-9
        0,1: -
        1,9: -
        9: z
        9,+inf: +

      sign: (x-1)(x-9)
        0,1: +
        1: z
        1,9: -
        9: z
        9,+inf: +
      ```

      Les nombres ~1~ et ~9~ sont compris, car le produit y est nul. **Les longueurs possibles sont les nombres de l'intervalle $[1\,;9]$ : le côté mesure entre ~1~ m et ~9~ m.** Vérification : pour ~x=1~, l'autre côté mesure ~9~ m, et ~2*(1+9)=20~.

6.
   a. Première pesée : le poids de ~1~ kg est du côté du bras ~a~, et la farine est du côté du bras ~b~. On note ~m~ la masse de farine, en kg. L'équilibre donne $1\times a=m\times b$. Comme ~b~ n'est pas nul, $m=\dfrac{a}{b}$. **Le client reçoit $\dfrac{a}{b}$ kg.** À la seconde pesée, les rôles de ~a~ et de ~b~ sont échangés : **il reçoit $\dfrac{b}{a}$ kg**.
   b. On calcule ~25/20=1.25~ et ~20/25=0.8~. Le total est ~1.25+0.8=2.05~. **Le client reçoit ~2.05~ kg**, soit ~50~ g de plus que prévu.
   c. Le nombre $\dfrac{b}{a}$ est l'inverse de $\dfrac{a}{b}$. La masse totale, en kg, est donc :

      $$\dfrac{a}{b}+\dfrac{b}{a}=S\left(\dfrac{a}{b}\right)$$

      Les longueurs sont strictement positives, donc $\dfrac{a}{b}>0$. D'après la question 2), ce total est au moins égal à ~2~. **Le client ne reçoit jamais moins de ~2~ kg.** Il reçoit exactement ~2~ kg quand $\dfrac{a}{b}=1$, c'est-à-dire **seulement quand ~a=b~**. Si les bras sont inégaux, c'est le marchand qui perd.

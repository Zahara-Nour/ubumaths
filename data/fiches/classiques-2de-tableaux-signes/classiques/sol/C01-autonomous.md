L'idée : pour comparer deux nombres, on étudie le signe de leur différence. Ici, chaque différence est un quotient dont on connait le signe.

1.
   a. Par exemple, $S\left(\dfrac{1}{2}\right)=\dfrac{1}{2}+2=\dfrac{5}{2}$, $S(1)=1+1=2$ et $S(4)=4+\dfrac{1}{4}=\dfrac{17}{4}$. **La plus petite valeur semble être ~2~, atteinte en ~1~.** Pour le démontrer, on étudie le signe de $S(x)-2$ :

      $$\begin{align*} S(x)-2 &= x+\dfrac{1}{x}-2 \\ &= \dfrac{x^2+1-2x}{x} \\ &= \dfrac{x^2-2x+1}{x} \\ &= \dfrac{(x-1)^2}{x} \end{align*}$$

      Un carré est positif ou nul, et ~x>0~. Le quotient est donc positif ou nul : $S(x)\geqslant2$ pour tout ~x>0~. Il est nul seulement quand ~x-1=0~, c'est-à-dire ~x=1~. **Le minimum de $S$ sur $]0\,;+\infty[$ est ~2~, atteint en ~1~.**

   b. On essaie : $S(-1)=-1-1=-2$ et $S(-2)=-2-\dfrac{1}{2}=-\dfrac{5}{2}$. Il semble que $S(x)\leqslant-2$. On étudie donc le signe de $S(x)+2$ :

      $$\begin{align*} S(x)+2 &= x+\dfrac{1}{x}+2 \\ &= \dfrac{x^2+2x+1}{x} \\ &= \dfrac{(x+1)^2}{x} \end{align*}$$

      Un carré est positif ou nul, mais cette fois ~x<0~. Le quotient est donc négatif ou nul. **Pour tout ~x<0~, on a $S(x)\leqslant-2$**, avec égalité seulement pour ~x=-1~.

      Le nombre ~x~ est soit strictement positif, soit strictement négatif. Donc $S(x)$ est soit au moins égal à ~2~, soit au plus égal à ~-2~. **$S$ ne prend aucune valeur dans l'intervalle $]-2\,;2[$.**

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

2. On développe d'abord le produit proposé :

   $$\begin{align*} (2x-1)(x-2) &= 2x^2-4x-x+2 \\ &= 2x^2-5x+2 \end{align*}$$

   On compare à zéro. On met tout sur le dénominateur ~2x~, qui n'est pas nul :

   $$\begin{align*} S(x)-\dfrac{5}{2} &= x+\dfrac{1}{x}-\dfrac{5}{2} \\ &= \dfrac{2x^2}{2x}+\dfrac{2}{2x}-\dfrac{5x}{2x} \\ &= \dfrac{2x^2-5x+2}{2x} \\ &= \dfrac{(2x-1)(x-2)}{2x} \end{align*}$$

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

   Parmi les nombres strictement positifs, ceux qui conviennent sont compris entre $\dfrac{1}{2}$ et ~2~. Ces deux bornes sont inverses l'une de l'autre.

3.
   a. L'aire est le produit des deux côtés, donc l'autre côté mesure $\dfrac{9}{x}$ m. **Le périmètre est égal à $2\left(x+\dfrac{9}{x}\right)$ mètres.** Pour ~x=3~, l'enclos est un carré, et $x+\dfrac{9}{x}$ vaut ~3+3=6~. On compare donc à ~6~ :

      $$\begin{align*} x+\dfrac{9}{x}-6 &= \dfrac{x^2+9-6x}{x} \\ &= \dfrac{x^2-6x+9}{x} \\ &= \dfrac{(x-3)^2}{x} \end{align*}$$

      Or $(x-3)^2\geqslant0$ et ~x>0~, donc ce quotient est positif ou nul. On en déduit $x+\dfrac{9}{x}\geqslant6$. On multiplie par ~2~, qui est positif : le périmètre est au moins égal à ~12~ m. Il y a égalité seulement quand ~x-3=0~, c'est-à-dire ~x=3~. L'autre côté mesure alors ~9/3=3~ m. **Le plus petit périmètre est ~12~ m, et l'enclos est alors un carré de côté ~3~ m.**

   b. On traduit la phrase par une inéquation.

      Le périmètre doit être au plus égal à ~20~ m. On divise par ~2~, qui est positif, puis on compare à zéro. Chaque ligne équivaut à la précédente :

      $$\begin{align*} 2\left(x+\dfrac{9}{x}\right) &\leqslant 20 \\ x+\dfrac{9}{x} &\leqslant 10 \\ x+\dfrac{9}{x}-10 &\leqslant 0 \\ \dfrac{x^2-10x+9}{x} &\leqslant 0 \end{align*}$$

      On développe le produit proposé :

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

4.
   a. Première pesée : le poids de ~1~ kg est du côté du bras ~a~, et la farine est du côté du bras ~b~. On note ~m~ la masse de farine, en kg. L'équilibre donne $1\times a=m\times b$, donc $m=\dfrac{a}{b}$. À la seconde pesée, les rôles de ~a~ et de ~b~ sont échangés : le client reçoit $\dfrac{b}{a}$ kg.

      Avec ~a=25~ et ~b=20~, on calcule ~25/20=1.25~ et ~20/25=0.8~. Le total est ~1.25+0.8=2.05~. **Le client reçoit ~2.05~ kg.**

   b. Le nombre $\dfrac{b}{a}$ est l'inverse de $\dfrac{a}{b}$. La masse totale, en kg, est donc :

      $$\dfrac{a}{b}+\dfrac{b}{a}=S\left(\dfrac{a}{b}\right)$$

      Les longueurs sont strictement positives, donc $\dfrac{a}{b}>0$. D'après la question 1) a), ce total est au moins égal à ~2~. **Le client n'est jamais perdant.** Il reçoit exactement ~2~ kg quand $\dfrac{a}{b}=1$, c'est-à-dire **seulement quand ~a=b~**.

   c. On développe le produit :

      $$\begin{align*} (a+b)\left(\dfrac{1}{a}+\dfrac{1}{b}\right) &= \dfrac{a}{a}+\dfrac{a}{b}+\dfrac{b}{a}+\dfrac{b}{b} \\ &= 2+\dfrac{a}{b}+\dfrac{b}{a} \end{align*}$$

      D'après la question b), $\dfrac{a}{b}+\dfrac{b}{a}\geqslant2$. Le produit est donc au moins égal à ~2+2=4~. **On a bien démontré l'inégalité.** Il y a égalité seulement quand ~a=b~.

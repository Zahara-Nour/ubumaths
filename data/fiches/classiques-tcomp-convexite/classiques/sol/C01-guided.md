On cumule les niveaux de vie pour tracer la courbe. Sa forme s'explique par ses pentes, puis on la remplace par une fonction convexe, plus facile à étudier.

1.
   a. Les dixièmes ont le même effectif. On ajoute donc les niveaux de vie des premiers dixièmes et on divise par $308\,970$. Pour ~x=0.2~ :

      $$y=\dfrac{9\,960+15\,890}{308\,970}=\dfrac{25\,850}{308\,970}\approx0.084$$

      On continue de la même façon :

      | $x$ | Somme cumulée | $y$ |
      | --- | --- | --- |
      | $0.2$ | $25\,850$ | $0.084$ |
      | $0.4$ | $67\,680$ | $0.219$ |
      | $0.5$ | $92\,990$ | $0.301$ |
      | $0.6$ | $121\,280$ | $0.393$ |
      | $0.8$ | $188\,990$ | $0.612$ |
      | $0.9$ | $232\,000$ | $0.751$ |

      Pour ~x=0~, on ne compte personne : **~y=0~**. Pour ~x=1~, on compte toute la population : **~y=1~**.

   b. Pour ~x=0.5~, on lit ~y=0.301~ : **la moitié la plus modeste détient environ ~30.1~ % de la somme des niveaux de vie**. Les neuf premiers dixièmes en détiennent ~75.1~ %. Or ~100-75.1=24.9~ : **le dixième le plus aisé en détient environ ~24.9~ %**, soit près d'un quart.
   c. On place les onze points et on trace les dix segments. La droite en pointillé est celle de la question suivante.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      repere: orthonormé
      f(x) = x   gris pointillé
      données: (0 ; 0) ; (0.1 ; 0.032) ; (0.2 ; 0.084) ; (0.3 ; 0.146) ; (0.4 ; 0.219) ; (0.5 ; 0.301) ; (0.6 ; 0.393) ; (0.7 ; 0.495) ; (0.8 ; 0.612) ; (0.9 ; 0.751) ; (1 ; 1)   bleu
      taille: grande
      description: La ligne brisée bleue relie onze points, du point (0 ; 0) au point (1 ; 1). Elle monte de plus en plus vite et reste sous la droite d'équation y = x, en gris pointillé.
      ```

   d. Si tous avaient le même niveau de vie, une part ~x~ de la population détiendrait exactement la part ~x~ de la somme. **La courbe serait le segment d'équation ~y=x~**, de $(0\,;0)$ à $(1\,;1)$.

2.
   a. La moyenne est $\dfrac{308\,970}{10}=30\,897$ : **le niveau de vie moyen est $30\,897$ €**. On note ~v~ le niveau de vie moyen d'un dixième. Son segment avance de ~0.1~ et monte de $\dfrac{v}{308\,970}$, la part de ce dixième. Sa pente est donc :

      $$\dfrac{v}{308\,970\times0.1}=\dfrac{v}{30\,897}$$

      **C'est bien le quotient du niveau de vie moyen du dixième par la moyenne générale.**

   b. Les deux pentes sont :

      $$\dfrac{9\,960}{30\,897}\approx0.32\text{ et }\dfrac{76\,970}{30\,897}\approx2.49$$

      Le niveau de vie moyen des ~10~ % les plus modestes est environ **~32~ % de la moyenne**. Celui des ~10~ % les plus aisés est environ **~2.5~ fois la moyenne**.

   c. Les dixièmes sont rangés du plus modeste au plus aisé : leurs niveaux de vie moyens augmentent. On les divise tous par le même nombre positif, $30\,897$, donc **les pentes augmentent aussi**. La ligne monte de plus en plus vite : **elle a l'allure de la courbe d'une fonction convexe**, dont la dérivée est croissante.
   d. La pente dépasse ~1~ quand le niveau de vie moyen du dixième dépasse $30\,897$ €. Le 6e dixième est en dessous ($28\,290$ €) et le 7e au-dessus ($31\,670$ €). **C'est le 7e dixième** : jusqu'au 6e, les dixièmes ont un niveau de vie inférieur à la moyenne ; à partir du 7e, il est supérieur.

3.
   a. On a $L(0)=0\times e^{-1}=0$ et $L(1)=1\times e^0=1$. Donc **~L(0)=0~ et ~L(1)=1~**. C'est nécessaire : une part nulle de la population détient une part nulle de la somme, et la population entière détient la somme entière.
   b. On dérive un produit. La dérivée de $x\mapsto e^{x-1}$ est elle-même, donc :

      $$\begin{align*} L'(x) &= 1\times e^{x-1}+x\,e^{x-1} \\ &= (1+x)e^{x-1} \end{align*}$$

      De même :

      $$\begin{align*} L''(x) &= 1\times e^{x-1}+(1+x)e^{x-1} \\ &= (2+x)e^{x-1} \end{align*}$$

      Pour ~x~ dans $[0\,;1]$, on a ~1+x>0~, ~2+x>0~ et ~e^(x-1)>0~. Donc $L'(x)>0$ et $L''(x)>0$ : **~L~ est strictement croissante et convexe sur $[0\,;1]$**.

   c. Les points ~O~ et ~A~ sont sur la courbe de ~L~, d'après la question 3) a). Le segment $[OA]$ est donc une corde, portée par la droite d'équation ~y=x~. La courbe d'une fonction convexe est sous ses cordes. Donc, **pour tout ~x~ de $[0\,;1]$, ~L(x)<=x~**.

      En mots : **les plus modestes détiennent toujours une part de la somme inférieure ou égale à leur part dans la population**.

      On a seulement utilisé la convexité et les valeurs en ~0~ et en ~1~. **Le résultat est donc vrai pour toute fonction convexe qui vaut ~0~ en ~0~ et ~1~ en ~1~.**

   d. On compare les données et le modèle :

      | $x$ | Données | $L(x)$ |
      | --- | --- | --- |
      | $0.2$ | $0.084$ | $0.090$ |
      | $0.5$ | $0.301$ | $0.303$ |
      | $0.6$ | $0.393$ | $0.402$ |
      | $0.8$ | $0.612$ | $0.655$ |
      | $0.9$ | $0.751$ | $0.814$ |

      Jusqu'à ~x=0.6~, l'écart est inférieur à ~0.01~ : le modèle est bon. Il s'éloigne ensuite des données. Pour le dixième le plus aisé, il donne ~1-0.814=0.186~, soit ~18.6~ %, au lieu de ~24.9~ %. **Le modèle convient mal pour les plus aisés : il sous-estime leur part.**

4.
   a. La fonction $L'$ est continue sur $[0\,;1]$, car elle est dérivable. Elle est strictement croissante, car $L''(x)>0$. De plus, $L'(0)=e^{-1}\approx0.37$ et $L'(1)=2$, donc ~1~ est compris entre $L'(0)$ et $L'(1)$. D'après le théorème des valeurs intermédiaires (cas strictement monotone), **l'équation $L'(x)=1$ a une unique solution ~c~ dans $[0\,;1]$**.
   b. À la calculatrice, $L'(0.557)\approx0.9998$ et $L'(0.558)\approx1.0014$. Donc **~0.557<c<0.558~**.

      Une personne de rang ~c~ a exactement le niveau de vie moyen. Comme $L'$ est croissante, les personnes de rang inférieur sont sous la moyenne. **Selon ce modèle, environ ~56~ % de la population a un niveau de vie inférieur à la moyenne.** C'est du même ordre que dans les données, où les six premiers dixièmes sont sous la moyenne.

   c. On a $d'(x)=1-L'(x)$. Comme $L'$ est strictement croissante et $L'(c)=1$, on a $d'(x)>0$ si ~x<c~ et $d'(x)<0$ si ~x>c~. Donc **~d~ est croissante sur $[0\,;c]$ et décroissante sur $[c\,;1]$. L'écart est le plus grand pour ~x=c~.**
   d. L'égalité $L'(c)=1$ s'écrit $(1+c)e^{c-1}=1$, donc $e^{c-1}=\dfrac{1}{c+1}$. On remplace :

      $$\begin{align*} d(c) &= c-c\,e^{c-1} \\ &= c-\dfrac{c}{c+1} \\ &= \dfrac{c^2+c-c}{c+1} \end{align*}$$

      Donc **$d(c)=\dfrac{c^2}{c+1}$**. Avec ~c~ entre ~0.557~ et ~0.558~, on trouve **$d(c)\approx0.20$**.

      Les personnes au-dessus de la moyenne forment la part ~1-c~ de la population. Elles détiennent la part ~1-L(c)~ de la somme. À égalité, elles en détiendraient ~1-c~. Elles ont donc en trop :

      $$(1-L(c))-(1-c)=c-L(c)=d(c)$$

      **Il faudrait transférer environ ~20~ % de la somme des niveaux de vie**, des personnes au-dessus de la moyenne vers les autres.

      Sur la figure, l'écart est la distance entre ~P~, sur la courbe, et ~Q~, sur la droite d'équation ~y=x~. En ~P~, la tangente a pour pente ~1~ : elle est parallèle à cette droite.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      repere: orthonormé
      f(x) = x   gris pointillé
      L(x) = x*e^(x-1) sur [0 ; 1]   bleu
      t(x) = x-0.1993 sur [0.2 ; 1]   orange
      points: P(0.557 ; 0.358), Q(0.557 ; 0.557)
      taille: grande
      description: La courbe du modèle L, en bleu, va du point (0 ; 0) au point (1 ; 1) sous la droite d'équation y = x, en gris pointillé. Au point P d'abscisse 0.557, sa tangente, en orange, est parallèle à cette droite. Le point Q est sur la droite, juste au-dessus de P.
      ```

5.
   a. On a $h'(x)=e^{x-1}$, donc $h(1)=e^0=1$ et ~h'(1)=1~. La tangente a pour équation ~y=1*(x-1)+1~, c'est-à-dire **~y=x~**. De plus, $h''(x)=e^{x-1}>0$ : ~h~ est convexe sur $\mathbb{R}$, donc sa courbe est au-dessus de ses tangentes. **Pour tout réel ~x~, ~e^(x-1)>=x~.**
   b. Soit ~x~ dans $[0\,;1]$. On multiplie l'inégalité précédente par ~x~, qui est positif : ~x e^(x-1)>=x^2~. Donc **~L(x)>=M(x)~ sur $[0\,;1]$**.

      Pour chaque ~x~, les plus modestes détiennent avec ~M~ une part plus petite ou égale. **La répartition du pays B, donnée par ~M~, est la plus inégalitaire.**

   c. On a $N(0)=0$ et $N(1)=\dfrac{1+1}{2}=1$. On dérive deux fois :

      $$N'(x)=\dfrac{1+4x^3}{2}\text{ et }N''(x)=6x^2$$

      Pour ~x~ dans $[0\,;1]$, $N'(x)>0$ et $N''(x)\geqslant 0$ : **~N~ est croissante et convexe**. On calcule la différence :

      $$\begin{align*} N(x)-M(x) &= \dfrac{x+x^4-2x^2}{2} \\ &= \dfrac{x}{2}\left(x^3-2x+1\right) \end{align*}$$

      On développe l'autre produit :

      $$\begin{align*} (x-1)(x^2+x-1) &= x^3+x^2-x-x^2-x+1 \\ &= x^3-2x+1 \end{align*}$$

      Donc **$N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$**.

   d. Le trinôme ~x^2+x-1~ a pour discriminant ~1+4=5~. Ses racines sont $\dfrac{-1-\sqrt{5}}{2}$, qui est négative, et $r=\dfrac{\sqrt{5}-1}{2}\approx0.618$. Il est donc négatif sur $[0\,;r]$ et positif sur $[r\,;1]$. Or, sur $[0\,;1]$, $\dfrac{x}{2}\geqslant0$ et ~x-1<=0~. Donc :

      - **sur $[0\,;r]$, ~N(x)>=M(x)~** ;
      - **sur $[r\,;1]$, ~N(x)<=M(x)~**.

      Les courbes se coupent au point ~R~ d'abscisse ~r~.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      repere: orthonormé
      f(x) = x   gris pointillé
      M(x) = x^2 sur [0 ; 1]   bleu nom=M
      N(x) = (x+x^4)/2 sur [0 ; 1]   orange nom=N
      points: R(0.618 ; 0.382)
      taille: grande
      description: Les courbes de M, en bleu, et de N, en orange, vont du point (0 ; 0) au point (1 ; 1) sous la droite d'équation y = x, en gris pointillé. La courbe de N est au-dessus de celle de M jusqu'au point R d'abscisse 0.618, puis en dessous.
      ```

      La moitié la plus modeste détient ~M(0.5)=0.25~, soit ~25~ %, dans le pays B, et $N(0.5)\approx0.281$, soit ~28.1~ %, dans le pays C. Le dixième le plus aisé détient ~1-M(0.9)=0.19~, soit ~19~ %, dans le pays B, et $1-N(0.9)\approx0.222$, soit ~22.2~ %, dans le pays C.

      Dans le pays C, les plus modestes ont une plus grande part, mais les plus aisés aussi. **On ne peut pas dire quel pays est le plus inégalitaire : cela dépend de la partie de la population que l'on regarde.**

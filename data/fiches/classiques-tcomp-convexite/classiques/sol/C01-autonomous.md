On cumule les niveaux de vie pour tracer la courbe. Sa forme s'explique par ses pentes, puis on la remplace par une fonction convexe, plus facile à étudier.

1. Les dixièmes ont le même effectif. On ajoute donc les niveaux de vie des premiers dixièmes et on divise par $308\,970$ :

   | $x$ | Somme cumulée | $y$ |
   | --- | --- | --- |
   | $0.2$ | $25\,850$ | $0.084$ |
   | $0.4$ | $67\,680$ | $0.219$ |
   | $0.5$ | $92\,990$ | $0.301$ |
   | $0.6$ | $121\,280$ | $0.393$ |
   | $0.8$ | $188\,990$ | $0.612$ |
   | $0.9$ | $232\,000$ | $0.751$ |

   La courbe commence en $(0\,;0)$ et finit en $(1\,;1)$. La droite en pointillé sert à la fin de la question.

   ```courbe
   x: 0 ; 1
   y: 0 ; 1
   grille: 0.1 ; 0.1
   repere: orthonormé
   f(x) = x   gris pointillé
   données: (0 ; 0) ; (0.1 ; 0.032) ; (0.2 ; 0.084) ; (0.4 ; 0.219) ; (0.5 ; 0.301) ; (0.6 ; 0.393) ; (0.8 ; 0.612) ; (0.9 ; 0.751) ; (1 ; 1)   bleu
   taille: grande
   description: La ligne brisée bleue relie neuf points, du point (0 ; 0) au point (1 ; 1). Elle monte de plus en plus vite et reste sous la droite d'équation y = x, en gris pointillé.
   ```

   **La moitié la plus modeste détient environ ~30.1~ % de la somme.** Le dixième le plus aisé en détient ~1-0.751=0.249~, soit **environ ~24.9~ %** : presque autant, avec cinq fois moins de personnes.

   Si tous avaient le même niveau de vie, une part ~x~ de la population détiendrait la part ~x~ de la somme. **La courbe serait le segment d'équation ~y=x~**, de $(0\,;0)$ à $(1\,;1)$.

2. La moyenne des dix niveaux de vie est $\dfrac{308\,970}{10}=30\,897$ €. On note ~v~ le niveau de vie moyen d'un dixième. Son segment avance de ~0.1~ et monte de $\dfrac{v}{308\,970}$. Sa pente est donc :

   $$\dfrac{v}{308\,970\times0.1}=\dfrac{v}{30\,897}$$

   **C'est le quotient du niveau de vie moyen du dixième par la moyenne.** Par exemple, elle vaut environ ~0.32~ pour le 1er dixième et ~2.49~ pour le 10e.

   Les dixièmes sont rangés du plus modeste au plus aisé, donc les pentes augmentent d'un segment au suivant. **La ligne monte de plus en plus vite : elle a l'allure de la courbe d'une fonction convexe.**

   La pente dépasse ~1~ quand le niveau de vie moyen du dixième dépasse $30\,897$ €. Le 6e dixième est en dessous ($28\,290$ €) et le 7e au-dessus ($31\,670$ €). **C'est donc le 7e dixième** : à partir de lui, les dixièmes ont un niveau de vie supérieur à la moyenne.

3. On dérive deux fois, avec la dérivée d'un produit :

   $$\begin{align*} L'(x) &= e^{x-1}+x\,e^{x-1}=(1+x)e^{x-1} \\ L''(x) &= e^{x-1}+(1+x)e^{x-1}=(2+x)e^{x-1} \end{align*}$$

   Sur $[0\,;1]$, ~1+x~, ~2+x~ et ~e^(x-1)~ sont strictement positifs, donc $L'(x)>0$ et $L''(x)>0$ : **~L~ est croissante et convexe**.

   De plus, ~L(0)=0~ et ~L(1)=1~. Les points $(0\,;0)$ et $(1\,;1)$ sont sur la courbe, et la corde qui les joint est portée par la droite d'équation ~y=x~. La courbe d'une fonction convexe est sous ses cordes, donc **~L(x)<=x~ sur $[0\,;1]$**. En mots : les plus modestes détiennent toujours une part de la somme inférieure ou égale à leur part dans la population.

   On compare les données et le modèle :

   | $x$ | Données | $L(x)$ |
   | --- | --- | --- |
   | $0.2$ | $0.084$ | $0.090$ |
   | $0.4$ | $0.219$ | $0.220$ |
   | $0.5$ | $0.301$ | $0.303$ |
   | $0.6$ | $0.393$ | $0.402$ |
   | $0.8$ | $0.612$ | $0.655$ |
   | $0.9$ | $0.751$ | $0.814$ |

   Jusqu'à ~x=0.6~, l'écart est inférieur à ~0.01~ : le modèle est bon. Pour le dixième le plus aisé, il donne ~1-0.814=0.186~, soit ~18.6~ %, au lieu de ~24.9~ %. **Le modèle convient mal pour les plus aisés : il sous-estime leur part.**

4. La fonction $L'$ est dérivable, donc continue sur $[0\,;1]$. Elle est strictement croissante, car $L''(x)>0$. De plus, $L'(0)=e^{-1}\approx0.37$ et $L'(1)=2$, donc ~1~ est compris entre $L'(0)$ et $L'(1)$. D'après le théorème des valeurs intermédiaires (cas strictement monotone), **l'équation $L'(x)=1$ a une unique solution ~c~ dans $[0\,;1]$**.

   À la calculatrice, $L'(0.557)\approx0.9998$ et $L'(0.558)\approx1.0014$, donc **~0.557<c<0.558~**. Une personne de rang ~c~ a exactement le niveau de vie moyen. **Selon ce modèle, environ ~56~ % de la population a un niveau de vie inférieur à la moyenne.**

   On note ~d(x)=x-L(x)~. Alors $d'(x)=1-L'(x)$. Comme $L'$ est strictement croissante et $L'(c)=1$, on a $d'(x)>0$ si ~x<c~ et $d'(x)<0$ si ~x>c~. Donc ~d~ est croissante sur $[0\,;c]$, puis décroissante sur $[c\,;1]$ : **l'écart est maximal pour ~x=c~**.

   L'égalité $L'(c)=1$ donne $e^{c-1}=\dfrac{1}{c+1}$. Donc :

   $$d(c)=c-\dfrac{c}{c+1}=\dfrac{c^2}{c+1}$$

   Avec ~c~ entre ~0.557~ et ~0.558~, on trouve **$d(c)\approx0.20$**.

   Les personnes dont le niveau de vie dépasse la moyenne forment la part ~1-c~ de la population et détiennent la part ~1-L(c)~ de la somme. À égalité, elles en détiendraient ~1-c~. Elles ont donc en trop :

   $$(1-L(c))-(1-c)=c-L(c)=d(c)$$

   **Il faudrait leur prendre environ ~20~ % de la somme des niveaux de vie, et les donner aux autres, pour que tous aient le même niveau de vie.** Sur la figure, l'écart est la distance entre ~P~ et ~Q~. En ~P~, la tangente a pour pente ~1~ : elle est parallèle à la droite d'équation ~y=x~.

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

5. On calcule la différence, puis on développe l'autre produit :

   $$\begin{align*} N(x)-M(x) &= \dfrac{x+x^4-2x^2}{2} \\ &= \dfrac{x}{2}\left(x^3-2x+1\right) \end{align*}$$

   $$\begin{align*} (x-1)(x^2+x-1) &= x^3+x^2-x-x^2-x+1 \\ &= x^3-2x+1 \end{align*}$$

   Donc **$N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$**.

   Le trinôme ~x^2+x-1~ a pour discriminant ~5~. Ses racines sont $\dfrac{-1-\sqrt{5}}{2}$, qui est négative, et $r=\dfrac{\sqrt{5}-1}{2}\approx0.618$. Il est donc négatif sur $[0\,;r]$ et positif sur $[r\,;1]$. Or, sur $[0\,;1]$, $\dfrac{x}{2}\geqslant0$ et ~x-1<=0~. **La courbe de ~N~ est donc au-dessus de celle de ~M~ sur $[0\,;r]$ et en dessous sur $[r\,;1]$.** Elles se coupent au point ~R~ d'abscisse ~r~, et aux deux extrémités.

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

   On compare les parts détenues :

   | Part détenue | Pays B | Pays C |
   | --- | --- | --- |
   | Moitié la plus modeste | $25$ % | $28.1$ % |
   | Dixième le plus aisé | $19$ % | $22.2$ % |

   Dans le pays C, les plus modestes ont une plus grande part, mais les plus aisés aussi. **On ne peut pas dire quel pays est le plus inégalitaire : cela dépend de la partie de la population que l'on regarde.**

Plus la courbe de Lorenz est creusée sous la droite d'équation $y=x$, plus les revenus sont inégaux. L'indice de Gini mesure ce creux par une aire, donc par une intégrale.

1.
   a. La fonction $L$ est convexe sur $[0\,;1]$ : sa courbe est au-dessous de ses cordes. La corde qui joint les points $(0\,;0)$ et $(1\,;1)$ est portée par la droite d'équation $y=x$. **Donc $L(x)\leqslant x$ sur $[0\,;1]$.** Par exemple, les ~20~ % les plus modestes reçoivent au plus ~20~ % du revenu total.

   b. Le triangle situé sous la droite d'équation $y=x$ a pour aire $\dfrac{1\times1}{2}=\dfrac{1}{2}$. Comme $0\leqslant L(x)\leqslant x$, l'aire entre la droite et la courbe est l'aire du triangle moins l'aire sous la courbe : $\dfrac{1}{2}-\displaystyle\int_0^1 L(x)\,\mathrm{d}x$. On divise par $\dfrac{1}{2}$, c'est-à-dire que l'on multiplie par $2$ :

      $$\begin{align*} G &= 2\left(\dfrac{1}{2}-\displaystyle\int_0^1 L(x)\,\mathrm{d}x\right) \\ &= 1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x \end{align*}$$

      **La formule est démontrée.**

   c. L'indice $G$ est le quotient de deux aires : il est positif. La fonction $L$ est positive, donc son intégrale aussi, et $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x\leqslant1$. **Donc $0\leqslant G\leqslant1$.**

      Si tous les habitants ont le même revenu, la part $x$ de la population reçoit la part $x$ du revenu : **$L(x)=x$ et $G=0$**. Plus la courbe est creusée, plus $G$ est proche de $1$.

2.
   a. Une primitive de $x\mapsto x^n$ est $x\mapsto\dfrac{x^{n+1}}{n+1}$. Donc :

      $$\displaystyle\int_0^1 x^n\,\mathrm{d}x=\left[\dfrac{x^{n+1}}{n+1}\right]_0^1=\dfrac{1}{n+1}$$

      D'où :

      $$G=1-\dfrac{2}{n+1}=\dfrac{n+1-2}{n+1}=\dfrac{n-1}{n+1}$$

      **Donc $G=\dfrac{n-1}{n+1}$.** Pour $n=2$, **$G=\dfrac{1}{3}$** ; pour $n=3$, **$G=\dfrac{1}{2}$**.

   b. On a $G=1-\dfrac{2}{n+1}$ et $\dfrac{2}{n+1}$ tend vers $0$. **Donc $G$ tend vers $1$.**

      Pour $n=20$, $L(0.9)=0.9^{20}\approx0.12$. **Les ~90~ % les plus modestes reçoivent environ ~12~ % du revenu total**, et les ~10~ % les plus aisés, environ ~88~ %. Quand $G$ s'approche de $1$, une part infime de la population reçoit presque tout.

   c. On dérive le produit $(x-1)\times\mathrm{e}^{x-1}$. La dérivée de $x\mapsto\mathrm{e}^{x-1}$ est elle-même :

      $$1\times\mathrm{e}^{x-1}+(x-1)\,\mathrm{e}^{x-1}=x\,\mathrm{e}^{x-1}$$

      **On retrouve $L(x)$ : c'est bien une primitive de $L$.** Donc :

      $$\begin{align*} \displaystyle\int_0^1 x\,\mathrm{e}^{x-1}\,\mathrm{d}x &= \left[(x-1)\,\mathrm{e}^{x-1}\right]_0^1 \\ &= 0-(-1)\times\mathrm{e}^{-1}=\dfrac{1}{\mathrm{e}} \end{align*}$$

      **L'indice est $G=1-\dfrac{2}{\mathrm{e}}\approx0.264$.**

3.
   a. Chaque trapèze a pour largeur ~0.1~, et son aire est la largeur multipliée par la moyenne des deux hauteurs. Dans la somme, chaque valeur intermédiaire sert deux fois, et compte donc une fois entière. Les valeurs extrêmes, $0$ et $1$, comptent pour moitié. La somme des neuf valeurs intermédiaires est ~3.033~. L'aire est :

      $$0.1\times\left(\dfrac{0+1}{2}+3.033\right)=0.1\times3.533=0.3533$$

      D'où $G\approx1-2\times0.3533=0.2934$. **L'indice est environ ~0.293~.**

   b. La fonction $L$ est convexe : ses cordes sont au-dessus de sa courbe. L'aire sous la ligne brisée est donc plus grande que l'aire sous la courbe. Comme $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x$, une intégrale trop grande donne un indice trop petit. **La valeur trouvée est trop petite.**

   c. On garde les abscisses $0$, ~0.2~, ~0.4~, ~0.6~, ~0.8~ et $1$. La largeur est ~0.2~ :

      $$0.2\times\left(\dfrac{0+1}{2}+0.084+0.219+0.393+0.612\right)$$

      On trouve $0.2\times1.808=0.3616$, d'où $G\approx1-0.7232$, c'est-à-dire **$G\approx0.277$**.

      Avec moins de trapèzes, les cordes sont encore plus loin de la courbe : l'indice est encore plus sous-estimé. **On trouve bien un nombre plus petit que ~0.293~ : c'est cohérent.**

   d. Le modèle donne $G\approx0.264$, alors que l'indice réel est supérieur à ~0.293~. **Le modèle est donc plus égalitaire que la France de 2024.**

4.
   a. Notons $R$ le revenu total. La part $x$ la plus modeste recevait $L(x)\times R$. Après le prélèvement, il lui reste $(1-t)L(x)\times R$. La somme prélevée est $t\times R$ ; partagée en parts égales, elle rapporte $x\times t\times R$ à cette part $x$ de la population.

      Le revenu total ne change pas : tout ce qui est prélevé est redistribué. Le classement des habitants ne change pas non plus : chacun garde la même proportion de son revenu, puis reçoit la même somme. On divise donc par $R$ : **$K(x)=(1-t)L(x)+tx$**.

   b. On calcule :

      $$\begin{align*} x-K(x) &= x-tx-(1-t)L(x) \\ &= (1-t)x-(1-t)L(x) \\ &= (1-t)\left(x-L(x)\right) \end{align*}$$

      Si $F$ est une primitive de $x\mapsto x-L(x)$, alors $(1-t)F$ est une primitive de $x\mapsto x-K(x)$. L'aire entre la droite et la courbe est donc multipliée par $1-t$. L'aire du triangle ne change pas. **Le nouvel indice est $(1-t)G$.**

   c. On résout $(1-t)\times0.5=0.3$ : $1-t=0.6$, donc **$t=0.4$**. Il faut prélever ~40~ % de chaque revenu. L'indice baisse lui aussi de ~40~ %. Un taux unique réduit donc les inégalités, dès que la somme est redistribuée en parts égales.

5.
   a. On a $N(0)=0$ et $N(1)=\dfrac{1+2}{3}=1$. Pour tout $x$ de $[0\,;1]$ :

      $$N'(x)=\dfrac{1+6x^2}{3} \text{ et } N''(x)=\dfrac{12x}{3}=4x$$

      La dérivée est strictement positive : **$N$ est croissante**. La dérivée seconde est positive : **$N$ est convexe**.

      D'après la question 2), avec $n=2$, l'indice du pays B est $\dfrac{1}{3}$. Pour le pays C :

      $$\begin{align*} \displaystyle\int_0^1 N(x)\,\mathrm{d}x &= \left[\dfrac{1}{3}\left(\dfrac{x^2}{2}+\dfrac{x^4}{2}\right)\right]_0^1 \\ &= \dfrac{1}{3} \end{align*}$$

      Son indice est $1-\dfrac{2}{3}=\dfrac{1}{3}$. **Les deux pays ont le même indice de Gini, $\dfrac{1}{3}$.**

   b. On réduit au même dénominateur :

      $$\begin{align*} N(x)-M(x) &= \dfrac{x+2x^3-3x^2}{3} \\ &= \dfrac{x(2x^2-3x+1)}{3} \end{align*}$$

      Or $(2x-1)(x-1)=2x^2-3x+1$. **L'égalité est vérifiée.** Sur $[0\,;1]$, on a $x\geqslant0$ et $x-1\leqslant0$. Le signe est donc l'opposé de celui de $2x-1$. **La courbe de $N$ est au-dessus de celle de $M$ sur $\left[0\,;\dfrac{1}{2}\right]$, et au-dessous sur $\left[\dfrac{1}{2}\,;1\right]$.** Les deux courbes se coupent aux abscisses $0$, $\dfrac{1}{2}$ et $1$.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      repere: orthonormé
      e(x) = x   gris pointillé
      M(x) = x^2   bleu   nom=M
      N(x) = (x + 2*x^3)/3   orange   nom=N
      taille: grande
      description: La droite d'équation y = x en pointillé, et les courbes de M en bleu et de N en orange. Les deux courbes se coupent au point d'abscisse 0.5. Avant, la courbe de N est au-dessus ; après, elle est au-dessous.
      ```

   c. Les ~20~ % les plus modestes reçoivent la part $M(0.2)$ ou $N(0.2)$, et la moitié la plus modeste, $M(0.5)$ ou $N(0.5)$. Les ~10~ % les plus aisés reçoivent ce qui ne va pas aux ~90~ % les plus modestes : $1-M(0.9)$ ou $1-N(0.9)$.

      | Part du revenu | Pays B | Pays C |
      | --- | --- | --- |
      | ~20~ % les plus modestes | $4$ % | $7.2$ % |
      | moitié la plus modeste | $25$ % | $25$ % |
      | ~10~ % les plus aisés | $19$ % | $21.4$ % |

      **Dans le pays C, les plus modestes et les plus aisés reçoivent une part plus grande ; entre les deux, le milieu de la population reçoit moins.** L'indice est le même, mais les deux sociétés sont différentes : un seul nombre ne remplace pas la courbe.

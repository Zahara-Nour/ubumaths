Plus la courbe de Lorenz est creusée sous la droite d'équation $y=x$, plus les revenus sont inégaux. L'indice de Gini mesure ce creux par une aire, donc par une intégrale.

1. La fonction $L$ est convexe sur $[0\,;1]$ : sa courbe est au-dessous de ses cordes. La corde qui joint les points $(0\,;0)$ et $(1\,;1)$ est portée par la droite d'équation $y=x$. **Donc $L(x)\leqslant x$ sur $[0\,;1]$.**

   Le triangle situé sous cette droite a pour aire $\dfrac{1}{2}$. L'aire entre la droite et la courbe est l'aire du triangle moins l'aire sous la courbe. On divise par $\dfrac{1}{2}$ :

   $$\begin{align*} G &= 2\left(\dfrac{1}{2}-\displaystyle\int_0^1 L(x)\,\mathrm{d}x\right) \\ &= 1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x \end{align*}$$

   **La formule est démontrée.** L'indice est un quotient de deux aires, donc $G\geqslant0$. La fonction $L$ est positive, donc son intégrale aussi, et $G\leqslant1$. **L'indice est compris entre $0$ et $1$.**

   $G=0$ signifie que l'aire entre la droite et la courbe est nulle. La courbe est alors confondue avec la droite : $L(x)=x$ pour tout $x$. **C'est l'égalité parfaite : tous les habitants ont le même revenu.**

2. Une primitive de $x\mapsto x^n$ est $x\mapsto\dfrac{x^{n+1}}{n+1}$, donc $\displaystyle\int_0^1 x^n\,\mathrm{d}x=\dfrac{1}{n+1}$. D'où :

   $$G=1-\dfrac{2}{n+1}=\dfrac{n-1}{n+1}$$

   **Donc $G=\dfrac{n-1}{n+1}$.** Quand $n$ tend vers $+\infty$, $\dfrac{2}{n+1}$ tend vers $0$. **Donc $G$ tend vers $1$.**

   Pour $n=20$, par exemple, les ~90~ % les plus modestes ne reçoivent que $0.9^{20}\approx0.12$, soit environ ~12~ % du revenu total. **À la limite, une part infime de la population reçoit presque tout.**

3. Chaque trapèze a pour largeur ~0.1~, et son aire est la largeur multipliée par la moyenne des deux hauteurs. Dans la somme, chaque valeur intermédiaire compte une fois entière, et les valeurs extrêmes, $0$ et $1$, pour moitié. La somme des neuf valeurs intermédiaires est ~3.033~. L'aire est :

   $$0.1\times\left(\dfrac{0+1}{2}+3.033\right)=0.3533$$

   D'où $G\approx1-2\times0.3533=0.2934$. **L'indice est environ ~0.293~.**

   La fonction $L$ est convexe : ses cordes sont au-dessus de sa courbe. Les trapèzes donnent donc une intégrale trop grande. **La valeur trouvée pour $G$ est trop petite.**

   Avec ~5~ trapèzes de largeur ~0.2~, l'aire est :

   $$0.2\times\left(\dfrac{0+1}{2}+0.084+0.219+0.393+0.612\right)$$

   On trouve ~0.3616~, d'où $G\approx1-0.7232$, c'est-à-dire **$G\approx0.277$**. Les cordes sont plus loin de la courbe, et l'indice est encore plus petit : c'est cohérent.

4. Notons $R$ le revenu total. Après le prélèvement, il reste $(1-t)L(x)\times R$ à la part $x$ la plus modeste. La somme prélevée, $t\times R$, est partagée en parts égales : cette part $x$ de la population en reçoit $x\times t\times R$. Le revenu total ne change pas. Le classement des habitants non plus, car chacun garde la même proportion de son revenu, puis reçoit la même somme. On divise par $R$ : **$K(x)=(1-t)L(x)+tx$**.

   Ainsi :

   $$\begin{align*} x-K(x) &= (1-t)x-(1-t)L(x) \\ &= (1-t)\left(x-L(x)\right) \end{align*}$$

   Si $F$ est une primitive de $x\mapsto x-L(x)$, alors $(1-t)F$ est une primitive de $x\mapsto x-K(x)$. L'aire entre la droite et la courbe est donc multipliée par $1-t$. **Le nouvel indice est $(1-t)G$.**

   On résout $(1-t)\times0.5=0.3$ : $1-t=0.6$, donc **$t=0.4$**. En prélevant ~40~ % de chaque revenu pour le redistribuer en parts égales, on fait baisser l'indice de ~40~ %.

5. D'après la question 2), avec $n=2$, l'indice du pays B est $\dfrac{1}{3}$. Pour le pays C :

   $$\begin{align*} \displaystyle\int_0^1 N(x)\,\mathrm{d}x &= \left[\dfrac{1}{3}\left(\dfrac{x^2}{2}+\dfrac{x^4}{2}\right)\right]_0^1 \\ &= \dfrac{1}{3} \end{align*}$$

   Son indice est $1-\dfrac{2}{3}$. **Les deux pays ont le même indice, $\dfrac{1}{3}$.**

   On étudie le signe de la différence. On factorise $2x^2-3x+1$, qui s'annule en $1$ et en $\dfrac{1}{2}$ :

   $$\begin{align*} N(x)-M(x) &= \dfrac{x(2x^2-3x+1)}{3} \\ &= \dfrac{x(2x-1)(x-1)}{3} \end{align*}$$

   Sur $[0\,;1]$, on a $x\geqslant0$ et $x-1\leqslant0$ : le signe est l'opposé de celui de $2x-1$. **La courbe de $N$ est au-dessus de celle de $M$ sur $\left[0\,;\dfrac{1}{2}\right]$, et au-dessous sur $\left[\dfrac{1}{2}\,;1\right]$.**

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

   Les ~10~ % les plus aisés reçoivent ce qui ne va pas aux ~90~ % les plus modestes : $1-M(0.9)$ ou $1-N(0.9)$.

   | Part du revenu | Pays B | Pays C |
   | --- | --- | --- |
   | ~20~ % les plus modestes | $4$ % | $7.2$ % |
   | ~10~ % les plus aisés | $19$ % | $21.4$ % |

   Dans le pays C, les deux extrémités reçoivent une part plus grande, et le milieu de la population reçoit moins. **Deux sociétés différentes peuvent donc avoir le même indice de Gini : un seul nombre ne remplace pas la courbe.**

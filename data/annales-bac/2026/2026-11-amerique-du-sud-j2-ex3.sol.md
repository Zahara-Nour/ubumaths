**Partie A**

1. On a $\lim\limits_{t\to+\infty}(-0{,}3t)=-\infty$ et $\lim\limits_{x\to-\infty}\mathrm{e}^x=0$. Par composition, $\lim\limits_{t\to+\infty}\mathrm{e}^{-0{,}3t}=0$. Le dénominateur $1+7\,\mathrm{e}^{-0{,}3t}$ tend donc vers $1$, et par quotient :

   $$\lim\limits_{t\to+\infty}f(t)=800.$$
2.
   1. On pose $u(t)=1+7\,\mathrm{e}^{-0{,}3t}$, qui ne s'annule pas. Alors :

      $$u'(t)=7\times(-0{,}3)\,\mathrm{e}^{-0{,}3t}=-2{,}1\,\mathrm{e}^{-0{,}3t}$$

      Comme $f=\dfrac{800}{u}$, on a $f'=-\dfrac{800\,u'}{u^2}$. Pour tout $t\geqslant0$ :

      $$\begin{array}{rcl}f'(t)&=&\dfrac{-800\times\left(-2{,}1\,\mathrm{e}^{-0{,}3t}\right)}{\left(1+7\,\mathrm{e}^{-0{,}3t}\right)^2}\\
      \;\\
      &=&\dfrac{1\,680\,\mathrm{e}^{-0{,}3t}}{\left(1+7\,\mathrm{e}^{-0{,}3t}\right)^2}.\end{array}$$
   2. Une exponentielle est strictement positive, et le carré du dénominateur aussi. Donc $f'(t)>0$ pour tout $t\geqslant0$ : la fonction $f$ est strictement croissante sur $[0\,;\,+\infty[$.
3. Soit $t\geqslant0$. Le nombre $1+7\,\mathrm{e}^{-0{,}3t}$ est strictement positif, donc on peut multiplier par ce nombre sans changer le sens :

   $$\begin{array}{rcl}f(t)>500&\iff&800>500\left(1+7\,\mathrm{e}^{-0{,}3t}\right)\\
   &\iff&300>3\,500\,\mathrm{e}^{-0{,}3t}\\
   &\iff&\mathrm{e}^{-0{,}3t}<\dfrac{3}{35}\end{array}$$

   La fonction $\ln$ est strictement croissante, donc cette inéquation équivaut à :

   $$-0{,}3t<\ln(3)-\ln(35)$$

   On divise par $-0{,}3$, qui est négatif, donc le sens change :

   $$t>\dfrac{\ln(35)-\ln(3)}{0{,}3}$$

   Ce nombre est positif, car $\ln(35)>\ln(3)$. L'ensemble des solutions positives est donc bien :

   $$\left]\dfrac{\ln(35)-\ln(3)}{0{,}3}\,;\,+\infty\right[.$$
4.
   1. La fonction $F$ est dérivable sur $[0\,;\,+\infty[$. La dérivée de $\ln(u)$ est $\dfrac{u'}{u}$, avec ici $u(t)=\mathrm{e}^{0{,}3t}+7$ et $u'(t)=0{,}3\,\mathrm{e}^{0{,}3t}$. Donc :

      $$F'(t)=\dfrac{8\,000}{3}\times\dfrac{0{,}3\,\mathrm{e}^{0{,}3t}}{\mathrm{e}^{0{,}3t}+7}=\dfrac{800\,\mathrm{e}^{0{,}3t}}{\mathrm{e}^{0{,}3t}+7}$$

      On multiplie le numérateur et le dénominateur par $\mathrm{e}^{-0{,}3t}$, sachant que $\mathrm{e}^{0{,}3t}\times\mathrm{e}^{-0{,}3t}=1$ :

      $$F'(t)=\dfrac{800}{1+7\,\mathrm{e}^{-0{,}3t}}=f(t)$$

      Donc $F$ est une primitive de $f$ sur $[0\,;\,+\infty[$.
   2. On utilise cette primitive :

      $$\begin{array}{rcl}\displaystyle\int_0^{10}f(t)\,\mathrm{d}t&=&F(10)-F(0)\\
      &=&\dfrac{8\,000}{3}\left(\ln\left(\mathrm{e}^3+7\right)-\ln(8)\right)\end{array}$$

      car $\mathrm{e}^{0}+7=8$. D'où la valeur exacte :

      $$\displaystyle\int_0^{10}f(t)\,\mathrm{d}t=\dfrac{8\,000}{3}\ln\left(\dfrac{\mathrm{e}^3+7}{8}\right).$$
5. Pour tout $t\geqslant0$, $504\,\mathrm{e}^{-0{,}3t}>0$ et $\left(1+7\,\mathrm{e}^{-0{,}3t}\right)^3>0$. Donc $f''(t)$ a le signe de $7\,\mathrm{e}^{-0{,}3t}-1$. On résout :

   $$\begin{array}{rcl}7\,\mathrm{e}^{-0{,}3t}-1\geqslant0&\iff&\mathrm{e}^{-0{,}3t}\geqslant\dfrac{1}{7}\\
   &\iff&-0{,}3t\geqslant-\ln(7)\\
   &\iff&t\leqslant\dfrac{\ln(7)}{0{,}3}\end{array}$$

   Or $\dfrac{\ln(7)}{0{,}3}=\dfrac{10}{3}\ln(7)$. Ainsi :

   - $f''(t)\geqslant0$ sur $\left[0\,;\,\tfrac{10}{3}\ln(7)\right]$, donc $f$ est convexe sur cet intervalle ;
   - $f''(t)\leqslant0$ sur $\left[\tfrac{10}{3}\ln(7)\,;\,+\infty\right[$, donc $f$ est concave sur cet intervalle.

**Partie B**

1. D'après la partie A, $\lim\limits_{t\to+\infty}f(t)=800$. Selon ce modèle, la population va donc se stabiliser, vers 800 individus.
2. D'après la question A.3, la population dépasse 500 individus lorsque $t>\dfrac{\ln(35)-\ln(3)}{0{,}3}$. À la calculatrice, ce nombre vaut environ $8{,}19$.

   Or $t=8$ correspond au premier janvier 2033 et $t=9$ au premier janvier 2034. La population dépassera donc les 500 individus au cours de l'année **2033**.
3. La valeur moyenne de $f$ sur $[0\,;\,10]$ est :

   $$\begin{array}{rcl}m&=&\dfrac{1}{10-0}\displaystyle\int_0^{10}f(t)\,\mathrm{d}t\\
   \;\\
   &=&\dfrac{800}{3}\ln\left(\dfrac{\mathrm{e}^3+7}{8}\right)\end{array}$$

   À la calculatrice, $m\approx325{,}2$. Durant ces dix années, il y aura en moyenne environ 325 individus dans la réserve.
4. La vitesse de croissance du nombre d'individus est donnée par $f'(t)$. Elle augmente lorsque $f'$ est croissante, c'est-à-dire lorsque $f$ est convexe.

   D'après la question A.5, $f$ est convexe sur $\left[0\,;\,\tfrac{10}{3}\ln(7)\right]$, puis concave. Or $\tfrac{10}{3}\ln(7)\approx6{,}5$, qui est plus petit que $10$.

   La vitesse de croissance augmente donc pendant environ six ans et demi, puis elle diminue. **L'affirmation du directeur n'est pas cohérente avec ce modèle.**

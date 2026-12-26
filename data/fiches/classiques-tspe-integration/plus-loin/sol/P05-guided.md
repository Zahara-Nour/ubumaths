On calcule le volume d'une même colline avec des tranches horizontales, puis avec des tranches verticales : la première façon donne $\pi$, la seconde donne $G^2$.

1.
   a. On a $x^2-(2x-1)=x^2-2x+1=(x-1)^2\geqslant0$, donc **$x^2\geqslant2x-1$** pour tout réel $x$.

      Ainsi $-x^2\leqslant1-2x$. La fonction exponentielle est croissante, donc $\mathrm{e}^{-x^2}\leqslant\mathrm{e}^{1-2x}$. Ces fonctions sont continues et $0\leqslant a$ : on intègre.

      $$\begin{align*} \int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x &\leqslant \int_0^a \mathrm{e}^{1-2x}\,\mathrm{d}x \\ &= \left[-\dfrac{1}{2}\mathrm{e}^{1-2x}\right]_0^a \\ &= \dfrac{\mathrm{e}}{2}-\dfrac{1}{2}\mathrm{e}^{1-2a} \end{align*}$$

      Comme $\mathrm{e}^{1-2a}>0$, **cette intégrale est inférieure ou égale à $\dfrac{\mathrm{e}}{2}$**.

   b. La fonction $a\mapsto\displaystyle\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x$ est la primitive de $x\mapsto\mathrm{e}^{-x^2}$ qui s'annule en $0$. Sa dérivée est strictement positive, donc elle est croissante sur $[0\,;+\infty[$. Elle est majorée par $\dfrac{\mathrm{e}}{2}$, qui ne dépend pas de $a$. **Elle a donc une limite finie en $+\infty$.**

2.
   a. L'aire d'un rectangle est sa hauteur multipliée par sa largeur.

      ```python
      from math import exp

      def aire(n):
          largeur = 8 / n
          s = 0
          for k in range(n):
              x = -4 + k * largeur
              s = s + exp(-x ** 2) * largeur
          return s
      ```

   b. On obtient `aire(1000)` $\approx1.77245$, et son carré est environ $3.14159$. **On conjecture que $G^2=\pi$**, c'est-à-dire $G=\sqrt{\pi}$.

3.
   a. Un point $(x\,;y\,;z)$ de hauteur $z$ est dans la colline lorsque $z\leqslant\mathrm{e}^{-(x^2+y^2)}$. La fonction $\ln$ est strictement croissante, donc cela équivaut à $\ln(z)\leqslant-(x^2+y^2)$, c'est-à-dire :

      $$x^2+y^2\leqslant-\ln(z)$$

      Comme $0<z\leqslant1$, $-\ln(z)\geqslant0$. Le nombre $x^2+y^2$ est le carré de la distance entre le point et l'axe vertical : **la section est un disque de rayon $\sqrt{-\ln(z)}$** (réduit à un point si $z=1$). Son aire est :

      $$S(z)=\pi\left(\sqrt{-\ln(z)}\right)^2=-\pi\ln(z)$$

   b. Sur $]0\,;1]$, la dérivée de $z\ln(z)-z$ est $\ln(z)+z\times\dfrac{1}{z}-1=\ln(z)$. **C'est bien une primitive de $\ln$.** Donc :

      $$\begin{align*} \int_m^1 S(z)\,\mathrm{d}z &= -\pi\left[z\ln(z)-z\right]_m^1 \\ &= -\pi(-1-(m\ln(m)-m)) \\ &= \pi(1-m+m\ln(m)) \end{align*}$$

   c. Quand $m$ tend vers $0$, $m\ln(m)$ est une forme indéterminée, mais il tend vers $0$ par croissance comparée. Donc l'intégrale tend vers $\pi$ : **le volume de la colline est $\pi$**.

4.
   a. On a $\mathrm{e}^{-(x^2+y^2)}=\mathrm{e}^{-y^2}\times\mathrm{e}^{-x^2}$, et $\mathrm{e}^{-y^2}$ ne dépend pas de $x$. Par linéarité, pour tout $a\geqslant0$ :

      $$\int_0^a \mathrm{e}^{-(x^2+y^2)}\,\mathrm{d}x=\mathrm{e}^{-y^2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x$$

      Quand $a$ tend vers $+\infty$, le membre de droite tend vers $\mathrm{e}^{-y^2}\times\dfrac{G}{2}$. La fonction est paire : l'aire totale est le double de cette limite. **L'aire de la section est $\mathrm{e}^{-y^2}\times G$.**

   b. On additionne les tranches le long de l'axe des ordonnées. Le nombre $G$ ne dépend pas de $y$, donc le volume est :

      $$\int_{-\infty}^{+\infty} \mathrm{e}^{-y^2}\times G\,\mathrm{d}y=G\times\int_{-\infty}^{+\infty} \mathrm{e}^{-y^2}\,\mathrm{d}y$$

      La dernière intégrale est égale à $G$ : seul le nom de la variable a changé. **Le volume est $G\times G=G^2$.**

   c. Les deux calculs donnent le même volume, donc $G^2=\pi$. De plus, pour tout $x$ de $[0\,;1]$, $\mathrm{e}^{-x^2}\geqslant\mathrm{e}^{-1}$, donc l'aire entre $0$ et $1$ est au moins $\mathrm{e}^{-1}$, et $G>0$. Ainsi :

      $$\int_{-\infty}^{+\infty} \mathrm{e}^{-x^2}\,\mathrm{d}x=\sqrt{\pi}$$

      **$G=\sqrt{\pi}\approx1.77245$** : c'est la valeur conjecturée à la question 2).

5.
   a. On a $\dfrac{(\sqrt{2}x)^2}{2}=\dfrac{2x^2}{2}=x^2$, donc **$g(\sqrt{2}x)=\mathrm{e}^{-x^2}$**. L'aire totale sous la courbe de $g$ est $\sqrt{2}\times\sqrt{\pi}$ :

      $$\int_{-\infty}^{+\infty} \mathrm{e}^{-\frac{x^2}{2}}\,\mathrm{d}x=\sqrt{2\pi}$$

      **Il faut multiplier $g$ par $\dfrac{1}{\sqrt{2\pi}}$.** La courbe en cloche des probabilités est celle de $x\mapsto\dfrac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{x^2}{2}}$.

   b. On a $u'(x)=1$ et $v(x)=-\dfrac{1}{2}\mathrm{e}^{-x^2}$ : en dérivant $v$, on retrouve $-\dfrac{1}{2}\times(-2x)\mathrm{e}^{-x^2}=x\mathrm{e}^{-x^2}$. Les fonctions $u$ et $v$ sont dérivables, à dérivées continues. Donc :

      $$\begin{align*} & \int_0^a x^2\mathrm{e}^{-x^2}\,\mathrm{d}x \\ &= \left[-\dfrac{x}{2}\mathrm{e}^{-x^2}\right]_0^a+\dfrac{1}{2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x \\ &= -\dfrac{a}{2}\mathrm{e}^{-a^2}+\dfrac{1}{2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x \end{align*}$$

      Pour $a\geqslant1$, on a $a^2\geqslant a$, donc $0\leqslant a\mathrm{e}^{-a^2}\leqslant a\mathrm{e}^{-a}$. Par croissance comparée, $a\mathrm{e}^{-a}$ tend vers $0$ quand $a$ tend vers $+\infty$. D'après le théorème des gendarmes, $a\mathrm{e}^{-a^2}$ tend vers $0$. L'intégrale de gauche tend donc vers $\dfrac{1}{2}\times\dfrac{\sqrt{\pi}}{2}$.

      La fonction $x\mapsto x^2\mathrm{e}^{-x^2}$ est continue et paire, donc on double cette limite :

      $$\int_{-\infty}^{+\infty} x^2\mathrm{e}^{-x^2}\,\mathrm{d}x=\dfrac{\sqrt{\pi}}{2}$$

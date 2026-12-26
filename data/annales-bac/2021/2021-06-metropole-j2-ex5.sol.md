**Partie I**

1. On lit le signe de $f'$ sur le graphique. La courbe de $f'$ est au-dessus de l'axe des abscisses avant $-1$, et en dessous après $-1$. Donc $f'(x)\geqslant0$ sur $]{-}\infty\,;\,-1]$ et $f'(x)\leqslant0$ sur $[-1\,;\,+\infty[$.

   On conjecture que $f$ est croissante sur $]{-}\infty\,;\,-1]$ et décroissante sur $[-1\,;\,+\infty[$.
2. On lit les variations de $f'$ : la courbe descend jusqu'au point d'abscisse $0$, puis elle monte. Or une fonction dérivable est concave là où sa dérivée est décroissante, et convexe là où sa dérivée est croissante.

   On conjecture que $f$ est concave sur $]{-}\infty\,;\,0]$ et convexe sur $[0\,;\,+\infty[$.

**Partie II**

1. Pour tout réel $x$, on développe et on utilise $\mathrm{e}^{-x}=\dfrac{1}{\mathrm{e}^{x}}$ :

   $$f(x)=x\,\mathrm{e}^{-x}+2\,\mathrm{e}^{-x}=\dfrac{x}{\mathrm{e}^{x}}+2\,\mathrm{e}^{-x}.$$

   **Limite en $+\infty$.** Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{x}}{x}=+\infty$, donc $\lim\limits_{x\to+\infty}\dfrac{x}{\mathrm{e}^{x}}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$

   **Asymptote.** Cette limite est finie : la courbe $\mathcal{C}$ admet donc pour asymptote horizontale en $+\infty$ la droite d'équation $y=0$, c'est-à-dire l'axe des abscisses.
2.
   1. On dérive un produit, avec $u(x)=x+2$ et $v(x)=\mathrm{e}^{-x}$. On a $u'(x)=1$ et $v'(x)=-\mathrm{e}^{-x}$. Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&1\times\mathrm{e}^{-x}+(x+2)\times\left(-\mathrm{e}^{-x}\right)\\
      &=&(1-x-2)\,\mathrm{e}^{-x}\\
      &=&(-x-1)\,\mathrm{e}^{-x}.\end{array}$$
   2. Pour tout réel $x$, $\mathrm{e}^{-x}>0$, donc $f'(x)$ a le signe de $-x-1$. Or $-x-1>0$ équivaut à $x<-1$, et $-x-1=0$ équivaut à $x=-1$.

      De plus, $f(-1)=(-1+2)\,\mathrm{e}^{1}=\mathrm{e}$.

      ```variation
      variable: x
      domain: -inf, -1, +inf

      sign: f'(x)
        -inf,-1: +
        -1: z
        -1,+inf: -

      variation: f(x)
        -inf: -inf, bottom
        -1: \mathrm{e}, top
        +inf: 0, bottom
      ```

      La fonction $f$ est strictement croissante sur $]{-}\infty\,;\,-1]$ et strictement décroissante sur $[-1\,;\,+\infty[$.
   3. Sur $[-2\,;\,-1]$, la fonction $f$ est continue, car dérivable, et strictement croissante. De plus, $f(-2)=0$ et $f(-1)=\mathrm{e}\approx2{,}72$. Le nombre $2$ est compris entre $f(-2)$ et $f(-1)$.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=2$ admet une unique solution $\alpha$ sur $[-2\,;\,-1]$.

      À la calculatrice, $f(-1{,}6)\approx1{,}98$ et $f(-1{,}5)\approx2{,}24$. Donc $f(-1{,}6)<2<f(-1{,}5)$, d'où :

      $$-1{,}6<\alpha<-1{,}5$$

      Une valeur approchée de $\alpha$ à $10^{-1}$ près est $-1{,}6$.
3. On dérive $f'(x)=(-x-1)\,\mathrm{e}^{-x}$, qui est encore un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}f''(x)&=&-\mathrm{e}^{-x}+(-x-1)\times\left(-\mathrm{e}^{-x}\right)\\
   &=&(-1+x+1)\,\mathrm{e}^{-x}\\
   &=&x\,\mathrm{e}^{-x}.\end{array}$$

   Comme $\mathrm{e}^{-x}>0$, $f''(x)$ a le signe de $x$ :

   - sur $]{-}\infty\,;\,0]$, $f''(x)\leqslant0$, donc $f$ est concave ;
   - sur $[0\,;\,+\infty[$, $f''(x)\geqslant0$, donc $f$ est convexe.

   **Point $A$.** La dérivée seconde s'annule en $0$ en changeant de signe, donc $A$ est un point d'inflexion de la courbe $\mathcal{C}$. Comme $f(0)=2$, ses coordonnées sont $(0\,;\,2)$.

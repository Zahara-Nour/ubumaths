1.
   1. On a $\lim\limits_{x\to-\infty}(-x)=+\infty$, donc $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$ et $\lim\limits_{x\to-\infty}\left(1+\mathrm{e}^{-x}\right)=+\infty$.

      Or $\lim\limits_{X\to+\infty}\ln(X)=+\infty$. Par composition :

      $$\lim\limits_{x\to-\infty}f(x)=+\infty.$$
   2. On a $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$, donc $\lim\limits_{x\to+\infty}\left(1+\mathrm{e}^{-x}\right)=1$. La fonction $\ln$ est continue en $1$ et $\ln(1)=0$. Par composition :

      $$\lim\limits_{x\to+\infty}f(x)=0.$$

      **Interprétation :** la courbe $\mathcal{C}$ admet l'axe des abscisses, d'équation $y=0$, comme asymptote horizontale en $+\infty$.
   3. On a $f=\ln(u)$ avec $u(x)=1+\mathrm{e}^{-x}$, et $u'(x)=-\mathrm{e}^{-x}$. Comme $f'=\dfrac{u'}{u}$, pour tout réel $x$ :

      $$f'(x)=\dfrac{-\mathrm{e}^{-x}}{1+\mathrm{e}^{-x}}$$

      On multiplie le numérateur et le dénominateur par $\mathrm{e}^x$, qui n'est pas nul. Comme $\mathrm{e}^x\times\mathrm{e}^{-x}=1$ :

      $$f'(x)=\dfrac{-1}{\mathrm{e}^x+1}=\dfrac{-1}{1+\mathrm{e}^x}.$$
   4. Pour tout réel $x$, $1+\mathrm{e}^x>0$, donc $f'(x)<0$ : la fonction $f$ est strictement décroissante sur $\mathbb{R}$.

      ```variation
      variable: x
      domain: -inf, +inf

      sign: f'(x)
        -inf,+inf: -

      variation: f(x)
        -inf: +inf, top
        +inf: 0, bottom
      ```
2.
   1. La tangente $T_0$ a pour équation $y=f'(0)\,x+f(0)$.

      Or $f(0)=\ln\left(1+\mathrm{e}^0\right)=\ln(2)$ et $f'(0)=\dfrac{-1}{1+\mathrm{e}^0}=-\dfrac{1}{2}$. Une équation de $T_0$ est donc :

      $$y=-\dfrac{1}{2}x+\ln(2).$$
   2. On dérive $f'$. On a $f'=-\dfrac{1}{v}$ avec $v(x)=1+\mathrm{e}^x$ et $v'(x)=\mathrm{e}^x$.

      La dérivée de $-\dfrac{1}{v}$ est $\dfrac{v'}{v^2}$, donc pour tout réel $x$ :

      $$f''(x)=\dfrac{\mathrm{e}^x}{\left(1+\mathrm{e}^x\right)^2}$$

      Comme $\mathrm{e}^x>0$, on a $f''(x)>0$ : la fonction $f$ est convexe sur $\mathbb{R}$.
   3. La fonction $f$ est convexe sur $\mathbb{R}$, donc sa courbe $\mathcal{C}$ est au-dessus de chacune de ses tangentes, en particulier de $T_0$. Pour tout réel $x$, on a donc :

      $$f(x)\geqslant-\dfrac{1}{2}x+\ln(2).$$
3.
   1. Soit $x$ un réel. On factorise par $\mathrm{e}^{-x}$ :

      $$1+\mathrm{e}^{-x}=\mathrm{e}^{-x}\left(\mathrm{e}^x+1\right)$$

      On prend le logarithme de ce produit de deux nombres strictement positifs :

      $$\begin{array}{rcl}f(x)&=&\ln\left(\mathrm{e}^{-x}\right)+\ln\left(\mathrm{e}^x+1\right)\\
      &=&-x+\ln\left(1+\mathrm{e}^x\right)\end{array}$$

      Or $f(-x)=\ln\left(1+\mathrm{e}^x\right)$. Donc $f(x)=-x+f(-x)$, c'est-à-dire $f(x)-f(-x)=-x$.
   2. Soit $a$ un réel non nul. Les points $M_a$ et $N_a$ ont des abscisses différentes, donc la droite $(M_aN_a)$ a pour coefficient directeur :

      $$\dfrac{f(a)-f(-a)}{a-(-a)}=\dfrac{-a}{2a}=-\dfrac{1}{2}$$

      C'est aussi le coefficient directeur de $T_0$. Les droites $T_0$ et $(M_aN_a)$ sont donc parallèles.

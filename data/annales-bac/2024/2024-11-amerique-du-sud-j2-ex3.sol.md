**Partie 1**

1. **En $-\infty.$** On a $\lim\limits_{x\to-\infty}\left(x^2-4\right)=+\infty$ et $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty.$ Par produit :

   $$\lim\limits_{x\to-\infty}f(x)=+\infty.$$

   **En $+\infty.$** Pour tout réel $x$, $f(x)=x^2\,\mathrm{e}^{-x}-4\,\mathrm{e}^{-x}.$ Par croissances comparées, $\lim\limits_{x\to+\infty}x^2\,\mathrm{e}^{-x}=0.$ De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0.$ Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$
2. On dérive un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&2x\,\mathrm{e}^{-x}-\left(x^2-4\right)\mathrm{e}^{-x}\\
   &=&\left(-x^2+2x+4\right)\mathrm{e}^{-x}.\end{array}$$
3. Comme $\mathrm{e}^{-x}>0$, $f'(x)$ a le signe de $-x^2+2x+4.$ Le discriminant de ce trinôme est $\Delta=2^2-4\times(-1)\times4=20$, et $\sqrt{20}=2\sqrt{5}.$ Ses racines sont :

   $$x_1=\dfrac{-2+2\sqrt{5}}{-2}=1-\sqrt{5}$$

   et

   $$x_2=\dfrac{-2-2\sqrt{5}}{-2}=1+\sqrt{5}$$

   Le coefficient de $x^2$ est négatif : le trinôme est positif entre ses racines, négatif à l'extérieur.

   ```variation
   variable: x
   domain: -inf, x_1, x_2, +inf

   sign: f'(x)
     -inf,x_1: -
     x_1: z
     x_1,x_2: +
     x_2: z
     x_2,+inf: -

   variation: f(x)
     -inf: +inf, top
     x_1: f(x_1), bottom
     x_2: f(x_2), top
     +inf: 0, bottom
   ```

   La fonction $f$ est donc décroissante sur $\left]-\infty\,;\,1-\sqrt{5}\right]$, croissante sur $\left[1-\sqrt{5}\,;\,1+\sqrt{5}\right]$, puis décroissante sur $\left[1+\sqrt{5}\,;\,+\infty\right[.$

**Partie 2**

1. Pour $n=0$, on a $x^0=1.$ Une primitive de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$, donc :

   $$\begin{array}{rcl}I_0&=&\displaystyle\int_{-2}^0\mathrm{e}^{-x}\,\mathrm{d}x\\
   &=&\Big[{-}\mathrm{e}^{-x}\Big]_{-2}^0\\
   &=&-\mathrm{e}^0-\left(-\mathrm{e}^2\right)\\
   &=&\mathrm{e}^2-1.\end{array}$$
2. Soit $n$ un entier naturel. On calcule $I_{n+1}$ par une intégration par parties. Pour $x\in[-2\,;\,0]$, on pose :

   $$\begin{array}{ll}u(x)=x^{n+1}&\quad v'(x)=\mathrm{e}^{-x}\\
   u'(x)=(n+1)x^n&\quad v(x)=-\mathrm{e}^{-x}\end{array}$$

   Les fonctions $u$ et $v$ sont dérivables sur $[-2\,;\,0]$, et leurs dérivées sont continues. Donc :

   $$I_{n+1}=\;\Big[{-}x^{n+1}\,\mathrm{e}^{-x}\Big]_{-2}^0\;+\displaystyle\int_{-2}^0(n+1)x^n\,\mathrm{e}^{-x}\,\mathrm{d}x$$

   Le crochet vaut $0-\left(-(-2)^{n+1}\,\mathrm{e}^2\right)$, c'est-à-dire $(-2)^{n+1}\,\mathrm{e}^2.$ Par linéarité, la dernière intégrale vaut $(n+1)I_n.$ On obtient :

   $$I_{n+1}=(-2)^{n+1}\,\mathrm{e}^2+(n+1)I_n.$$
3. Avec $n=0$ :

   $$\begin{array}{rcl}I_1&=&-2\,\mathrm{e}^2+I_0\\
   &=&-2\,\mathrm{e}^2+\mathrm{e}^2-1\\
   &=&-\mathrm{e}^2-1.\end{array}$$

   Avec $n=1$ :

   $$\begin{array}{rcl}I_2&=&4\,\mathrm{e}^2+2I_1\\
   &=&4\,\mathrm{e}^2-2\,\mathrm{e}^2-2\\
   &=&2\,\mathrm{e}^2-2.\end{array}$$

**Partie 3**

1. Comme $\mathrm{e}^{-x}>0$, $f(x)$ a le signe de $x^2-4=(x-2)(x+2).$ Ce trinôme a pour racines $-2$ et $2$, et le coefficient de $x^2$ est positif.

   Donc $f$ est négative sur $[-2\,;\,2]$, et positive sur $]-\infty\,;\,-2]$ et sur $[2\,;\,+\infty[.$ Elle s'annule en $-2$ et en $2.$
2. La fonction $f$ est continue et négative sur $[-2\,;\,0].$ L'aire du domaine $D$ est donc l'opposé de l'intégrale de $f$ entre $-2$ et $0$ :

   $$S=-\displaystyle\int_{-2}^0\left(x^2-4\right)\mathrm{e}^{-x}\,\mathrm{d}x$$

   Par linéarité de l'intégrale :

   $$\begin{array}{rcl}S&=&-(I_2-4I_0)\\
   &=&4I_0-I_2\\
   &=&4\left(\mathrm{e}^2-1\right)-\left(2\,\mathrm{e}^2-2\right)\\
   &=&2\,\mathrm{e}^2-2\end{array}$$

   L'aire du domaine $D$ est $S=2\,\mathrm{e}^2-2$ unités d'aire, soit environ $12{,}8.$

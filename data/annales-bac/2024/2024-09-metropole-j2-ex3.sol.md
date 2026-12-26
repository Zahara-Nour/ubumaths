**Partie A**

1. On a $\mathrm{e}^{-\ln5}=\dfrac{1}{\mathrm{e}^{\ln5}}=\dfrac{1}{5}$, donc :

   $$f(\ln5)=\dfrac{6}{1+5\times\dfrac{1}{5}}=\dfrac{6}{2}=3$$

   Le point $A(\ln5\,;\,3)$ appartient bien à $\mathcal{C}_f$.
2. On a $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Donc $\lim\limits_{x\to+\infty}\left(1+5\,\mathrm{e}^{-x}\right)=1$ et, par quotient :

   $$\lim\limits_{x\to+\infty}f(x)=6$$

   La droite d'équation $y=6$ est donc une asymptote horizontale à $\mathcal{C}_f$ en $+\infty$.
3.
   1. On écrit $f=\dfrac{6}{u}$ avec $u(x)=1+5\,\mathrm{e}^{-x}$. La fonction $u$ est dérivable, ne s'annule pas, et $u'(x)=-5\,\mathrm{e}^{-x}$. Donc, pour tout réel $x$ :

      $$f'(x)=-\dfrac{6\,u'(x)}{u(x)^2}=\dfrac{30\,\mathrm{e}^{-x}}{\left(1+5\,\mathrm{e}^{-x}\right)^2}.$$
   2. Pour tout réel $x$, $\mathrm{e}^{-x}>0$ et $\left(1+5\,\mathrm{e}^{-x}\right)^2>0$, donc $f'(x)>0$ : $f$ est strictement croissante sur $\mathbb{R}$.

      On cherche la limite en $-\infty$. On a $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$, donc $\lim\limits_{x\to-\infty}\left(1+5\,\mathrm{e}^{-x}\right)=+\infty$. Par quotient, $\lim\limits_{x\to-\infty}f(x)=0$.

      ```variation
      variable: x
      domain: -inf, +inf

      sign: f'(x)
        -inf,+inf: +

      variation: f(x)
        -inf: 0, bottom
        +inf: 6, top
      ```
4.
   1. Pour tout réel $x$, $30\,\mathrm{e}^{-x}>0$ et $\left(1+5\,\mathrm{e}^{-x}\right)^3>0$, donc $f''(x)$ a le signe de $5\,\mathrm{e}^{-x}-1$. La fonction $\ln$ est strictement croissante, donc :

      $$\begin{array}{rcl}5\,\mathrm{e}^{-x}-1\geqslant0&\iff&\mathrm{e}^{-x}\geqslant\dfrac{1}{5}\\
      &\iff&-x\geqslant-\ln5\\
      &\iff&x\leqslant\ln5\end{array}$$

      Donc $f$ est convexe sur $]{-}\infty\,;\,\ln5]$ et concave sur $[\ln5\,;\,+\infty[$.

      De plus, $f''$ s'annule en changeant de signe en $\ln5$ : la courbe $\mathcal{C}_f$ admet un seul point d'inflexion, le point $A(\ln5\,;\,3)$.
   2. On détermine la tangente à $\mathcal{C}_f$ au point d'abscisse $0$. Comme $\mathrm{e}^0=1$ :

      $$f(0)=\dfrac{6}{1+5}=1\quad\text{et}\quad f'(0)=\dfrac{30}{6^2}=\dfrac{5}{6}$$

      Cette tangente a donc pour équation $y=\dfrac{5}{6}x+1$.

      Or $f$ est convexe sur $]{-}\infty\,;\,\ln5]$, et $0$ appartient à cet intervalle. Sur cet intervalle, la courbe $\mathcal{C}_f$ est donc au-dessus de cette tangente : pour tout $x\in\,]{-}\infty\,;\,\ln5]$, $f(x)\geqslant\dfrac{5}{6}x+1$.
5.
   1. La fonction $x\mapsto\mathrm{e}^{x}+5$ est dérivable et strictement positive sur $\mathbb{R}$, donc $F_k$ est dérivable et, pour tout réel $x$ :

      $$F_k'(x)=k\times\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{x}+5}$$

      D'autre part, on multiplie le numérateur et le dénominateur de $f(x)$ par $\mathrm{e}^{x}$. Comme $\mathrm{e}^{-x}\times\mathrm{e}^{x}=1$ :

      $$f(x)=\dfrac{6\,\mathrm{e}^{x}}{\mathrm{e}^{x}+5}$$

      Donc $F_k$ est une primitive de $f$ sur $\mathbb{R}$ si et seulement si $k=6$.
   2. La fonction $f$ est continue et positive sur $[0\,;\,\ln5]$. L'aire cherchée, en unité d'aire, est donc :

      $$\begin{array}{rcl}\displaystyle\int_0^{\ln5}f(x)\,\mathrm{d}x&=&F_6(\ln5)-F_6(0)\\
      &=&6\ln(5+5)-6\ln(1+5)\\
      &=&6\left(\ln10-\ln6\right)\\
      &=&6\ln\left(\dfrac{10}{6}\right)\end{array}$$

      Comme $\dfrac{10}{6}=\dfrac{5}{3}$, l'aire est bien égale à $6\ln\left(\dfrac{5}{3}\right)$.

**Partie B**

1. Pour tout réel $x$ :

   $$f(x)-\dfrac{1}{6}f(x)^2=\dfrac{6}{1+5\,\mathrm{e}^{-x}}-\dfrac{6}{\left(1+5\,\mathrm{e}^{-x}\right)^2}$$

   On réduit au même dénominateur :

   $$f(x)-\dfrac{1}{6}f(x)^2=\dfrac{6\left(1+5\,\mathrm{e}^{-x}\right)-6}{\left(1+5\,\mathrm{e}^{-x}\right)^2}$$

   Le numérateur est égal à $30\,\mathrm{e}^{-x}$. D'après la question **3** de la partie A, on obtient donc $f(x)-\dfrac{1}{6}f(x)^2=f'(x)$ : $f$ est une solution de $(E)$.
2. L'équation est de la forme $y'=ay+b$ avec $a=-1$ et $b=\dfrac{1}{6}$.

   On cherche une solution constante $c$ : $0=-c+\dfrac{1}{6}$, donc $c=\dfrac{1}{6}$. Les solutions de $y'=-y$ sont les fonctions $x\mapsto C\,\mathrm{e}^{-x}$, où $C$ est un réel.

   Les solutions de l'équation $y'=-y+\dfrac{1}{6}$ sont donc les fonctions :

   $$x\mapsto C\,\mathrm{e}^{-x}+\dfrac{1}{6},\quad\text{où }C\in\mathbb{R}.$$
3.
   1. On suppose que $h$ est solution de $y'=-y+\dfrac{1}{6}$. Pour tout réel $x$, $h'(x)=-h(x)+\dfrac{1}{6}$.

      Or $h=\dfrac{1}{g}$, donc $h'(x)=-\dfrac{g'(x)}{g(x)^2}$. On remplace :

      $$-\dfrac{g'(x)}{g(x)^2}=-\dfrac{1}{g(x)}+\dfrac{1}{6}$$

      On multiplie les deux membres par $-g(x)^2$ :

      $$g'(x)=g(x)-\dfrac{1}{6}g(x)^2$$

      Donc $g$ est solution de l'équation différentielle $y'=y-\dfrac{1}{6}y^2$.
   2. Soit $m$ un réel positif. Pour tout réel $x$, $1+6m\,\mathrm{e}^{-x}\geqslant1$, donc $g_m$ est bien définie et dérivable sur $\mathbb{R}$, et elle ne s'annule pas. On pose $h_m=\dfrac{1}{g_m}$ :

      $$h_m(x)=\dfrac{1+6m\,\mathrm{e}^{-x}}{6}=m\,\mathrm{e}^{-x}+\dfrac{1}{6}$$

      D'après la question **2**, avec $C=m$, la fonction $h_m$ est solution de l'équation $y'=-y+\dfrac{1}{6}$. D'après la question **3. a)**, la fonction $g_m$ est donc solution de $(E)$.

**Partie A**

1.
   1. Comme $\ln(1)=0$ et $\ln(\mathrm{e})=1$ :

      $$f(1)=1+\dfrac{0}{1}=1$$

      et

      $$f(\mathrm{e})=1+\dfrac{1}{\mathrm{e}}.$$
   2. Pour tout réel $x>0$, on écrit $f(x)=1+\dfrac{1}{x}\ln(x).$

      Quand $x$ tend vers $0$ par valeurs positives, $\dfrac{1}{x}$ tend vers $+\infty$ et $\ln(x)$ tend vers $-\infty$. Par produit, $\dfrac{\ln(x)}{x}$ tend vers $-\infty$, puis par somme :

      $$\lim\limits_{x\to0}f(x)=-\infty.$$
   3. Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x}=0$. Donc :

      $$\lim\limits_{x\to+\infty}f(x)=1$$

      La courbe $\mathcal{C}_f$ admet donc une asymptote horizontale en $+\infty$, la droite d'équation $y=1$.
2.
   1. On dérive le quotient $\dfrac{\ln(x)}{x}$. Pour tout réel $x>0$ :

      $$f'(x)=\dfrac{\tfrac{1}{x}\times x-\ln(x)\times1}{x^2}$$

      Comme $\dfrac{1}{x}\times x=1$, on obtient :

      $$f'(x)=\dfrac{1-\ln(x)}{x^2}.$$
   2. Pour $x>0$, $x^2>0$, donc $f'(x)$ a le signe de $1-\ln(x)$. Or, par croissance de la fonction exponentielle :

      $$1-\ln(x)>0\iff\ln(x)<1\iff x<\mathrm{e}$$

      De même, $1-\ln(x)=0$ équivaut à $x=\mathrm{e}.$ On utilise les limites et la valeur $f(\mathrm{e})=1+\dfrac{1}{\mathrm{e}}$ de la question 1.

      ```variation
      variable: x
      domain: ]0, \mathrm{e}, +inf

      sign: f'(x)
        0: ||
        0,\mathrm{e}: +
        \mathrm{e}: z
        \mathrm{e},+inf: -

      variation: f(x)
        0: ||, right, -inf, bottom
        \mathrm{e}: f(\mathrm{e}), top
        +inf: 1, bottom
      ```

      La fonction $f$ est strictement croissante sur $]0\,;\,\mathrm{e}]$ et strictement décroissante sur $[\mathrm{e}\,;\,+\infty[$.
3.
   1. On dérive le quotient $f'$. Pour tout réel $x>0$ :

      $$f''(x)=\dfrac{-\tfrac{1}{x}\times x^2-\left(1-\ln(x)\right)\times2x}{x^4}$$

      Le numérateur est égal à $-x-2x+2x\ln(x)$, c'est-à-dire à $x\left(2\ln(x)-3\right)$. On simplifie par $x$ :

      $$f''(x)=\dfrac{2\ln(x)-3}{x^3}.$$

      Soit $x$ un réel de $]0\,;\,2]$. La fonction $\ln$ est croissante, donc $\ln(x)\leqslant\ln(2)$. De plus $2<\mathrm{e}$, donc $\ln(2)<1$. On en déduit $2\ln(x)-3<2-3$, donc $2\ln(x)-3<0$.

      Comme $x^3>0$, on a $f''(x)<0$ sur $]0\,;\,2]$. La fonction $f$ est donc concave sur cet intervalle.
   2. La tangente $T$ a pour équation $y=f'(1)(x-1)+f(1)$.

      Or $f(1)=1$ et $f'(1)=\dfrac{1-\ln(1)}{1^2}=1$. L'équation devient $y=(x-1)+1$, c'est-à-dire $y=x$.
   3. Sur l'intervalle $]0\,;\,2]$, la fonction $f$ est concave, donc sa courbe est en dessous de ses tangentes. En particulier, elle est en dessous de $T$, tangente au point d'abscisse $1$, qui appartient à cet intervalle.

      Comme $T$ a pour équation $y=x$, on a $f(x)\leqslant x$ pour tout réel $x$ de $]0\,;\,2]$.

**Partie B**

1. On pose $u(x)=\ln(x)$, donc $u'(x)=\dfrac{1}{x}$. La fonction à intégrer est de la forme $u'u$ :

   $$\dfrac{\ln(x)}{x}=u'(x)\times u(x)$$

   Une primitive de cette fonction sur $[1\,;\,2]$ est donc $x\mapsto\dfrac{1}{2}\left(\ln(x)\right)^2$. On en déduit :

   $$I=\dfrac{1}{2}\left(\ln(2)\right)^2-\dfrac{1}{2}\left(\ln(1)\right)^2$$

   Comme $\ln(1)=0$, on obtient $I=\dfrac{1}{2}\left(\ln(2)\right)^2$.
2. D'après la question 3 de la partie A, $f(x)\leqslant x$ sur $[1\,;\,2]$ : la droite $\Delta$ est au-dessus de la courbe $\mathcal{C}_f$. Les deux fonctions sont continues, donc :

   $$\mathcal{A}=\displaystyle\int_1^2\left(x-f(x)\right)\mathrm{d}x$$

   Pour tout réel $x$ de $[1\,;\,2]$, $x-f(x)=(x-1)-\dfrac{\ln(x)}{x}$. Par linéarité de l'intégrale :

   $$\mathcal{A}=\displaystyle\int_1^2(x-1)\,\mathrm{d}x\;-\;I$$

   Une primitive de $x\mapsto x-1$ est $x\mapsto\dfrac{x^2}{2}-x$, donc :

   $$\begin{array}{rcl}\displaystyle\int_1^2(x-1)\,\mathrm{d}x&=&(2-2)-\left(\tfrac{1}{2}-1\right)\\
   &=&\tfrac{1}{2}\end{array}$$

   L'aire cherchée, en unités d'aire, est donc :

   $$\mathcal{A}=\dfrac{1}{2}-\dfrac{1}{2}\left(\ln(2)\right)^2.$$

   *Vérification :* $\mathcal{A}\approx0{,}26$, ce qui est cohérent avec la figure, où un carreau a pour aire $1$.

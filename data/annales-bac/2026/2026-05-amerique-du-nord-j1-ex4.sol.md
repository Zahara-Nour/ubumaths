1. Sur le graphique, la courbe $\mathcal{C}_f$ est tournée vers le haut jusqu'au point $A$, puis tournée vers le bas après $A$. On conjecture que $f$ est convexe sur $]{-}\infty\,;\,1]$ et concave sur $[1\,;\,+\infty[$.
2. On a $\lim\limits_{x\to-\infty}\left(x^2+1\right)=+\infty$ et $\lim\limits_{X\to+\infty}\ln X=+\infty$. Par composition, $\lim\limits_{x\to-\infty}5\ln\left(x^2+1\right)=+\infty$.

   De plus, $\lim\limits_{x\to-\infty}(-3x)=+\infty$. Par somme :

   $$\lim\limits_{x\to-\infty}f(x)=+\infty.$$
3.
   1. Soit $x>0$. On factorise par $x^2$ dans le logarithme :

      $$\begin{array}{rcl}\ln\left(x^2+1\right)&=&\ln\left(x^2\left(1+\dfrac{1}{x^2}\right)\right)\\
      \;\\
      &=&\ln\left(x^2\right)+\ln\left(1+\dfrac{1}{x^2}\right)\\
      \;\\
      &=&2\ln x+\ln\left(1+\dfrac{1}{x^2}\right)\end{array}$$

      La dernière égalité est vraie car $x>0$. On en déduit :

      $$f(x)=10\ln x-3x+5\ln\left(1+\dfrac{1}{x^2}\right)$$

      On factorise les deux premiers termes par $x$, qui n'est pas nul :

      $$f(x)=x\left(10\dfrac{\ln x}{x}-3\right)+5\ln\left(1+\dfrac{1}{x^2}\right).$$
   2. On étudie chaque terme de la somme.

      **Premier terme.** Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}=0$. Donc la parenthèse tend vers $-3$. Comme $x$ tend vers $+\infty$, par produit :

      $$\lim\limits_{x\to+\infty}x\left(10\dfrac{\ln x}{x}-3\right)=-\infty$$

      **Second terme.** On a $\lim\limits_{x\to+\infty}\left(1+\dfrac{1}{x^2}\right)=1$ et la fonction $\ln$ est continue en $1$, donc :

      $$\lim\limits_{x\to+\infty}5\ln\left(1+\dfrac{1}{x^2}\right)=5\ln(1)=0$$

      **Conclusion.** Par somme :

      $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
4.
   1. La fonction $x\mapsto\ln\left(x^2+1\right)$ est de la forme $\ln u$, avec $u(x)=x^2+1$ et $u'(x)=2x$. Sa dérivée est $\dfrac{u'}{u}.$ Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&5\times\dfrac{2x}{x^2+1}-3\\
      \;\\
      &=&\dfrac{10x-3\left(x^2+1\right)}{x^2+1}\\
      \;\\
      &=&\dfrac{-3x^2+10x-3}{x^2+1}.\end{array}$$
   2. Pour tout réel $x$, $x^2+1>0$, donc $f'(x)$ a le signe du trinôme $-3x^2+10x-3$. Son discriminant est $\Delta=10^2-4\times(-3)\times(-3)=64$. Ses racines sont :

      $$x_1=\dfrac{-10+8}{-6}=\dfrac{1}{3}$$

      et

      $$x_2=\dfrac{-10-8}{-6}=3$$

      Le coefficient de $x^2$ est négatif : le trinôme est positif entre ses racines, négatif à l'extérieur.

      ```variation
      variable: x
      domain: -inf, x_1, 3, +inf

      sign: f'(x)
        -inf,x_1: -
        x_1: z
        x_1,3: +
        3: z
        3,+inf: -

      variation: f(x)
        -inf: +inf, top
        x_1: f(x_1), bottom
        3: f(3), top
        +inf: -inf, bottom
      ```

      La fonction $f$ est donc décroissante sur $\left]{-}\infty\,;\,\tfrac{1}{3}\right]$, croissante sur $\left[\tfrac{1}{3}\,;\,3\right]$, puis décroissante sur $[3\,;\,+\infty[$.

      Les valeurs du tableau sont $f\left(\tfrac{1}{3}\right)=5\ln\left(\tfrac{10}{9}\right)-1\approx-0{,}47$ et $f(3)=5\ln(10)-9\approx2{,}51$.
5.
   1. Pour tout réel $x$, $\left(x^2+1\right)^2>0$, donc $f''(x)$ a le signe de $-10x^2+10=10(1-x)(1+x)$. Ce trinôme s'annule en $-1$ et en $1$. Il est positif entre $-1$ et $1$, négatif à l'extérieur.

      La fonction $f$ est donc convexe sur $[-1\,;\,1]$, et concave sur $]{-}\infty\,;\,-1]$ et sur $[1\,;\,+\infty[$.

      **La conjecture est rejetée** : elle est juste sur $[1\,;\,+\infty[$, mais $f$ n'est pas convexe sur $]{-}\infty\,;\,1]$ tout entier. Le graphique ne pouvait pas le montrer : le point de $\mathcal{C}_f$ d'abscisse $-1$ a pour ordonnée $f(-1)=5\ln(2)+3\approx6{,}47$, au-dessus du cadre.
   2. La tangente au point d'abscisse $1$ a pour équation $y=f'(1)(x-1)+f(1)$. On calcule :

      $$f'(1)=\dfrac{-3+10-3}{1+1}=\dfrac{4}{2}=2$$

      et $f(1)=5\ln(2)-3$. L'équation est donc $y=2(x-1)+5\ln(2)-3$, c'est-à-dire :

      $$y=2x+5\ln(2)-5.$$
   3. La fonction $f$ est concave sur $[1\,;\,+\infty[$, donc sa courbe est en dessous de ses tangentes sur cet intervalle. C'est vrai en particulier pour la tangente au point $A$. Pour tout $x\geqslant1$ :

      $$5\ln\left(x^2+1\right)-3x\leqslant2x+5\ln(2)-5$$

      On ajoute $3x$ aux deux membres :

      $$5\ln\left(x^2+1\right)\leqslant5x+5\ln(2)-5$$

      On divise par $5$, qui est positif :

      $$\ln\left(x^2+1\right)\leqslant x+\ln(2)-1.$$

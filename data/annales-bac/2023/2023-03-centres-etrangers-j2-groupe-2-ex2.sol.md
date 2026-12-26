**Partie A**

1. Le nombre $\ln(1+x)$ existe lorsque $1+x>0$, c'est-à-dire $x>-1$. La fonction $f$ est donc définie sur $]{-}1\,;\,+\infty[$.
2. La dérivée de $x\mapsto\ln(1+x)$ est $x\mapsto\dfrac{1}{1+x}$. Pour tout réel $x>-1$ :

   $$f'(x)=1-\dfrac{1}{1+x}=\dfrac{x}{1+x}.$$
3.
   1. Sur $]{-}1\,;\,+\infty[$, $1+x>0$, donc $f'(x)$ a le signe de $x$. De plus, $f(0)=0-\ln(1)=0$.

      ```variation
      variable: x
      domain: ]-1, 0, +inf

      sign: f'(x)
        -1: ||
        -1,0: -
        0: z
        0,+inf: +

      variation: f(x)
        -1: ||, right, \;, top
        0: 0, bottom
        +inf: \;, top
      ```

      La fonction $f$ est strictement décroissante sur $]{-}1\,;\,0]$ et strictement croissante sur $[0\,;\,+\infty[$.
   2. Soit $x$ un réel de $]{-}1\,;\,0[$. La fonction $f$ est strictement décroissante sur $]{-}1\,;\,0]$ et $x<0$, donc $f(x)>f(0)$. Or $f(0)=0$.

      La fonction $f$ est donc strictement positive sur $]{-}1\,;\,0[$.
4.
   1. Soit $x$ un réel de $]{-}1\,;\,+\infty[$. On sait que $x=\ln\left(\mathrm{e}^{x}\right)$. Comme $\mathrm{e}^{x}>0$ et $1+x>0$ :

      $$f(x)=\ln\left(\mathrm{e}^{x}\right)-\ln(1+x)=\ln\left(\dfrac{\mathrm{e}^{x}}{1+x}\right).$$
   2. Pour tout réel $x>0$, on factorise le dénominateur par $x$ :

      $$\dfrac{\mathrm{e}^{x}}{1+x}=\dfrac{\mathrm{e}^{x}}{x}\times\dfrac{1}{\frac{1}{x}+1}$$

      Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{x}}{x}=+\infty$. De plus, le second facteur tend vers $1$. Par produit :

      $$\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{x}}{1+x}=+\infty$$

      Or $\lim\limits_{X\to+\infty}\ln(X)=+\infty$. Par composition :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$

**Partie B**

1. On a $u_1=10-\ln(11)$. À la calculatrice, $u_1\approx7{,}602$.
2. Pour tout entier naturel $n$, $u_{n+1}=f(u_n)$. On note $\mathcal{P}(n)$ la propriété : $u_n\geqslant0$.
   - **Initialisation.** $u_0=10$ et $10\geqslant0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\geqslant0$. D'après la question 3. a) de la partie A, $f$ est croissante sur $[0\,;\,+\infty[$, donc $f(u_n)\geqslant f(0)$. Or $f(u_n)=u_{n+1}$ et $f(0)=0$. Donc $u_{n+1}\geqslant0$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n\geqslant0$.
3. Soit $n$ un entier naturel. On étudie le signe de la différence :

   $$u_{n+1}-u_n=-\ln(1+u_n)$$

   D'après la question 2, $u_n\geqslant0$, donc $1+u_n\geqslant1$. La fonction $\ln$ est croissante, donc $\ln(1+u_n)\geqslant\ln(1)=0$. Ainsi $u_{n+1}-u_n\leqslant0$ : la suite $(u_n)$ est décroissante.
4. La suite $(u_n)$ est décroissante et minorée par $0$. D'après le théorème de convergence des suites monotones, elle converge.
5. On note $\ell$ la limite de la suite $(u_n)$. Comme $u_n\geqslant0$ pour tout $n$, on a $\ell\geqslant0$.

   La fonction $f$ est continue sur $]{-}1\,;\,+\infty[$, car elle y est dérivable, et $u_{n+1}=f(u_n)$. Donc $\ell$ est une solution de l'équation $f(x)=x$ :

   $$\begin{array}{rcl}f(\ell)=\ell&\iff&\ell-\ln(1+\ell)=\ell\\
   &\iff&\ln(1+\ell)=0\\
   &\iff&1+\ell=1\\
   &\iff&\ell=0\end{array}$$

   La suite $(u_n)$ converge donc vers $0$.

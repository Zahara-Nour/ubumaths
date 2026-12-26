1. **En $0$.** Par croissances comparées, $\lim\limits_{x\to0}x\ln(x)=0$. Donc :

   $$\lim\limits_{x\to0}f(x)=1.$$

   **En $+\infty$.** On a $\lim\limits_{x\to+\infty}x=+\infty$ et $\lim\limits_{x\to+\infty}\ln(x)=+\infty$. Par produit, puis par somme :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
2.
   1. On dérive un produit. Pour tout réel $x$ strictement positif :

      $$f'(x)=1\times\ln(x)+x\times\dfrac{1}{x}+0=\ln(x)+1.$$
   2. On cherche le signe de $f'(x)$. La fonction exponentielle est strictement croissante, donc :

      $$\begin{array}{rcl}1+\ln(x)>0&\iff&\ln(x)>-1\\
      &\iff&x>\mathrm{e}^{-1}\end{array}$$

      Donc $f'$ est négative sur $]0\,;\,\mathrm{e}^{-1}]$, nulle en $\mathrm{e}^{-1}$ et positive sur $[\mathrm{e}^{-1}\,;\,+\infty[$. Le minimum de $f$ est :

      $$f\left(\mathrm{e}^{-1}\right)=\mathrm{e}^{-1}\times(-1)+1=1-\mathrm{e}^{-1}$$

      ```variation
      variable: x
      domain: ]0, \mathrm{e}^{-1}, +inf

      sign: f'(x)
        0: ||
        0,\mathrm{e}^{-1}: -
        \mathrm{e}^{-1}: z
        \mathrm{e}^{-1},+inf: +

      variation: f(x)
        0: ||, right, 1, top
        \mathrm{e}^{-1}: 1-\mathrm{e}^{-1}, bottom
        +inf: +inf, top
      ```
   3. Soit $x\in\,]0\,;\,1[.$

      D'après le tableau, $f(x)\geqslant1-\mathrm{e}^{-1}$. Or $\mathrm{e}^{-1}<1$, donc $1-\mathrm{e}^{-1}>0$ et $f(x)>0.$

      D'autre part, $x>0$ et $\ln(x)<0$ car $x<1$. Donc $x\ln(x)<0$, et $f(x)=x\ln(x)+1<1.$

      Ainsi $f(x)\in\,]0\,;\,1[.$
3.
   1. La tangente a pour équation $y=f'(1)(x-1)+f(1)$. Or $f(1)=1\times\ln(1)+1=1$ et $f'(1)=1+\ln(1)=1$. On obtient $y=(x-1)+1$. Une équation de $(T)$ est donc $y=x.$
   2. On dérive $f'$. Pour tout réel $x>0$ :

      $$f''(x)=\dfrac{1}{x}$$

      Ce nombre est strictement positif, donc la fonction $f$ est convexe sur $]0\,;\,+\infty[.$
   3. La fonction $f$ est convexe sur $]0\,;\,+\infty[$, donc sa courbe est au-dessus de toutes ses tangentes, en particulier de $(T)$. Comme $(T)$ a pour équation $y=x$, on a, pour tout réel $x>0$ :

      $$f(x)\geqslant x.$$
4.
   1. On note $\mathcal{P}(n)$ la propriété : $0<u_n<1.$
      - **Initialisation.** Par hypothèse, $u_0\in\,]0\,;\,1[$, donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\in\,]0\,;\,1[$. D'après la question 2. c), $f(u_n)\in\,]0\,;\,1[$. Or $u_{n+1}=f(u_n)$, donc $0<u_{n+1}<1$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $0<u_n<1.$
   2. Soit $n$ un entier naturel. On a $u_n>0$ : on peut appliquer l'inégalité de la question 3. c) avec $x=u_n$, ce qui donne $f(u_n)\geqslant u_n$, c'est-à-dire :

      $$u_{n+1}\geqslant u_n$$

      La suite $(u_n)$ est donc croissante.
   3. La suite $(u_n)$ est croissante, d'après la question précédente, et majorée par $1$, d'après la question a). Toute suite croissante et majorée converge, donc la suite $(u_n)$ est convergente.

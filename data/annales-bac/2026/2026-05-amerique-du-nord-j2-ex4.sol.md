1. On a $\lim\limits_{x\to+\infty}\ln x=+\infty$, donc $\lim\limits_{x\to+\infty}(\ln x)^2=+\infty$. De plus, $\lim\limits_{x\to+\infty}x=+\infty$. Par produit :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
2.
   1. Soit $x>0$. Comme $\ln\left(\sqrt{x}\right)=\dfrac{1}{2}\ln x$ :

      $$g\left(\sqrt{x}\right)=\sqrt{x}\,\ln\left(\sqrt{x}\right)=\dfrac{1}{2}\sqrt{x}\,\ln x$$

      On élève au carré, puis on multiplie par $4\;:$

      $$\begin{array}{rcl}4\left(g\left(\sqrt{x}\right)\right)^2&=&4\times\tfrac{1}{4}\times x\times(\ln x)^2\\
      &=&x(\ln x)^2\\
      &=&f(x).\end{array}$$
   2. Quand $x$ tend vers $0$, $\sqrt{x}$ tend vers $0$ en restant strictement positif. Par croissances comparées, $\lim\limits_{X\to0}X\ln X=0$, c'est-à-dire $\lim\limits_{X\to0}g(X)=0$. Par composition, $\lim\limits_{x\to0}g\left(\sqrt{x}\right)=0$.

      Comme $f(x)=4\left(g\left(\sqrt{x}\right)\right)^2$, on obtient par produit :

      $$\lim\limits_{x\to0}f(x)=0.$$
3.
   1. On dérive un produit. La dérivée de $x\mapsto(\ln x)^2$ est de la forme $2uu'$, avec $u(x)=\ln x$ : c'est $x\mapsto2\ln x\times\dfrac{1}{x}.$ Pour tout $x>0$ :

      $$\begin{array}{rcl}f'(x)&=&1\times(\ln x)^2+x\times2\ln x\times\tfrac{1}{x}\\
      &=&(\ln x)^2+2\ln x\\
      &=&(\ln x)(2+\ln x).\end{array}$$
   2. On étudie le signe de chaque facteur. La fonction $\ln$ est strictement croissante : $\ln x>0$ équivaut à $x>1$, et $2+\ln x>0$ équivaut à $\ln x>-2$, donc à $x>\mathrm{e}^{-2}$.

      ```variation
      variable: x
      domain: ]0, \mathrm{e}^{-2}, 1, +inf

      sign: \ln x
        0: ||
        0,\mathrm{e}^{-2}: -
        \mathrm{e}^{-2},1: -
        1: z
        1,+inf: +

      sign: 2+\ln x
        0: ||
        0,\mathrm{e}^{-2}: -
        \mathrm{e}^{-2}: z
        \mathrm{e}^{-2},1: +
        1,+inf: +

      sign: f'(x)
        0: ||
        0,\mathrm{e}^{-2}: +
        \mathrm{e}^{-2}: z
        \mathrm{e}^{-2},1: -
        1: z
        1,+inf: +

      variation: f(x)
        0: ||, right, 0, bottom
        \mathrm{e}^{-2}: 4\mathrm{e}^{-2}, top
        1: 0, bottom
        +inf: +inf, top
      ```

      La fonction $f$ est croissante sur $\left]0\,;\,\mathrm{e}^{-2}\right]$, décroissante sur $\left[\mathrm{e}^{-2}\,;\,1\right]$, puis croissante sur $[1\,;\,+\infty[$.

      Les valeurs du tableau sont $f\left(\mathrm{e}^{-2}\right)=\mathrm{e}^{-2}\times(-2)^2=4\,\mathrm{e}^{-2}$ et $f(1)=1\times0^2=0$.
   3. Sur $]0\,;\,1]$, la fonction $f$ est croissante jusqu'à $\mathrm{e}^{-2}$, puis décroissante. Son maximum est donc atteint en $\mathrm{e}^{-2}$ et il vaut $4\,\mathrm{e}^{-2}$.
4.
   1. **Premier intervalle.** Sur $]0\,;\,1]$, le maximum de $f$ est $4\,\mathrm{e}^{-2}\approx0{,}54$, plus petit que $2$. L'équation $f(x)=2$ n'a pas de solution dans cet intervalle.

      **Second intervalle.** Sur $[1\,;\,+\infty[$, la fonction $f$ est continue, car dérivable, et strictement croissante. De plus, $f(1)=0$ et $\lim\limits_{x\to+\infty}f(x)=+\infty$. Or $2$ appartient à $[0\,;\,+\infty[$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=2$ a une unique solution dans cet intervalle.

      **Conclusion.** L'équation $f(x)=2$ admet une unique solution $\alpha$ sur $]0\,;\,+\infty[$, et $\alpha>1$.
   2. À la calculatrice, $f(2{,}4)\approx1{,}84$ et $f(2{,}5)\approx2{,}10$. Donc $f(2{,}4)<2<f(2{,}5)$. La fonction $f$ est strictement croissante sur $[1\,;\,+\infty[$, donc :

      $$2{,}4<\alpha<2{,}5.$$
5.
   1. La fonction $f$ est continue sur $[a\,;\,1]$. Elle y est positive, car $x>0$ et $(\ln x)^2\geqslant0$.

      L'intégrale $\displaystyle\int_a^1f(x)\,\mathrm{d}x$ est donc l'aire, en unités d'aire, du domaine délimité par la courbe de $f$, l'axe des abscisses et les droites d'équations $x=a$ et $x=1$.
   2. On pose $u(x)=(\ln x)^2$ et $v'(x)=x$. Alors :

      $$u'(x)=\dfrac{2\ln x}{x}\quad\text{et}\quad v(x)=\dfrac{x^2}{2}$$

      Les fonctions $u$ et $v$ sont dérivables sur $[a\,;\,1]$ et leurs dérivées sont continues. On intègre par parties :

      $$\begin{array}{l}\displaystyle\int_a^1f(x)\,\mathrm{d}x\\
      \;\\
      =\,\Big[\dfrac{x^2}{2}(\ln x)^2\Big]_a^1\;-\;\displaystyle\int_a^1\dfrac{x^2}{2}\times\dfrac{2\ln x}{x}\,\mathrm{d}x\end{array}$$

      Comme $\ln1=0$, le crochet vaut $0-\dfrac{a^2}{2}(\ln a)^2$. Dans l'intégrale, le produit se simplifie en $x\ln x$. Donc :

      $$\begin{array}{l}\displaystyle\int_a^1f(x)\,\mathrm{d}x\\
      \;\\
      =-\dfrac{a^2}{2}(\ln a)^2-\displaystyle\int_a^1x\ln x\,\mathrm{d}x.\end{array}$$

      *Remarque :* le sujet original écrivait la dernière intégrale de $1$ à $a$. C'était une erreur : son signe change, et l'égalité est fausse dès que $a<1$. Les bornes ont été corrigées dans l'énoncé.
   3. On calcule la dernière intégrale. On pose $u(x)=\ln x$ et $v'(x)=x$. Alors :

      $$u'(x)=\dfrac{1}{x}\quad\text{et}\quad v(x)=\dfrac{x^2}{2}$$

      Ces fonctions sont dérivables sur $[a\,;\,1]$, à dérivées continues. On intègre par parties :

      $$\begin{array}{l}\displaystyle\int_a^1x\ln x\,\mathrm{d}x\\
      \;\\
      =\,\Big[\dfrac{x^2}{2}\ln x\Big]_a^1\;-\;\displaystyle\int_a^1\dfrac{x}{2}\,\mathrm{d}x\\
      \;\\
      =-\dfrac{a^2}{2}\ln a-\Big[\dfrac{x^2}{4}\Big]_a^1\\
      \;\\
      =-\dfrac{a^2}{2}\ln a-\dfrac{1}{4}+\dfrac{a^2}{4}\end{array}$$

      On remplace dans l'égalité de la question précédente, en changeant les signes :

      $$\begin{array}{l}\displaystyle\int_a^1f(x)\,\mathrm{d}x\\
      \;\\
      =-\dfrac{a^2}{2}(\ln a)^2+\dfrac{a^2}{2}\ln a+\dfrac{1}{4}-\dfrac{a^2}{4}.\end{array}$$
   4. On étudie chaque terme quand $a$ tend vers $0$. Par croissances comparées, $\lim\limits_{a\to0}a\ln a=0$. On fait apparaître ce produit :

      $$\begin{array}{l}a^2(\ln a)^2=(a\ln a)^2\\
      a^2\ln a=a\times a\ln a\end{array}$$

      Ces deux expressions tendent donc vers $0$. Comme $\lim\limits_{a\to0}\dfrac{a^2}{4}=0$, il reste par somme :

      $$\lim\limits_{a\to0}\displaystyle\int_a^1f(x)\,\mathrm{d}x=\dfrac{1}{4}.$$

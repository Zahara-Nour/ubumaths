**Partie A**

1.
   1. Si $-1\leqslant x\leqslant1$, alors $x^2\leqslant1$, donc $1-x^2\geqslant0$. De plus, $\mathrm{e}^{x}>0$. Le produit $f(x)$ est donc positif ou nul.
   2. On pose $u(x)=1-x^2$ et $v'(x)=\mathrm{e}^{x}$. Alors $u'(x)=-2x$ et $v(x)=\mathrm{e}^{x}$. Les fonctions $u$ et $v$ sont dérivables sur $[-1\,;\,1]$, et leurs dérivées sont continues. L'intégration par parties donne :

      $$\begin{array}{rcl}\displaystyle\int_{-1}^{1}f(x)\,\mathrm{d}x&=&\Big[u(x)\,v(x)\Big]_{-1}^{1}\\
      &&-\displaystyle\int_{-1}^{1}u'(x)\,v(x)\,\mathrm{d}x\end{array}$$

      Or $u(1)=0$ et $u(-1)=0$, donc le crochet est nul. Il reste :

      $$\int_{-1}^{1}f(x)\,\mathrm{d}x=-\int_{-1}^{1}(-2x)\,\mathrm{e}^{x}\,\mathrm{d}x$$

      Par linéarité de l'intégrale, on obtient :

      $$\int_{-1}^{1}f(x)\,\mathrm{d}x=2\int_{-1}^{1}x\,\mathrm{e}^{x}\,\mathrm{d}x.$$
2. On calcule $\displaystyle\int_{-1}^{1}x\,\mathrm{e}^{x}\,\mathrm{d}x$ par une seconde intégration par parties, avec $u(x)=x$ et $v'(x)=\mathrm{e}^{x}$, donc $u'(x)=1$ et $v(x)=\mathrm{e}^{x}$ :

   $$\int_{-1}^{1}x\,\mathrm{e}^{x}\,\mathrm{d}x=\,\Big[x\,\mathrm{e}^{x}\Big]_{-1}^{1}\;-\;\int_{-1}^{1}\mathrm{e}^{x}\,\mathrm{d}x$$

   Or $\Big[x\,\mathrm{e}^{x}\Big]_{-1}^{1}\;=\mathrm{e}+\mathrm{e}^{-1}$ et $\displaystyle\int_{-1}^{1}\mathrm{e}^{x}\,\mathrm{d}x=\mathrm{e}-\mathrm{e}^{-1}$. Donc :

   $$\int_{-1}^{1}x\,\mathrm{e}^{x}\,\mathrm{d}x=2\,\mathrm{e}^{-1}$$

   La fonction $f$ est continue et positive sur $[-1\,;\,1]$, et l'unité du repère est $1$ cm. L'aire de la surface, en $\text{cm}^2$, est donc :

   $$S=\int_{-1}^{1}f(x)\,\mathrm{d}x=2\times2\,\mathrm{e}^{-1}=4\,\mathrm{e}^{-1}$$

   Le volume vaut $V=3S=12\,\mathrm{e}^{-1}\approx4{,}41$. Arrondi à $0{,}1~\text{cm}^3$ près, il est bien égal à $4{,}4~\text{cm}^3$.

**Partie B**

1.
   1. On a $\lim\limits_{q\to+\infty}\ln q=+\infty$, donc $\lim\limits_{q\to+\infty}(2-3\ln q)=-\infty$. De plus, $\lim\limits_{q\to+\infty}8q^2=+\infty$. Par produit, puis par somme :

      $$\lim\limits_{q\to+\infty}B(q)=-\infty.$$
   2. On dérive un produit. Pour tout $q\geqslant0{,}01$ :

      $$\begin{array}{rcl}B'(q)&=&16q(2-3\ln q)+8q^2\times\left(-\dfrac{3}{q}\right)\\
      &=&32q-48q\ln q-24q\\
      &=&8q-48q\ln q\\
      &=&8q(1-6\ln q).\end{array}$$
   3. Comme $q>0$, $B'(q)$ a le signe de $1-6\ln q$. La fonction exponentielle est strictement croissante, donc :

      $$\begin{array}{rcl}1-6\ln q>0&\iff&\ln q<\dfrac{1}{6}\\
      &\iff&q<\mathrm{e}^{1/6}\end{array}$$

      On note $q_0=\mathrm{e}^{1/6}\approx1{,}18$. On calcule le maximum, avec $\ln q_0=\dfrac{1}{6}$ et $q_0^2=\mathrm{e}^{1/3}$ :

      $$B(q_0)=8\,\mathrm{e}^{1/3}\left(2-\dfrac{3}{6}\right)-3=12\,\mathrm{e}^{1/3}-3$$

      et, à la calculatrice, $B(0{,}01)\approx-2{,}99$.

      ```variation
      variable: q
      domain: 0.01, q_0, +inf

      sign: B'(q)
        0.01,q_0: +
        q_0: z
        q_0,+inf: -

      variation: B(q)
        0.01: B(0.01), bottom
        q_0: B(q_0), top
        +inf: -inf, bottom
      ```

      La fonction $B$ est donc strictement croissante sur $[0{,}01\,;\,q_0]$ et strictement décroissante sur $[q_0\,;\,+\infty[$.
   4. Le maximum de $B$ est $B(q_0)=12\,\mathrm{e}^{1/3}-3\approx13{,}747$, en dizaines d'euros. Le bénéfice maximal que peut espérer l'artisan est donc d'environ **137 euros**.
2.
   1. L'intervalle $[1{,}2\,;\,+\infty[$ est contenu dans $[q_0\,;\,+\infty[$, car $q_0\approx1{,}18$. Sur cet intervalle, la fonction $B$ est continue, car dérivable, et strictement décroissante.

      De plus, $B(1{,}2)\approx13{,}74$, qui est plus grand que $10$, et $\lim\limits_{q\to+\infty}B(q)=-\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $B(q)=10$ admet une unique solution $\beta$ sur $[1{,}2\,;\,+\infty[$.

      À la calculatrice, $B(1{,}558)\approx10{,}007$ et $B(1{,}559)\approx9{,}986$. Donc $1{,}558<\beta<1{,}559$ : une valeur approchée de $\beta$ à $10^{-3}$ près est $1{,}558$.
   2. Un bénéfice de 100 euros correspond à $B(q)=10$. D'après les variations de $B$ :

      – sur $[0{,}01\,;\,q_0]$, $B$ est strictement croissante et $B(\alpha)=10$, donc $B(q)>10$ pour $\alpha<q\leqslant q_0$ ;

      – sur $[q_0\,;\,+\infty[$, $B$ est strictement décroissante et $B(\beta)=10$, donc $B(q)>10$ pour $q_0\leqslant q<\beta$.

      Ainsi, $B(q)>10$ équivaut à $\alpha<q<\beta$. Le nombre de bonbons est $100q$, compris entre $100\alpha\approx75{,}7$ et $100\beta\approx155{,}8$. C'est un nombre entier.

      L'artisan doit donc vendre **au minimum 76 bonbons et au maximum 155 bonbons**.

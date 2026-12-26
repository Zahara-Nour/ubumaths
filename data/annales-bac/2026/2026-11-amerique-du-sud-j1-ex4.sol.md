**Partie A**

1.
   1. **En $0$.** On développe : $f(x)=2x-x\ln(x)$. Par croissances comparées, $\lim\limits_{x\to0}x\ln(x)=0$. De plus $\lim\limits_{x\to0}2x=0$, donc par différence :

      $$\lim\limits_{x\to0}f(x)=0.$$

      **En $+\infty$.** On a $\lim\limits_{x\to+\infty}\ln(x)=+\infty$, donc $\lim\limits_{x\to+\infty}\left(2-\ln(x)\right)=-\infty$. Par produit avec $x$, qui tend vers $+\infty$ :

      $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
   2. On dérive un produit. Pour tout $x$ de $]0\,;\,+\infty[$ :

      $$\begin{array}{rcl}f'(x)&=&1\times\left(2-\ln(x)\right)+x\times\left(-\dfrac{1}{x}\right)\\
      &=&2-\ln(x)-1\\
      &=&1-\ln(x).\end{array}$$
   3. On étudie le signe de $f'(x)$. La fonction exponentielle est strictement croissante, donc :

      $$1-\ln(x)>0\iff\ln(x)<1\iff x<\mathrm{e}$$

      De même, $f'(x)<0$ équivaut à $x>\mathrm{e}$. Enfin $f(\mathrm{e})=\mathrm{e}\left(2-1\right)=\mathrm{e}$.

      ```variation
      variable: x
      domain: ]0, \mathrm{e}, +inf

      sign: f'(x)
        0: ||
        0,\mathrm{e}: +
        \mathrm{e}: z
        \mathrm{e},+inf: -

      variation: f(x)
        0: ||, right, 0, bottom
        \mathrm{e}: \mathrm{e}, top
        +inf: -inf, bottom
      ```

      La fonction $f$ est strictement croissante sur $]0\,;\,\mathrm{e}]$ et strictement décroissante sur $[\mathrm{e}\,;\,+\infty[$.
2. Soit $x\geqslant\mathrm{e}^2$. La fonction $\ln$ est croissante, donc $\ln(x)\geqslant\ln\left(\mathrm{e}^2\right)=2$, d'où $2-\ln(x)\leqslant0$. Comme $x>0$, le produit $x\left(2-\ln(x)\right)$ est négatif ou nul : $f(x)\leqslant0$.
3.
   1. La fonction $f$ est dérivable, donc continue, sur $\left[\mathrm{e}^2\,;\,\mathrm{e}^3\right]$. Elle y est strictement décroissante, car $\mathrm{e}^2>\mathrm{e}$. De plus :

      $$\begin{array}{rcl}f\left(\mathrm{e}^2\right)&=&\mathrm{e}^2(2-2)=0\\
      f\left(\mathrm{e}^3\right)&=&\mathrm{e}^3(2-3)=-\mathrm{e}^3\end{array}$$

      Or $-\mathrm{e}^3\approx-20{,}1$, donc $-1$ est compris entre $f\left(\mathrm{e}^3\right)$ et $f\left(\mathrm{e}^2\right)$. D'après le théorème des valeurs intermédiaires, dans le cas d'une fonction continue et strictement monotone, l'équation $f(x)=-1$ admet une unique solution $\alpha$ sur $\left[\mathrm{e}^2\,;\,\mathrm{e}^3\right]$.
   2. À la calculatrice, $f(8{,}3)\approx-0{,}96$ et $f(8{,}4)\approx-1{,}08$. Ainsi $f(8{,}3)>-1>f(8{,}4).$ Comme $f$ est décroissante sur cet intervalle :

      $$8{,}3<\alpha<8{,}4.$$
   3. Par définition, $f(\alpha)=-1$, c'est-à-dire $\alpha\left(2-\ln(\alpha)\right)=-1$. Comme $\alpha$ n'est pas nul, on divise par $\alpha$ :

      $$2-\ln(\alpha)=-\dfrac{1}{\alpha}$$

      Donc $\ln(\alpha)=2+\dfrac{1}{\alpha}$.

**Partie B**

1. On note $\mathcal{P}(n)$ la propriété : $0{,}1\leqslant u_n\leqslant\mathrm{e}$.
   - **Initialisation.** $u_0=0{,}1$ et $0{,}1\leqslant0{,}1\leqslant\mathrm{e}$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0{,}1\leqslant u_n\leqslant\mathrm{e}$. La fonction $f$ est croissante sur $]0\,;\,\mathrm{e}]$, donc :

     $$f(0{,}1)\leqslant f(u_n)\leqslant f(\mathrm{e})$$

     Or $f(u_n)=u_{n+1}$, $f(\mathrm{e})=\mathrm{e}$ et $f(0{,}1)=0{,}1\left(2-\ln(0{,}1)\right)\approx0{,}43$, donc $f(0{,}1)\geqslant0{,}1$. On obtient $0{,}1\leqslant u_{n+1}\leqslant\mathrm{e}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $0{,}1\leqslant u_n\leqslant\mathrm{e}$.
2. La suite $(u_n)$ est croissante et majorée par $\mathrm{e}$ d'après la question précédente. Toute suite croissante et majorée converge, donc $(u_n)$ converge.
3. Pour tout entier naturel $n$, $0{,}1\leqslant u_n\leqslant\mathrm{e}$. En passant à la limite, $0{,}1\leqslant L\leqslant\mathrm{e}$ : en particulier, $L$ n'est pas nul.

   La limite $L$ vérifie $L\left(2-\ln(L)\right)=L$. On divise par $L$ :

   $$2-\ln(L)=1\iff\ln(L)=1\iff L=\mathrm{e}$$

   La suite $(u_n)$ converge donc vers $L=\mathrm{e}$.

**Partie C**

1. On pose, pour tout $x$ de $\left[\mathrm{e}^2\,;\,\alpha\right]$ :

   $$\begin{cases}u'(x)=x\\
   v(x)=\ln(x)\end{cases}\quad\text{et}\quad\begin{cases}u(x)=\tfrac{x^2}{2}\\
   v'(x)=\tfrac{1}{x}\end{cases}$$

   Les fonctions $u$ et $v$ sont dérivables, et leurs dérivées sont continues sur $\left[\mathrm{e}^2\,;\,\alpha\right]$. En notant $I$ l'intégrale cherchée, l'intégration par parties donne :

   $$I=\,\Big[\dfrac{x^2}{2}\ln(x)\Big]_{\mathrm{e}^2}^{\alpha}\;-\;\displaystyle\int_{\mathrm{e}^2}^{\alpha}\dfrac{x}{2}\,\mathrm{d}x$$

   On calcule le crochet, avec $\ln\left(\mathrm{e}^2\right)=2$ et $\left(\mathrm{e}^2\right)^2=\mathrm{e}^4$ :

   $$\Big[\dfrac{x^2}{2}\ln(x)\Big]_{\mathrm{e}^2}^{\alpha}\;=\;\dfrac{\alpha^2}{2}\ln\alpha-\mathrm{e}^4$$

   puis l'intégrale restante :

   $$\displaystyle\int_{\mathrm{e}^2}^{\alpha}\dfrac{x}{2}\,\mathrm{d}x=\,\Big[\dfrac{x^2}{4}\Big]_{\mathrm{e}^2}^{\alpha}\;=\;\dfrac{\alpha^2-\mathrm{e}^4}{4}$$

   On met tout au même dénominateur :

   $$I=\dfrac{2\alpha^2\ln\alpha-4\mathrm{e}^4-\alpha^2+\mathrm{e}^4}{4}$$

   c'est-à-dire, en factorisant par $\alpha^2$ :

   $$I=\dfrac{\alpha^2\left(2\ln\alpha-1\right)-3\mathrm{e}^4}{4}.$$
2.
   1. La fonction $f$ est continue et négative ou nulle sur $\left[\mathrm{e}^2\,;\,\alpha\right]$. L'aire est donc l'opposé de l'intégrale de $f$ :

      $$\mathcal{A}=-\displaystyle\int_{\mathrm{e}^2}^{\alpha}f(x)\,\mathrm{d}x$$

      Or $-f(x)=x\ln(x)-2x$. Par linéarité de l'intégrale :

      $$\mathcal{A}=\displaystyle\int_{\mathrm{e}^2}^{\alpha}x\ln(x)\,\mathrm{d}x\;-\;\displaystyle\int_{\mathrm{e}^2}^{\alpha}2x\,\mathrm{d}x.$$
   2. On sait que $\ln\alpha=2+\dfrac{1}{\alpha}$, donc :

      $$\begin{array}{rcl}\alpha^2\left(2\ln\alpha-1\right)&=&\alpha^2\left(3+\dfrac{2}{\alpha}\right)\\
      &=&3\alpha^2+2\alpha\end{array}$$

      D'après la question 1, la première intégrale vaut donc :

      $$\dfrac{3\alpha^2+2\alpha-3\mathrm{e}^4}{4}$$

      La seconde se calcule avec la primitive $x\mapsto x^2$ :

      $$\displaystyle\int_{\mathrm{e}^2}^{\alpha}2x\,\mathrm{d}x=\,\Big[x^2\Big]_{\mathrm{e}^2}^{\alpha}\;=\;\alpha^2-\mathrm{e}^4$$

      Par différence :

      $$\mathcal{A}=\dfrac{3\alpha^2+2\alpha-3\mathrm{e}^4-4\alpha^2+4\mathrm{e}^4}{4}$$

      c'est-à-dire :

      $$\mathcal{A}=\dfrac{2\alpha-\alpha^2+\mathrm{e}^4}{4}=\dfrac{\alpha\left(2-\alpha\right)+\mathrm{e}^4}{4}.$$

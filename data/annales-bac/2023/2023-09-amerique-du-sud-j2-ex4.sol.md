**Partie A**

1. On a $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$, donc $\lim\limits_{x\to+\infty}\left(1+\mathrm{e}^{-x}\right)=1$. La fonction $\ln$ est continue en $1$, donc :

   $$\lim\limits_{x\to+\infty}\ln\left(1+\mathrm{e}^{-x}\right)=\ln(1)=0$$

   Or $\lim\limits_{x\to+\infty}\dfrac{1}{4}x=+\infty$. Par somme, $\lim\limits_{x\to+\infty}f(x)=+\infty.$
2.
   1. La dérivée de $\ln(u)$ est $\dfrac{u'}{u}$. Ici $u(x)=1+\mathrm{e}^{-x}$ et $u'(x)=-\mathrm{e}^{-x}$. Pour tout réel $x$ :

      $$f'(x)=\dfrac{-\mathrm{e}^{-x}}{1+\mathrm{e}^{-x}}+\dfrac{1}{4}$$

      On multiplie le numérateur et le dénominateur de la première fraction par $\mathrm{e}^{x}$, avec $\mathrm{e}^{x}\times\mathrm{e}^{-x}=1$ :

      $$f'(x)=\dfrac{-1}{\mathrm{e}^{x}+1}+\dfrac{1}{4}$$

      On réduit au même dénominateur :

      $$f'(x)=\dfrac{-4+\mathrm{e}^{x}+1}{4\left(\mathrm{e}^{x}+1\right)}=\dfrac{\mathrm{e}^{x}-3}{4\left(\mathrm{e}^{x}+1\right)}.$$
   2. Pour tout réel $x$, $4\left(\mathrm{e}^{x}+1\right)>0$ : $f'(x)$ a le signe de $\mathrm{e}^{x}-3$. Or $\mathrm{e}^{x}-3>0$ équivaut à $\mathrm{e}^{x}>3$, c'est-à-dire à $x>\ln(3).$

      ```variation
      variable: x
      domain: -inf, \ln 3, +inf

      sign: f'(x)
        -inf,\ln 3: -
        \ln 3: z
        \ln 3,+inf: +

      variation: f(x)
        -inf: \;, top
        \ln 3: \;, bottom
        +inf: +inf, top
      ```

      La fonction $f$ est strictement décroissante sur $]{-}\infty\,;\,\ln(3)]$ et strictement croissante sur $[\ln(3)\,;\,+\infty[.$
   3. On a $\ln(3)\approx1{,}1$, donc $\ln(3)<2$ : la fonction $f$ est strictement croissante sur $[2\,;\,5]$. Elle est continue sur cet intervalle, car dérivable.

      À la calculatrice, $f(2)\approx0{,}63$ et $f(5)\approx1{,}26$. Donc $f(2)<1<f(5).$

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=1$ admet une unique solution $\alpha$ dans $[2\,;\,5].$

**Partie B**

1.
   1. Pour tout réel $x$, $\mathrm{e}^{x}>0$ et $\left(\mathrm{e}^{x}+1\right)^2>0$. Donc $f''(x)>0.$
   2. La dérivée seconde $f''$ est positive sur $\mathbb{R}$ : la fonction $f$ est convexe sur $\mathbb{R}$. On en tire deux informations.

      **La courbe est au-dessus de $[PQ]$.** La courbe d'une fonction convexe est au-dessus de ses tangentes. $\mathcal{C}_f$ est donc au-dessus de $\Delta$, qui porte le côté $[PQ].$

      **La courbe est en dessous de $[MN]$.** Entre deux de ses points, la courbe d'une fonction convexe est en dessous de la sécante qui les joint. Sur $[-\alpha\,;\,\alpha]$, $\mathcal{C}_f$ est donc en dessous du segment $[MN].$

      Enfin, les côtés $[NP]$ et $[MQ]$ sont portés par les droites d'équations $x=-\alpha$ et $x=\alpha$, qui limitent l'intervalle.

      Sur $[-\alpha\,;\,\alpha]$, la portion de $\mathcal{C}_f$ est donc bien inscrite dans le quadrilatère $MNPQ.$
2.
   1. Par définition de $f$ :

      $$f(-\alpha)=\ln\left(1+\mathrm{e}^{\alpha}\right)-\dfrac{1}{4}\alpha$$

      On factorise par $\mathrm{e}^{\alpha}$ dans le logarithme : $1+\mathrm{e}^{\alpha}=\mathrm{e}^{\alpha}\left(\mathrm{e}^{-\alpha}+1\right)$. Le logarithme d'un produit est la somme des logarithmes, donc :

      $$\begin{array}{rcl}\ln\left(1+\mathrm{e}^{\alpha}\right)&=&\ln\left(\mathrm{e}^{\alpha}\right)+\ln\left(\mathrm{e}^{-\alpha}+1\right)\\
      &=&\alpha+\ln\left(\mathrm{e}^{-\alpha}+1\right)\end{array}$$

      Or $\alpha-\dfrac{1}{4}\alpha=\dfrac{3}{4}\alpha$, donc :

      $$f(-\alpha)=\ln\left(\mathrm{e}^{-\alpha}+1\right)+\dfrac{3}{4}\alpha.$$
   2. On va montrer que $\overrightarrow{QM}\,=\,\overrightarrow{PN}.$

      **Équation de $\Delta$.** On a $f(0)=\ln(2)$ et $f'(0)=\dfrac{1-3}{4\times2}=-\dfrac{1}{4}$. La tangente $\Delta$ a donc pour équation :

      $$y=-\dfrac{1}{4}x+\ln(2)$$

      Les ordonnées de $Q$ et de $P$ sont donc :

      $$y_Q=-\dfrac{1}{4}\alpha+\ln(2)$$

      et

      $$y_P=\dfrac{1}{4}\alpha+\ln(2)$$

      **Vecteur $\overrightarrow{QM}$.** Les points $Q$ et $M$ ont la même abscisse $\alpha$ : la première coordonnée est nulle. La seconde est $f(\alpha)-y_Q$, avec $f(\alpha)=\ln\left(1+\mathrm{e}^{-\alpha}\right)+\dfrac{1}{4}\alpha$. Donc :

      $$f(\alpha)-y_Q=\ln\left(1+\mathrm{e}^{-\alpha}\right)+\dfrac{1}{2}\alpha-\ln(2)$$

      **Vecteur $\overrightarrow{PN}$.** Les points $P$ et $N$ ont la même abscisse $-\alpha$ : la première coordonnée est nulle. La seconde est $f(-\alpha)-y_P$. D'après la question précédente :

      $$f(-\alpha)-y_P=\ln\left(\mathrm{e}^{-\alpha}+1\right)+\dfrac{1}{2}\alpha-\ln(2)$$

      Les deux vecteurs ont les mêmes coordonnées, donc $\overrightarrow{QM}\,=\,\overrightarrow{PN}$. Le quadrilatère $MNPQ$ est un parallélogramme.

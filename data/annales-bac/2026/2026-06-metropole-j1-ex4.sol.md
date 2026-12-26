**Partie A**

1. La courbe passe par le point $A(0\,;\,1)$, donc $f(0)=1$. Or :

   $$f(0)=a+\dfrac{b\ln(1)}{1}=a,\quad\text{car }\ln(1)=0.$$

   Donc $a=1$.

   *Remarque :* le graphique montre aussi un petit morceau de la courbe à gauche de $0$. C'est possible, car $f$ est définie sur $]{-}1\,;\,+\infty[$.
2.
   1. Le nombre $f'(0)$ est le coefficient directeur de la tangente $T_A$ à la courbe au point d'abscisse $0$.

      Sur le graphique, $T_A$ passe par $A(0\,;\,1)$ et par le point de coordonnées $(1\,;\,5)$. Donc :

      $$f'(0)=\dfrac{5-1}{1-0}=4.$$
   2. Sur le graphique, au voisinage du point d'abscisse $1$, la courbe est située sous ses tangentes : la fonction $f$ y est concave. Donc $f''(1)$ est négatif.
3.
   1. La fonction $f$ est la somme de la constante $a$ et du quotient $\dfrac{u}{v}$, où $u(x)=b\ln(x+1)$ et $v(x)=x+1$. Les fonctions $u$ et $v$ sont dérivables sur $]{-}1\,;\,+\infty[$ et $v$ ne s'y annule pas. On a :

      $$u'(x)=\dfrac{b}{x+1}\quad\text{et}\quad v'(x)=1$$

      Donc $u'(x)\,v(x)-u(x)\,v'(x)=b-b\ln(x+1)$ et, pour tout $x>-1$ :

      $$f'(x)=\dfrac{b-b\ln(x+1)}{(x+1)^2}$$

      En factorisant par $b$, on obtient bien :

      $$f'(x)=\dfrac{b\left(1-\ln(x+1)\right)}{(x+1)^2}.$$
   2. En remplaçant $x$ par $0$ :

      $$f'(0)=\dfrac{b\left(1-\ln(1)\right)}{1^2}=b$$

      Or $f'(0)=4$ d'après la question 2. a). Donc $b=4$.

**Partie B**

1. On pose $X=x+1$. Si $x$ tend vers $+\infty,$ alors $X$ tend aussi vers $+\infty$. Par croissances comparées :

   $$\lim\limits_{X\to+\infty}\dfrac{\ln X}{X}=0$$

   Donc $\lim\limits_{x\to+\infty}\dfrac{4\ln(x+1)}{x+1}=0$ et, par somme, $\lim\limits_{x\to+\infty}f(x)=1$.

   La droite d'équation $y=1$ est donc asymptote horizontale à la courbe de $f$ en $+\infty$.
2. Pour tout $x>-1$, comme la fonction exponentielle est strictement croissante :

   $$\begin{array}{rcl}1-\ln(x+1)>0&\iff&\ln(x+1)<1\\
   &\iff&x+1<\mathrm{e}\\
   &\iff&x<\mathrm{e}-1\end{array}$$

   L'ensemble des solutions est $]{-}1\,;\,\mathrm{e}-1[$.
3. D'après la partie A, avec $b=4$, pour tout $x>-1$ :

   $$f'(x)=\dfrac{4\left(1-\ln(x+1)\right)}{(x+1)^2}$$

   Comme $4>0$ et $(x+1)^2>0$, $f'(x)$ a le signe de $1-\ln(x+1)$. D'après la question précédente, $f'(x)$ est strictement positif sur $]{-}1\,;\,\mathrm{e}-1[$. De même, $f'(x)$ s'annule en $\mathrm{e}-1$ et il est strictement négatif sur $]\mathrm{e}-1\,;\,+\infty[$.

   Le maximum de $f$ est atteint en $\mathrm{e}-1$. Il vaut :

   $$f(\mathrm{e}-1)=1+\dfrac{4\ln(\mathrm{e})}{\mathrm{e}}=1+\dfrac{4}{\mathrm{e}}$$

   La limite en $-1$ est admise et la limite en $+\infty$ a été calculée à la question 1. On note $x_0=\mathrm{e}-1$ dans le tableau, avec $f(x_0)=1+\dfrac{4}{\mathrm{e}}$.

   ```variation
   variable: x
   domain: ]-1, x_0, +inf

   sign: f'(x)
     -1: ||
     -1,x_0: +
     x_0: z
     x_0,+inf: -

   variation: f(x)
     -1: ||, right, -inf, bottom
     x_0: f(x_0), top
     +inf: 1, bottom
   ```
4. Comme $\mathrm{e}-1\approx1{,}72$, l'intervalle $[2\,;\,+\infty[$ est contenu dans $[\mathrm{e}-1\,;\,+\infty[$.

   Sur $[2\,;\,+\infty[$, la fonction $f$ est continue, car elle est dérivable, et strictement décroissante. De plus, $f(2)=1+\dfrac{4\ln3}{3}\approx2{,}46$ et $\lim\limits_{x\to+\infty}f(x)=1$.

   Or $1{,}5$ est compris entre $1$ et $f(2)$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=1{,}5$ admet une unique solution dans $[2\,;\,+\infty[$.

   À la calculatrice, $f(25{,}05)\approx1{,}5006$ et $f(25{,}15)\approx1{,}4993$. La solution est donc comprise entre $25{,}05$ et $25{,}15$ : sa valeur arrondie à $10^{-1}$ est $25{,}1$.
5.
   1. On pose $u(x)=\ln(x+1)$. Alors $u'(x)=\dfrac{1}{x+1}$, et la fonction à intégrer est $u'\times u$. Une primitive sur $[0\,;\,2]$ est donc la fonction $x\mapsto\dfrac{1}{2}\left(\ln(x+1)\right)^2$. On en déduit :

      $$\int_0^2\dfrac{\ln(x+1)}{x+1}\,\mathrm{d}x\,=\,\Big[\dfrac{1}{2}\left(\ln(x+1)\right)^2\Big]_0^2$$

      Cette intégrale vaut $\dfrac{1}{2}(\ln3)^2-\dfrac{1}{2}(\ln1)^2$. Comme $\ln1=0$, on obtient bien :

      $$\int_0^2\dfrac{\ln(x+1)}{x+1}\,\mathrm{d}x=\dfrac{1}{2}(\ln3)^2.$$
   2. Pour $x\in[0\,;\,2]$, on a $x+1\geqslant1$, donc $\ln(x+1)\geqslant0$ et $f(x)\geqslant1$. La fonction $f$ est continue et positive sur $[0\,;\,2]$ : l'aire cherchée est l'intégrale de $f$ entre $0$ et $2$.

      Par linéarité de l'intégrale, elle est égale à :

      $$\int_0^2 1\,\mathrm{d}x+4\int_0^2\dfrac{\ln(x+1)}{x+1}\,\mathrm{d}x$$

      soit $2+4\times\dfrac{1}{2}(\ln3)^2$.

      L'aire du domaine est donc $2+2(\ln3)^2$ unités d'aire, soit environ $4{,}41$ unités d'aire.

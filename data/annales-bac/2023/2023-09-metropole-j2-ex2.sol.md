1.
   1. Le coefficient directeur de la tangente à $C$ au point d'abscisse $1$ est $f'(1)$. C'est l'ordonnée du point de $C'$ d'abscisse $1$. On lit $f'(1)=2$.
   2. La fonction $f$ est convexe sur un intervalle lorsque sa dérivée $f'$ y est croissante. Or $C'$ descend jusqu'au point où sa tangente est $(T)$, d'abscisse environ $7{,}4$, puis elle monte.

      Le plus grand intervalle sur lequel $f$ est convexe est donc, par lecture graphique, environ $[7{,}4\,;\,+\infty[$.
2.
   1. On a $\lim\limits_{x\to+\infty}\ln x=+\infty$, donc $\lim\limits_{x\to+\infty}(2-\ln x)=-\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
   2. On a $\lim\limits_{x\to0}\ln x=-\infty$, donc $\lim\limits_{x\to0}(2-\ln x)=+\infty$. Par produit :

      $$\lim\limits_{x\to0}f(x)=-\infty.$$

      **Interprétation :** l'axe des ordonnées, d'équation $x=0$, est asymptote à la courbe $C$.
3. Les points d'intersection de $C$ et de l'axe des abscisses ont pour abscisses les solutions de $f(x)=0$ dans $]0\,;\,+\infty[$. Un produit est nul si et seulement si l'un de ses facteurs est nul :

   $$\begin{array}{rcl}f(x)=0&\iff&2-\ln x=0\ \text{ou}\ \ln x=0\\
   &\iff&\ln x=2\ \text{ou}\ \ln x=0\\
   &\iff&x=\mathrm{e}^2\ \text{ou}\ x=1\end{array}$$

   La courbe $C$ coupe l'axe des abscisses en exactement deux points, de coordonnées $(1\,;\,0)$ et $\left(\mathrm{e}^2\,;\,0\right)$.
4.
   1. On dérive $f$ comme un produit $u\times v$, avec $u(x)=2-\ln x$ et $v(x)=\ln x$. On a $u'(x)=-\dfrac{1}{x}$ et $v'(x)=\dfrac{1}{x}$. On obtient, pour tout $x>0$ :

      $$f'(x)=-\dfrac{1}{x}\times\ln x+(2-\ln x)\times\dfrac{1}{x}$$

      On met tout sur le dénominateur $x$ :

      $$f'(x)=\dfrac{2-2\ln x}{x}=\dfrac{2(1-\ln x)}{x}.$$
   2. Pour $x>0$, $f'(x)$ a le signe de $1-\ln x$. Or, par croissance de la fonction exponentielle :

      $$1-\ln x>0\iff\ln x<1\iff x<\mathrm{e}$$

      De même, $f'(x)=0$ équivaut à $x=\mathrm{e}$. De plus, $f(\mathrm{e})=(2-1)\times1=1$.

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
        \mathrm{e}: 1, top
        +inf: -inf, bottom
      ```

      La fonction $f$ est croissante sur $]0\,;\,\mathrm{e}]$, puis décroissante sur $[\mathrm{e}\,;\,+\infty[$.
5. Pour $x>0$, on a $x^2>0$, donc $f''(x)$ a le signe de $\ln x-2$. Or :

   $$\ln x-2\geqslant0\iff\ln x\geqslant2\iff x\geqslant\mathrm{e}^2$$

   Donc $f''(x)$ est positif sur $\left[\mathrm{e}^2\,;\,+\infty\right[$ et strictement négatif sur $\left]0\,;\,\mathrm{e}^2\right[$. Le plus grand intervalle sur lequel $f$ est convexe est $\left[\mathrm{e}^2\,;\,+\infty\right[$.

   La dérivée seconde s'annule en changeant de signe en $\mathrm{e}^2$ seulement. La courbe $C$ a donc un unique point d'inflexion, d'abscisse $\mathrm{e}^2$. Son ordonnée est :

   $$f\left(\mathrm{e}^2\right)=(2-2)\times2=0$$

   Le point d'inflexion a pour coordonnées $\left(\mathrm{e}^2\,;\,0\right)$. C'est l'un des points trouvés à la question 3.

   *Vérification :* $\mathrm{e}^2\approx7{,}39$, ce qui est cohérent avec la lecture graphique de la question 1.

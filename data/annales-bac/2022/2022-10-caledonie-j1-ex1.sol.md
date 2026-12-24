1.
   1. Quand $x$ tend vers $0$, $x^2-6x$ tend vers $0$ et $\ln(x)$ tend vers $-\infty$. Par somme :

      $$\lim\limits_{x\to0}f(x)=-\infty.$$

      **Interprétation :** la droite d'équation $x=0,$ c'est-à-dire l'axe des ordonnées, est une asymptote verticale à $\mathcal{C}_f$.
   2. La somme $x^2-6x$ est une forme indéterminée. On met $x$ en facteur dans ces deux termes. Pour tout $x>0$ :

      $$f(x)=x(x-6)+4\ln(x)$$

      Quand $x$ tend vers $+\infty$, $x$ et $x-6$ tendent vers $+\infty$, donc leur produit aussi. De plus, $4\ln(x)$ tend vers $+\infty$. Par somme :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
2.
   1. Pour tout $x>0$ :

      $$f'(x)=2x-6+\dfrac{4}{x}=\dfrac{2x^2-6x+4}{x}.$$
   2. Comme $x>0$, $f'(x)$ a le signe du trinôme $2x^2-6x+4$. Son discriminant est $\Delta=(-6)^2-4\times2\times4=4$. Ses racines sont :

      $$\dfrac{6-2}{4}=1\quad\text{et}\quad\dfrac{6+2}{4}=2$$

      Le coefficient de $x^2$ est positif : le trinôme est négatif entre ses racines, positif à l'extérieur.

      On calcule $f(1)=1-6+4\ln(1)=-5$ et $f(2)=4-12+4\ln(2)=-8+4\ln(2)$.

      ```variation
      variable: x
      domain: ]0, 1, 2, +inf

      sign: f'(x)
        0: ||
        0,1: +
        1: z
        1,2: -
        2: z
        2,+inf: +

      variation: f(x)
        0: ||, right, -inf, bottom
        1: -5, top
        2: f(2), bottom
        +inf: +inf, top
      ```

      La fonction $f$ est donc croissante sur $]0\,;\,1]$, décroissante sur $[1\,;\,2]$, puis croissante sur $[2\,;\,+\infty[$.
3. La fonction $f$ est dérivable, donc continue, sur $[4\,;\,5]$. D'après la question 2, elle y est strictement croissante.

   De plus, à la calculatrice :

   $$f(4)=-8+4\ln(4)\approx-2{,}5$$

   et

   $$f(5)=-5+4\ln(5)\approx1{,}4$$

   Le nombre $0$ est donc compris entre $f(4)$ et $f(5)$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution dans $[4\,;\,5]$.
4.
   1. Comme $x^2>0$, $f''(x)$ a le signe de $2x^2-4=2(x^2-2)$. Or $x>0$. On distingue trois cas.

      **Si $0<x<\sqrt{2}$**, alors $x^2<2$ et $f''(x)<0$.

      **Si $x=\sqrt{2}$**, alors $x^2=2$ et $f''(x)=0$.

      **Si $x>\sqrt{2}$**, alors $x^2>2$ et $f''(x)>0$.

      La fonction $f$ est donc concave sur $\left]0\,;\,\sqrt{2}\right]$ et convexe sur $\left[\sqrt{2}\,;\,+\infty\right[$.

      La dérivée seconde s'annule en changeant de signe en $\sqrt{2}$ et nulle part ailleurs. Donc $\mathcal{C}_f$ a un unique point d'inflexion, d'abscisse $\sqrt{2}$. Son ordonnée est :

      $$\begin{array}{rcl}f\left(\sqrt{2}\right)&=&2-6\sqrt{2}+4\ln\left(\sqrt{2}\right)\\
      &=&2-6\sqrt{2}+2\ln(2)\end{array}$$

      car $\ln\left(\sqrt{2}\right)=\dfrac{1}{2}\ln(2)$. Le point d'inflexion a donc pour coordonnées $\left(\sqrt{2}\,;\,2-6\sqrt{2}+2\ln(2)\right)$.
   2. Le point $A$ est le point d'inflexion de $\mathcal{C}_f$. Le segment $[AM]$ joint deux points de la courbe : c'est une corde.

      **Si $0<t<\sqrt{2}$ :** $f$ est concave sur $\left[t\,;\,\sqrt{2}\right]$, donc la courbe est au-dessus de ses cordes. Le segment $[AM]$ est **en dessous** de $\mathcal{C}_f$.

      **Si $t>\sqrt{2}$ :** $f$ est convexe sur $\left[\sqrt{2}\,;\,t\right]$, donc la courbe est en dessous de ses cordes. Le segment $[AM]$ est **au-dessus** de $\mathcal{C}_f$.

      Dans les deux cas, le segment et la courbe se rejoignent en $A$ et en $M$.

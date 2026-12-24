1.
   1. On dérive le produit $x\ln(x)$, puis le reste. Pour tout $x>0$ :

      $$\begin{array}{rcl}f'(x)&=&1\times\ln(x)+x\times\dfrac{1}{x}-1\\
      &=&\ln(x)+1-1\\
      &=&\ln(x).\end{array}$$
   2. La tangente $T$ a pour équation $y=f'(\mathrm{e})(x-\mathrm{e})+f(\mathrm{e})$.

      On a $f'(\mathrm{e})=\ln(\mathrm{e})=1$ et $f(\mathrm{e})=\mathrm{e}\ln(\mathrm{e})-\mathrm{e}-2=-2$. Une équation de $T$ est donc :

      $$y=x-\mathrm{e}-2.$$
   3. La dérivée de $f'$ est donnée, pour tout $x>0,$ par :

      $$f''(x)=\dfrac{1}{x}$$

      Ce nombre est strictement positif. Donc $f$ est convexe sur $]0\,;\,+\infty[$.
   4. La courbe d'une fonction convexe est au-dessus de toutes ses tangentes. Donc $\mathcal{C}_f$ est au-dessus de $T$ sur $]0\,;\,+\infty[$. Elles se touchent au point d'abscisse $\mathrm{e}$.
2.
   1. Par croissances comparées, $\lim\limits_{x\to0}x\ln(x)=0$. De plus, $-x-2$ tend vers $-2$. Par somme :

      $$\lim\limits_{x\to0}f(x)=-2.$$
   2. La différence $x\ln(x)-x$ est une forme indéterminée. On met $x$ en facteur. Pour tout $x>0$ :

      $$f(x)=x\left(\ln(x)-1\right)-2$$

      Quand $x$ tend vers $+\infty$, $x$ et $\ln(x)-1$ tendent vers $+\infty$, donc leur produit aussi. On en déduit :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
3. On a $f'(x)=\ln(x)$, qui est strictement négatif si $0<x<1$, nul si $x=1$ et strictement positif si $x>1$. De plus, $f(1)=1\times\ln(1)-1-2=-3$.

   ```variation
   variable: x
   domain: ]0, 1, +inf

   sign: f'(x)
     0: ||
     0,1: -
     1: z
     1,+inf: +

   variation: f(x)
     0: ||, right, -2, top
     1: -3, bottom
     +inf: +inf, top
   ```
4.
   1. **Sur $]0\,;\,1]$.** La fonction $f$ est décroissante et tend vers $-2$ en $0$ : pour tout $x$ de cet intervalle, $f(x)<-2$. L'équation $f(x)=0$ n'y a donc aucune solution.

      **Sur $[1\,;\,+\infty[$.** La fonction $f$ est continue, car elle est dérivable, et strictement croissante. De plus, $f(1)=-3$ et $\lim\limits_{x\to+\infty}f(x)=+\infty$. Le nombre $0$ est compris entre $-3$ et $+\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ a une unique solution dans $[1\,;\,+\infty[$.

      **Conclusion.** L'équation $f(x)=0$ admet une unique solution $\alpha$ dans $]0\,;\,+\infty[$, et $\alpha>1$.
   2. À la calculatrice, $f(4{,}3)\approx-0{,}03$ et $f(4{,}4)\approx0{,}12$. Donc :

      $$f(4{,}3)<f(\alpha)<f(4{,}4)$$

      car $f(\alpha)=0$. Comme $f$ est strictement croissante sur $[1\,;\,+\infty[$, on en déduit $4{,}3<\alpha<4{,}4$.
   3. **Si $0<x\leqslant1$**, on a vu que $f(x)<-2$, donc $f(x)<0$.

      **Si $1\leqslant x<\alpha$**, alors $f(x)<f(\alpha)$ car $f$ est strictement croissante, donc $f(x)<0$.

      **Si $x>\alpha$**, alors $f(x)>f(\alpha)$, donc $f(x)>0$.

      En résumé, $f$ est strictement négative sur $]0\,;\,\alpha[$, nulle en $\alpha$ et strictement positive sur $]\alpha\,;\,+\infty[$.
5. La fonction `seuil` part de $x=4{,}3$ et augmente $x$ de `pas` tant que $f(x)<0$. Avec un pas de $0{,}01$, on obtient à la calculatrice :

   | $x$ | $4{,}30$ | $4{,}31$ | $4{,}32$ |
   | --- | --- | --- | --- |
   | $f(x)$ | $-0{,}028$ | $-0{,}013$ | $0{,}001$ |

   La boucle s'arrête à la première valeur où $f(x)\geqslant0$ : `seuil(0.01)` renvoie $4{,}32$.

   **Interprétation :** on a $f(4{,}31)<0$ et $f(4{,}32)>0$, donc $4{,}31<\alpha<4{,}32$. La valeur renvoyée, $4{,}32$, est une valeur approchée par excès de $\alpha$ à $0{,}01$ près.

   *Remarque :* sur un ordinateur, l'affichage peut être `4.319999999999999`, car les calculs avec des nombres à virgule y sont légèrement arrondis.

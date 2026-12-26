1. **En $0$.** Par croissances comparées, $\lim\limits_{x\to0}x\ln(x)=0$. De plus, $\lim\limits_{x\to0}(3x+1)=1$. Par somme :

   $$\lim\limits_{x\to0}f(x)=1.$$

   **En $+\infty$.** C'est une forme indéterminée. On factorise par $x$ : pour tout $x>0$,

   $$f(x)=x(3-2\ln(x))+1$$

   Comme $\lim\limits_{x\to+\infty}\ln(x)=+\infty$, on a $\lim\limits_{x\to+\infty}(3-2\ln(x))=-\infty$. Par produit, puis par somme :

   $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
2.
   1. On dérive $x\mapsto x\ln(x)$ comme un produit. Pour tout réel $x>0$ :

      $$\begin{array}{rcl}f'(x)&=&3-2\left(1\times\ln(x)+x\times\dfrac{1}{x}\right)\\
      &=&3-2\ln(x)-2\\
      &=&1-2\ln(x).\end{array}$$
   2. On étudie le signe de $f'(x)$. La fonction exponentielle est strictement croissante, donc :

      $$\begin{array}{rcl}1-2\ln(x)>0&\iff&\ln(x)<\dfrac{1}{2}\\
      &\iff&x<\mathrm{e}^{1/2}\end{array}$$

      De même, $f'(x)=0$ équivaut à $x=\mathrm{e}^{1/2}$. Ce nombre s'écrit aussi $\sqrt{\mathrm{e}}$.

      La valeur du maximum est :

      $$\begin{array}{rcl}f\left(\sqrt{\mathrm{e}}\right)&=&3\sqrt{\mathrm{e}}+1-2\sqrt{\mathrm{e}}\times\dfrac{1}{2}\\
      &=&2\sqrt{\mathrm{e}}+1\end{array}$$

      ```variation
      variable: x
      domain: 0, \sqrt{\mathrm{e}}, +inf

      sign: f'(x)
        0: ||
        0,\sqrt{\mathrm{e}}: +
        \sqrt{\mathrm{e}}: z
        \sqrt{\mathrm{e}},+inf: -

      variation: f(x)
        0: ||, right, 1, bottom
        \sqrt{\mathrm{e}}: 2\sqrt{\mathrm{e}}+1, top
        +inf: -inf, bottom
      ```
3.
   1. On sépare l'intervalle en deux.

      **Sur $\left]0\,;\,\sqrt{\mathrm{e}}\right]$.** La fonction $f$ est strictement croissante et sa limite en $0$ est $1$, donc $f(x)>1$. L'équation $f(x)=0$ n'a pas de solution sur cet intervalle.

      **Sur $\left[\sqrt{\mathrm{e}}\,;\,+\infty\right[$.** La fonction $f$ est continue, car elle est dérivable, et strictement décroissante. De plus, $f\left(\sqrt{\mathrm{e}}\right)=2\sqrt{\mathrm{e}}+1>0$ et $\lim\limits_{x\to+\infty}f(x)=-\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ a une unique solution sur cet intervalle.

      L'équation $f(x)=0$ admet donc une unique solution $\alpha$ sur $]0\,;\,+\infty[$, et $\alpha>\sqrt{\mathrm{e}}$.
   2. Sur $\left]0\,;\,\sqrt{\mathrm{e}}\right]$, on a vu que $f(x)>1$, donc $f(x)>0$.

      Sur $\left[\sqrt{\mathrm{e}}\,;\,+\infty\right[$, $f$ est strictement décroissante et s'annule en $\alpha$ : elle est strictement positive avant $\alpha$, strictement négative après.

      Donc $f(x)>0$ sur $]0\,;\,\alpha[$, $f(\alpha)=0$ et $f(x)<0$ sur $]\alpha\,;\,+\infty[$.
4. Par définition d'une primitive, $F'=f$ : les variations de $F$ dépendent du signe de $f$, et non du sens de variation de $f$.

   Or $\alpha>\mathrm{e}^{1/2}$ et, d'après la question **3.b**, $f$ est strictement positive sur $\left[\mathrm{e}^{1/2}\,;\,\alpha\right[$. La fonction $F$ est donc strictement croissante sur cet intervalle.

   **Non**, on ne peut pas affirmer que $F$ est strictement décroissante sur $\left[\mathrm{e}^{1/2}\,;\,+\infty\right[$ : c'est faux.
5.
   1. On dérive $f'(x)=1-2\ln(x)$. Pour tout réel $x>0$ :

      $$f''(x)=-\dfrac{2}{x}$$

      Comme $x>0$, $f''(x)<0$. La fonction $f$ est donc concave sur $]0\,;\,+\infty[$.

      La courbe $\mathcal{C}_f$ est par conséquent en dessous de toutes ses tangentes.
   2. La tangente $T$ a pour équation $y=f'(1)(x-1)+f(1)$.

      Comme $\ln(1)=0$, on a $f(1)=3+1=4$ et $f'(1)=1$. Donc $y=(x-1)+4$. Une équation de $T$ est :

      $$y=x+3.$$
   3. D'après la question **5.a**, $\mathcal{C}_f$ est en dessous de $T$. Pour tout réel $x>0$, on a donc $f(x)\leqslant x+3$ :

      $$\begin{array}{l}3x+1-2x\ln(x)\leqslant x+3\\
      \iff2x-2\leqslant2x\ln(x)\end{array}$$

      On divise par $2x$, qui est strictement positif. Le sens de l'inégalité ne change pas :

      $$1-\dfrac{1}{x}\leqslant\ln(x)$$

      Pour tout réel $x>0$, on a bien $\ln(x)\geqslant1-\dfrac{1}{x}$.

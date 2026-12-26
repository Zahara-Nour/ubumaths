1.
   1. Par croissances comparées, $x^2\ln(x)$ tend vers $0$ quand $x$ tend vers $0$. De plus, $5x^2+2x$ tend aussi vers $0$. Par somme :

      $$\lim\limits_{\begin{array}{c}x\to0\\x>0\end{array}}f(x)=0.$$
   2. Quand $x$ tend vers $+\infty$, $5x^2+2x$ tend vers $+\infty$ et $-2x^2\ln(x)$ tend vers $-\infty$ : c'est une forme indéterminée. On factorise par $x^2$, qui n'est pas nul :

      $$f(x)=x^2\left(5+\dfrac{2}{x}-2\ln(x)\right)$$

      Comme $\lim\limits_{x\to+\infty}\dfrac{2}{x}=0$ et $\lim\limits_{x\to+\infty}\ln(x)=+\infty$, la parenthèse tend vers $-\infty$. Or $\lim\limits_{x\to+\infty}x^2=+\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
2. Le terme $2x^2\ln(x)$ est un produit : sa dérivée est $4x\ln(x)+2x^2\times\dfrac{1}{x}$, c'est-à-dire $4x\ln(x)+2x$. Pour tout réel $x>0$ :

   $$\begin{array}{rcl}f'(x)&=&10x+2-4x\ln(x)-2x\\
   &=&8x+2-4x\ln(x).\end{array}$$
3.
   1. On dérive $f'$. La dérivée de $4x\ln(x)$ est $4\ln(x)+4x\times\dfrac{1}{x}$, c'est-à-dire $4\ln(x)+4$. Pour tout réel $x>0$ :

      $$\begin{array}{rcl}f''(x)&=&8-4\ln(x)-4\\
      &=&4-4\ln(x)\\
      &=&4\left(1-\ln(x)\right).\end{array}$$
   2. La courbe $\mathcal{C}_f$ est au-dessus de ses tangentes sur les intervalles où $f$ est convexe, c'est-à-dire où $f''$ est positive. Comme $4>0$ et que la fonction $\ln$ est croissante :

      $$\begin{array}{rcl}f''(x)\geqslant0&\iff&\ln(x)\leqslant1\\
      &\iff&x\leqslant\mathrm{e}\end{array}$$

      Le plus grand intervalle cherché est donc $]0\,;\,\mathrm{e}]$.
   3. D'après la question précédente, $f''$ est positive sur $]0\,;\,\mathrm{e}]$ et négative sur $[\mathrm{e}\,;\,+\infty[$. De plus :

      $$f'(\mathrm{e})=8\mathrm{e}+2-4\mathrm{e}\ln(\mathrm{e})=4\mathrm{e}+2.$$

      ```variation
      variable: x
      domain: ]0, \mathrm{e}, +inf

      sign: f''(x)
        0: ||
        0,\mathrm{e}: +
        \mathrm{e}: z
        \mathrm{e},+inf: -

      variation: f'(x)
        0: ||, right, 2, bottom
        \mathrm{e}: 4\mathrm{e}+2, top
        +inf: -inf, bottom
      ```
4.
   1. On étudie l'équation sur chacun des deux intervalles du tableau.

      **Sur $]0\,;\,\mathrm{e}]$.** La fonction $f'$ est strictement croissante et sa limite en $0$ est $2$. Donc $f'(x)>2$ : l'équation $f'(x)=0$ n'a pas de solution.

      **Sur $[\mathrm{e}\,;\,+\infty[$.** La fonction $f'$ est dérivable, donc continue, et strictement décroissante. De plus, $f'(\mathrm{e})=4\mathrm{e}+2>0$ et $\lim\limits_{x\to+\infty}f'(x)=-\infty$. D'après le théorème des valeurs intermédiaires, appliqué à une fonction strictement monotone, l'équation $f'(x)=0$ a une unique solution $\alpha$.

      L'équation $f'(x)=0$ a donc une unique solution $\alpha$ sur $]0\,;\,+\infty[$.

      À la calculatrice, $f'(7{,}87)\approx0{,}015$ et $f'(7{,}88)\approx-0{,}028$. Donc :

      $$7{,}87<\alpha<7{,}88.$$
   2. D'après la question précédente, $f'$ est strictement positive sur $]0\,;\,\mathrm{e}]$. Elle est ensuite strictement décroissante et s'annule en $\alpha$. Donc $f'(x)>0$ sur $]0\,;\,\alpha[$ et $f'(x)<0$ sur $]\alpha\,;\,+\infty[$.

      ```variation
      variable: x
      domain: ]0, \alpha, +inf

      sign: f'(x)
        0: ||
        0,\alpha: +
        \alpha: z
        \alpha,+inf: -

      variation: f(x)
        0: ||, right, 0, bottom
        \alpha: f(\alpha), top
        +inf: -inf, bottom
      ```
5.
   1. L'égalité $f'(\alpha)=0$ s'écrit $8\alpha+2-4\alpha\ln(\alpha)=0$, c'est-à-dire $4\alpha\ln(\alpha)=8\alpha+2$. Comme $\alpha$ n'est pas nul, on peut diviser par $4\alpha$ :

      $$\ln(\alpha)=\dfrac{8\alpha+2}{4\alpha}=\dfrac{4\alpha+1}{2\alpha}.$$

      On remplace $\ln(\alpha)$ dans $f(\alpha)$. Comme $2\alpha^2\times\dfrac{4\alpha+1}{2\alpha}=\alpha(4\alpha+1)$ :

      $$\begin{array}{rcl}f(\alpha)&=&5\alpha^2+2\alpha-\alpha(4\alpha+1)\\
      &=&5\alpha^2+2\alpha-4\alpha^2-\alpha\\
      &=&\alpha^2+\alpha.\end{array}$$
   2. D'après le tableau de variations, le maximum de $f$ est $f(\alpha)=\alpha^2+\alpha$.

      La fonction $x\mapsto x^2+x$ est croissante sur $[0\,;\,+\infty[$. Avec $7{,}87<\alpha<7{,}88$, on obtient seulement $69{,}80<f(\alpha)<69{,}98$ : l'amplitude est trop grande. On encadre donc $\alpha$ plus précisément.

      À la calculatrice, $f'(7{,}874)\approx-0{,}002$, qui est négatif. Donc $7{,}87<\alpha<7{,}874$, et :

      $$7{,}87^2+7{,}87<f(\alpha)<7{,}874^2+7{,}874$$

      Or $7{,}87^2+7{,}87\approx69{,}807$ et $7{,}874^2+7{,}874\approx69{,}874$. Un encadrement d'amplitude $10^{-1}$ est donc :

      $$69{,}8<f(\alpha)<69{,}9.$$

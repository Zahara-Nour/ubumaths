**Partie 1**

1. La fonction $g$ est dérivable sur $]0\,;\,+\infty[$ comme quotient de fonctions dérivables, dont le dénominateur ne s'annule pas. On pose $u(x)=2\ln x$ et $v(x)=x$. Alors $u'(x)=\dfrac{2}{x}$ et $v'(x)=1$, donc :

   $$\begin{array}{rcl}g'(x)&=&\dfrac{u'(x)v(x)-u(x)v'(x)}{v(x)^2}\\
   \;\\
   &=&\dfrac{\frac{2}{x}\times x-2\ln x}{x^2}\\
   \;\\
   &=&\dfrac{2-2\ln x}{x^2}.\end{array}$$
2.
   1. C'est la valeur de $g$ en $\mathrm{e}$. Comme $\ln\mathrm{e}=1$ :

      $$g(\mathrm{e})=\dfrac{2\ln\mathrm{e}}{\mathrm{e}}=\dfrac{2}{\mathrm{e}}.$$
   2. Pour tout $x>0$, $x^2>0$, donc $g'(x)$ a le signe de $2-2\ln x$. La fonction $\ln$ est strictement croissante, donc :

      $$\begin{array}{rcl}2-2\ln x>0&\iff&\ln x<1\\
      &\iff&x<\mathrm{e}\end{array}$$

      Donc $g'(x)$ est positif sur $]0\,;\,\mathrm{e}[$, nul en $\mathrm{e}$ et négatif sur $]\mathrm{e}\,;\,+\infty[$. La fonction $g$ est strictement croissante sur $]0\,;\,\mathrm{e}]$ et strictement décroissante sur $[\mathrm{e}\,;\,+\infty[$.
   3. **En $0$.** On écrit $g(x)=2\ln x\times\dfrac{1}{x}$. Quand $x$ tend vers $0$ par valeurs positives, $2\ln x$ tend vers $-\infty$ et $\dfrac{1}{x}$ tend vers $+\infty$. Par produit :

      $$\lim\limits_{x\to0}g(x)=-\infty.$$

      **En $+\infty$.** On écrit $g(x)=2\times\tfrac{\ln x}{x}$. Par croissances comparées, $\lim\limits_{x\to+\infty}\tfrac{\ln x}{x}=0$, donc :

      $$\lim\limits_{x\to+\infty}g(x)=0.$$
3. On lit dans le tableau de variations que $g(1)=0$. On raisonne sur chaque intervalle.

   – Sur $]0\,;\,\mathrm{e}]$, $g$ est strictement croissante et s'annule en $1$. Elle est donc strictement négative sur $]0\,;\,1[$ et strictement positive sur $]1\,;\,\mathrm{e}]$.

   – Sur $[\mathrm{e}\,;\,+\infty[$, $g$ est strictement décroissante et tend vers $0$ en $+\infty$. Elle reste donc strictement supérieure à $0$.

   ```variation
   variable: x
   domain: ]0, 1, +inf

   sign: g(x)
     0: ||
     0,1: -
     1: z
     1,+inf: +
   ```

**Partie 2**

1. La fonction $f$ est de la forme $u^2$, avec $u(x)=\ln(x)$. Elle est dérivable sur $]0\,;\,+\infty[$ et sa dérivée est $2u'u$ :

   $$f'(x)=2\times\dfrac{1}{x}\times\ln(x)=\dfrac{2\ln x}{x}=g(x)$$

   Donc $f$ est une primitive de $g$ sur $]0\,;\,+\infty[$.
2.
   1. On a $f'=g$. D'après la partie 1, $f'$ est croissante sur $]0\,;\,\mathrm{e}]$ et décroissante sur $[\mathrm{e}\,;\,+\infty[$. Donc $f$ est convexe sur $]0\,;\,\mathrm{e}]$ et concave sur $[\mathrm{e}\,;\,+\infty[$.
   2. D'après le tableau de signes de la partie 1, $f'(x)$ est négatif sur $]0\,;\,1[$, nul en $1$ et positif sur $]1\,;\,+\infty[$. Donc $f$ est décroissante sur $]0\,;\,1]$ et croissante sur $[1\,;\,+\infty[$.
3.
   1. La tangente au point d'abscisse $\mathrm{e}$ a pour équation $y=f'(\mathrm{e})(x-\mathrm{e})+f(\mathrm{e})$.

      Or $f(\mathrm{e})=(\ln\mathrm{e})^2=1$ et $f'(\mathrm{e})=g(\mathrm{e})=\dfrac{2}{\mathrm{e}}$, donc :

      $$\begin{array}{rcl}y&=&\dfrac{2}{\mathrm{e}}(x-\mathrm{e})+1\\
      \;\\
      &=&\dfrac{2}{\mathrm{e}}x-2+1\end{array}$$

      Une équation de la tangente est $y=\dfrac{2}{\mathrm{e}}x-1$.
   2. La fonction $f$ est convexe sur $]0\,;\,\mathrm{e}]$. Sur cet intervalle, sa courbe est donc au-dessus de ses tangentes, en particulier de la tangente au point d'abscisse $\mathrm{e}$. Donc, pour tout réel $x$ de $]0\,;\,\mathrm{e}]$ :

      $$\left(\ln(x)\right)^2\geqslant\dfrac{2}{\mathrm{e}}x-1.$$

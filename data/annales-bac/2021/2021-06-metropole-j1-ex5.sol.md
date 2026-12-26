1. On dérive $u$ comme un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}u'(x)&=&2x\,\mathrm{e}^x+x^2\,\mathrm{e}^x\\
   &=&u(x)+2x\,\mathrm{e}^x\end{array}$$

   Donc $u$ vérifie $u'=u+2x\,\mathrm{e}^x$ : $u$ est une solution particulière de $(E)$.
2.
   1. On suppose que $f$ est solution de $(E)$. La fonction $g=f-u$ est dérivable sur $\mathbb{R}$ comme différence de fonctions dérivables. Pour tout réel $x$ :

      $$g'(x)=f'(x)-u'(x)$$

      Or $f$ et $u$ sont toutes les deux solutions de $(E)$ :

      $$\begin{array}{rcl}f'(x)&=&f(x)+2x\,\mathrm{e}^x\\
      u'(x)&=&u(x)+2x\,\mathrm{e}^x\end{array}$$

      Par soustraction, les termes $2x\,\mathrm{e}^x$ s'annulent :

      $$g'(x)=f(x)-u(x)=g(x)$$

      Donc $g$ est solution de l'équation différentielle $y'=y$.
   2. Les solutions de l'équation $y'=y$ sont les fonctions $x\mapsto C\,\mathrm{e}^x$, où $C$ est un réel.

      D'après la question précédente et sa réciproque, $f$ est solution de $(E)$ si et seulement si $f-u$ est l'une de ces fonctions. Cela signifie qu'il existe un réel $C$ tel que, pour tout réel $x$ :

      $$f(x)=x^2\,\mathrm{e}^x+C\,\mathrm{e}^x$$

      Les solutions de $(E)$ sont donc les fonctions $x\mapsto\left(x^2+C\right)\mathrm{e}^x$, où $C$ est un réel.
3.
   1. D'après la question 1, pour tout réel $x$ :

      $$u'(x)=\left(x^2+2x\right)\mathrm{e}^x=x(x+2)\,\mathrm{e}^x$$

      Comme $\mathrm{e}^x>0$, $u'(x)$ a le signe du trinôme $x(x+2)$. Ses racines sont $-2$ et $0$, et le coefficient de $x^2$ est positif : il est négatif entre ses racines et positif à l'extérieur.

      Donc $u'(x)$ est strictement positif sur $]{-}\infty\,;\,-2[$ et sur $]0\,;\,+\infty[$, strictement négatif sur $]{-}2\,;\,0[$, et nul en $-2$ et en $0$.
   2. On en déduit les variations de $u$ :

      ```variation
      variable: x
      domain: -inf, -2, 0, +inf

      sign: u'(x)
        -inf,-2: +
        -2: z
        -2,0: -
        0: z
        0,+inf: +

      variation: u(x)
        -inf: \;, bottom
        -2: u(-2), top
        0: 0, bottom
        +inf: \;, top
      ```

      avec $u(-2)=(-2)^2\,\mathrm{e}^{-2}=4\,\mathrm{e}^{-2}$, soit environ $0{,}54$, et $u(0)=0$.
   3. On étudie le signe de la dérivée seconde. On dérive $u'(x)=\left(x^2+2x\right)\mathrm{e}^x$ comme un produit :

      $$\begin{array}{rcl}u''(x)&=&(2x+2)\,\mathrm{e}^x+\left(x^2+2x\right)\mathrm{e}^x\\
      &=&\left(x^2+4x+2\right)\mathrm{e}^x\end{array}$$

      Comme $\mathrm{e}^x>0$, $u''(x)$ a le signe du trinôme $x^2+4x+2$. Son discriminant est $\Delta=4^2-4\times1\times2=8$, et $\sqrt{8}=2\sqrt{2}$. Ses racines sont donc :

      $$x_1=\dfrac{-4-2\sqrt{2}}{2}=-2-\sqrt{2}$$

      et :

      $$x_2=\dfrac{-4+2\sqrt{2}}{2}=-2+\sqrt{2}$$

      Le coefficient de $x^2$ est positif : le trinôme est négatif entre ses racines et strictement positif à l'extérieur. Or $u$ est concave sur un intervalle lorsque $u''$ y est négative.

      Le plus grand intervalle sur lequel $u$ est concave est donc $\left[-2-\sqrt{2}\,;\,-2+\sqrt{2}\right]$.

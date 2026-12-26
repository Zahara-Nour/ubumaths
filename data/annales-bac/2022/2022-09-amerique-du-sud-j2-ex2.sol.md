**Partie A**

1. Comme $\ln(1)=0$ et $\ln(\mathrm{e})=1$ :

   $$g(1)=2\times0-1\times0=0$$

   et

   $$g(\mathrm{e})=2(\mathrm{e}-1)-\mathrm{e}=\mathrm{e}-2.$$
2. On a $\lim\limits_{x\to0}2(x-1)=-2$. Par croissances comparées, $\lim\limits_{x\to0}x\ln(x)=0$. Par différence :

   $$\lim\limits_{x\to0}g(x)=-2.$$
3. On dérive $2(x-1)$, puis le produit $x\ln(x)$. Pour tout $x>0$ :

   $$\begin{array}{rcl}g'(x)&=&2-\left(1\times\ln(x)+x\times\dfrac{1}{x}\right)\\
   &=&2-\ln(x)-1\\
   &=&1-\ln(x).\end{array}$$

   Pour $x>0$, $1-\ln(x)>0$ équivaut à $\ln(x)<1$, c'est-à-dire à $x<\mathrm{e}$. Donc $g'(x)$ est strictement positif sur $]0\,;\,\mathrm{e}[$, nul en $\mathrm{e}$ et strictement négatif sur $]\mathrm{e}\,;\,+\infty[$.

   ```variation
   variable: x
   domain: ]0, \mathrm{e}, +inf

   sign: g'(x)
     0: ||
     0,\mathrm{e}: +
     \mathrm{e}: z
     \mathrm{e},+inf: -

   variation: g(x)
     0: ||, right, -2, bottom
     \mathrm{e}: \mathrm{e}-2, top
     +inf: -inf, bottom
   ```
4. On étudie l'équation sur chacun des deux intervalles.

   **Sur** $]0\,;\,\mathrm{e}]$, la fonction $g$ est strictement croissante : elle prend au plus une fois la valeur $0$. Or $g(1)=0$. Le nombre $1$ est donc l'unique solution sur cet intervalle.

   **Sur** $[\mathrm{e}\,;\,+\infty[$, la fonction $g$ est continue, car dérivable, et strictement décroissante. De plus, $g(\mathrm{e})=\mathrm{e}-2>0$ et $\lim\limits_{x\to+\infty}g(x)=-\infty$. Or $0$ appartient à l'intervalle $]{-}\infty\,;\,\mathrm{e}-2]$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ sur $[\mathrm{e}\,;\,+\infty[$.

   Comme $1<\mathrm{e}\leqslant\alpha$, ces deux solutions sont distinctes : l'équation $g(x)=0$ a exactement deux solutions, $1$ et $\alpha$.

   À la calculatrice, $g(4{,}92)\approx0{,}0009$ et $g(4{,}93)\approx-0{,}0050$. Comme $g$ est strictement décroissante sur $[\mathrm{e}\,;\,+\infty[$ :

   $$4{,}92<\alpha<4{,}93.$$
5. On utilise les variations de $g$ et ses deux zéros.

   – Sur $]0\,;\,\mathrm{e}]$, $g$ est strictement croissante et $g(1)=0$ : $g(x)<0$ si $x<1$ et $g(x)>0$ si $1<x\leqslant\mathrm{e}$.

   – Sur $[\mathrm{e}\,;\,+\infty[$, $g$ est strictement décroissante et $g(\alpha)=0$ : $g(x)>0$ si $\mathrm{e}\leqslant x<\alpha$ et $g(x)<0$ si $x>\alpha$.

   ```variation
   variable: x
   domain: ]0, 1, \alpha, +inf

   sign: g(x)
     0: ||
     0,1: -
     1: z
     1,\alpha: +
     \alpha: z
     \alpha,+inf: -
   ```

**Partie B**

1. La forme $3x-x\ln(x)$ est indéterminée. On factorise par $x$. Pour tout $x>0$ :

   $$f(x)=x\left(3-\ln(x)\right)-2\ln(x)$$

   Comme $\lim\limits_{x\to+\infty}\ln(x)=+\infty$, on a $\lim\limits_{x\to+\infty}\left(3-\ln(x)\right)=-\infty$ et $\lim\limits_{x\to+\infty}\left(-2\ln(x)\right)=-\infty$. Par produit, $\lim\limits_{x\to+\infty}x\left(3-\ln(x)\right)=-\infty$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
2.
   1. La fonction $f$ est dérivable sur $]0\,;\,+\infty[$ comme somme et produit de fonctions dérivables. Pour tout $x>0$ :

      $$f'(x)=3-\left(\ln(x)+1\right)-\dfrac{2}{x}$$

      c'est-à-dire

      $$f'(x)=2-\ln(x)-\dfrac{2}{x}$$

      On réduit au même dénominateur :

      $$f'(x)=\dfrac{2x-x\ln(x)-2}{x}$$

      Or $2x-x\ln(x)-2=2(x-1)-x\ln(x)=g(x)$, donc :

      $$f'(x)=\dfrac{g(x)}{x}.$$
   2. Comme $x>0$, $f'(x)$ a le même signe que $g(x)$, étudié à la question 5 de la partie A. De plus, $f(1)=3-0-0=3$, $\lim\limits_{x\to0}f(x)=+\infty$ (admis) et $\lim\limits_{x\to+\infty}f(x)=-\infty$.

      ```variation
      variable: x
      domain: ]0, 1, \alpha, +inf

      sign: f'(x)
        0: ||
        0,1: -
        1: z
        1,\alpha: +
        \alpha: z
        \alpha,+inf: -

      variation: f(x)
        0: ||, right, +inf, top
        1: 3, bottom
        \alpha: f(\alpha), top
        +inf: -inf, bottom
      ```

      La fonction $f$ est donc décroissante sur $]0\,;\,1]$, croissante sur $[1\,;\,\alpha]$, puis décroissante sur $[\alpha\,;\,+\infty[$.
3. Pour tout $x>0$, $x^2>0$, donc $f''(x)$ a le signe de $2-x$.

   – Sur $]0\,;\,2]$, $f''(x)\geqslant0$ : la fonction $f$ est convexe.

   – Sur $[2\,;\,+\infty[$, $f''(x)\leqslant0$ : la fonction $f$ est concave.

   La dérivée seconde s'annule en changeant de signe en $2$ : la courbe $\mathcal{C}_f$ admet un unique point d'inflexion, d'abscisse $2$. Son ordonnée est :

   $$f(2)=6-2\ln(2)-2\ln(2)=6-4\ln(2)$$

   Le point d'inflexion a donc pour coordonnées $\left(2\,;\,6-4\ln(2)\right)$.

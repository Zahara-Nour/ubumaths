**Partie A**

1. Pour tout réel $x>0$, $\ln\left(x^2\right)=2\ln(x)$, donc $g(x)=2\ln(x)+x-2$.

   **En $0$.** On a $\lim\limits_{x\to0}2\ln(x)=-\infty$ et $\lim\limits_{x\to0}(x-2)=-2$. Par somme :

   $$\lim\limits_{x\to0}g(x)=-\infty.$$

   **En $+\infty$.** On a $\lim\limits_{x\to+\infty}2\ln(x)=+\infty$ et $\lim\limits_{x\to+\infty}(x-2)=+\infty$. Par somme :

   $$\lim\limits_{x\to+\infty}g(x)=+\infty.$$
2. On dérive $g(x)=2\ln(x)+x-2$. Pour tout réel $x>0$ :

   $$g'(x)=\dfrac{2}{x}+1$$

   Comme $x>0$, $g'(x)>0$. La fonction $g$ est donc strictement croissante sur $]0\,;\,+\infty[$.

   ```variation
   variable: x
   domain: ]0, +inf

   sign: g'(x)
     0: ||
     0,+inf: +

   variation: g(x)
     0: ||, right, -inf, bottom
     +inf: +inf, top
   ```
3.
   1. La fonction $g$ est dérivable, donc continue, sur $]0\,;\,+\infty[$. Elle y est strictement croissante. De plus :

      $$\lim\limits_{x\to0}g(x)=-\infty\quad\text{et}\quad\lim\limits_{x\to+\infty}g(x)=+\infty$$

      Le nombre $0$ est compris entre ces deux limites. D'après le théorème des valeurs intermédiaires, dans le cas d'une fonction strictement monotone, l'équation $g(x)=0$ a une unique solution $\alpha$ dans $]0\,;\,+\infty[$.
   2. À la calculatrice, $g(1{,}37)\approx-0{,}0004$ et $g(1{,}38)\approx0{,}024$. Donc $g(1{,}37)<g(\alpha)<g(1{,}38)$. Comme $g$ est strictement croissante :

      $$1{,}37<\alpha<1{,}38.$$
4. La fonction $g$ est strictement croissante et s'annule en $\alpha$. Elle est donc strictement négative avant $\alpha$ et strictement positive après.

   ```variation
   variable: x
   domain: ]0, \alpha, +inf

   sign: g(x)
     0: ||
     0,\alpha: -
     \alpha: z
     \alpha,+inf: +
   ```

**Partie B**

1.
   1. Quand $x$ tend vers $0$ par valeurs supérieures, $x-2$ tend vers $-2$ et $\dfrac{1}{x}$ tend vers $+\infty$. Par produit :

      $$\lim\limits_{x\to0}\dfrac{x-2}{x}=-\infty$$

      De plus, $\lim\limits_{x\to0}\ln(x)=-\infty$. Par produit :

      $$\lim\limits_{x\to0}f(x)=+\infty.$$
   2. La droite d'équation $x=0$, c'est-à-dire l'axe des ordonnées, est asymptote à la courbe $\mathcal{C}_f$.
2. Pour tout réel $x>0$, $\dfrac{x-2}{x}=1-\dfrac{2}{x}$, donc :

   $$\lim\limits_{x\to+\infty}\dfrac{x-2}{x}=1$$

   De plus, $\lim\limits_{x\to+\infty}\ln(x)=+\infty$. Par produit :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
3. Pour tout réel $x>0$, $f(x)=\left(1-\dfrac{2}{x}\right)\ln(x)$. On dérive ce produit :

   $$f'(x)=\dfrac{2}{x^2}\times\ln(x)+\left(1-\dfrac{2}{x}\right)\times\dfrac{1}{x}$$

   On développe, puis on met au même dénominateur :

   $$f'(x)=\dfrac{2\ln(x)}{x^2}+\dfrac{1}{x}-\dfrac{2}{x^2}=\dfrac{2\ln(x)+x-2}{x^2}$$

   Or $2\ln(x)=\ln\left(x^2\right)$ car $x>0$. Le numérateur est donc $g(x)$, et :

   $$f'(x)=\dfrac{g(x)}{x^2}.$$
4. Comme $x^2>0$, $f'(x)$ a le signe de $g(x)$, étudié à la question 4 de la partie A.

   ```variation
   variable: x
   domain: ]0, \alpha, +inf

   sign: f'(x)
     0: ||
     0,\alpha: -
     \alpha: z
     \alpha,+inf: +

   variation: f(x)
     0: ||, right, +inf, top
     \alpha: f(\alpha), bottom
     +inf: +inf, top
   ```

   La fonction $f$ est strictement décroissante sur $]0\,;\,\alpha]$ et strictement croissante sur $[\alpha\,;\,+\infty[$.

**Partie C**

On étudie le signe de la différence $f(x)-\ln(x)$. Pour tout réel $x>0$ :

$$\begin{array}{rcl}f(x)-\ln(x)&=&\left(1-\dfrac{2}{x}\right)\ln(x)-\ln(x)\\
&=&-\dfrac{2}{x}\ln(x)\end{array}$$

Comme $-\dfrac{2}{x}<0$, cette différence a le signe contraire de $\ln(x)$.

- Si $0<x<1$, alors $\ln(x)<0$ et $f(x)-\ln(x)>0$ : la courbe $\mathcal{C}_f$ est **au-dessus** de la courbe de la fonction $\ln$.
- Si $x=1$, alors $f(1)=\ln(1)=0$ : les deux courbes se coupent au point de coordonnées $(1\,;\,0)$.
- Si $x>1$, alors $\ln(x)>0$ et $f(x)-\ln(x)<0$ : la courbe $\mathcal{C}_f$ est **en dessous** de la courbe de la fonction $\ln$.

1. On a $\lim\limits_{x\to-\infty}(3x-1)=-\infty$ et $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$. Par produit, $(3x-1)\,\mathrm{e}^{-x}$ tend vers $-\infty$. En ajoutant $2$ :

   $$\lim\limits_{x\to-\infty}f(x)=-\infty.$$
2. Pour tout réel $x$, on développe :

   $$f(x)=3x\,\mathrm{e}^{-x}-\mathrm{e}^{-x}+2$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=2.$$

   **Interprétation :** la droite d'équation $y=2$ est asymptote à la courbe $\mathcal{C}_f$ en $+\infty$.
3.
   1. On dérive un produit. Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&3\,\mathrm{e}^{-x}-(3x-1)\,\mathrm{e}^{-x}\\
      &=&(3-3x+1)\,\mathrm{e}^{-x}\\
      &=&(4-3x)\,\mathrm{e}^{-x}.\end{array}$$
   2. Pour tout réel $x$, $\mathrm{e}^{-x}>0$, donc $f'(x)$ a le signe de $4-3x$. Or $4-3x>0$ équivaut à $x<\dfrac{4}{3}$, et $4-3x$ s'annule en $\dfrac{4}{3}$.

      On calcule l'image de cette valeur :

      $$f\left(\dfrac{4}{3}\right)=3\,\mathrm{e}^{-4/3}+2\approx2{,}79$$

      ```variation
      variable: x
      domain: -inf, 4/3, +inf

      sign: f'(x)
        -inf,4/3: +
        4/3: z
        4/3,+inf: -

      variation: f(x)
        -inf: -inf, bottom
        4/3: f(4/3), top
        +inf: 2, bottom
      ```

      La fonction $f$ est donc strictement croissante sur $\left]-\infty\,;\,\tfrac{4}{3}\right]$ et strictement décroissante sur $\left[\tfrac{4}{3}\,;\,+\infty\right[$.
4.
   1. On étudie l'équation sur chacun des deux intervalles.

      **Sur $\left]-\infty\,;\,\tfrac{4}{3}\right]$.** La fonction $f$ est dérivable, donc continue, et strictement croissante. Sa limite en $-\infty$ est $-\infty$ et $f\left(\dfrac{4}{3}\right)>0$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ a une unique solution dans cet intervalle.

      **Sur $\left[\tfrac{4}{3}\,;\,+\infty\right[$.** La fonction $f$ est strictement décroissante et tend vers $2$ en $+\infty$, donc $f(x)>2$. L'équation $f(x)=0$ n'a pas de solution dans cet intervalle.

      L'équation $f(x)=0$ admet donc une unique solution $\alpha$ sur $\mathbb{R}$.
   2. À la calculatrice, $f(-0{,}21)\approx-0{,}011$ et $f(-0{,}20)\approx0{,}046$.

      Donc $-0{,}21<\alpha<-0{,}20$. Une valeur approchée de $\alpha$ à $10^{-2}$ près est $-0{,}21$.
   3. La fonction $f$ est strictement croissante sur $\left]-\infty\,;\,\tfrac{4}{3}\right]$ et s'annule en $\alpha$ : elle est négative avant $\alpha$, puis positive entre $\alpha$ et $\dfrac{4}{3}$. Sur $\left[\tfrac{4}{3}\,;\,+\infty\right[$, la fonction $f$ est encore positive, car $f(x)>2$.

      ```variation
      variable: x
      domain: -inf, \alpha, +inf

      sign: f(x)
        -inf,\alpha: -
        \alpha: z
        \alpha,+inf: +
      ```
   4. La fonction $f$ est continue. Comme $\alpha<0$, elle est positive sur $[0\,;\,2]$ d'après la question c). L'aire cherchée est donc l'intégrale de $f$ entre $0$ et $2$, c'est-à-dire $F(2)-F(0)$.

      On calcule $F(2)=-8\,\mathrm{e}^{-2}+4$ et $F(0)=-2\,\mathrm{e}^{0}=-2$. Donc :

      $$\displaystyle\int_0^2f(x)\,\mathrm{d}x=6-8\,\mathrm{e}^{-2}$$

      L'aire du domaine est $6-8\,\mathrm{e}^{-2}$ unités d'aire, soit environ $4{,}92$ unités d'aire.
5. On étudie la convexité de $f$. La fonction $f'$ est dérivable sur $\mathbb{R}$ et, pour tout réel $x$ :

   $$\begin{array}{rcl}f''(x)&=&-3\,\mathrm{e}^{-x}-(4-3x)\,\mathrm{e}^{-x}\\
   &=&(3x-7)\,\mathrm{e}^{-x}\end{array}$$

   Comme $\mathrm{e}^{-x}>0$, $f''(x)$ est négatif si $x\leqslant\dfrac{7}{3}$. On distingue deux cas.

   **Si $x\leqslant\dfrac{7}{3}$.** La fonction $f$ est concave sur cet intervalle. Sa courbe y est donc au-dessous de ses tangentes, en particulier de la tangente au point d'abscisse $0$. Ainsi $f(x)\leqslant4x+1$.

   **Si $x>\dfrac{7}{3}$.** D'après le tableau de variations, le maximum de $f$ est $f\left(\dfrac{4}{3}\right)\approx2{,}79$, donc $f(x)<3$. De plus, $4x+1>4\times\dfrac{7}{3}+1$, donc $4x+1>10$. Ainsi $f(x)\leqslant4x+1$.

   Dans les deux cas, $(3x-1)\,\mathrm{e}^{-x}+2\leqslant4x+1$.

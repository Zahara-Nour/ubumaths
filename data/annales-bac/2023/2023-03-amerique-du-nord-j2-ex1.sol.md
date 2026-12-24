**Partie A**

1. Le sens de variation de $f$ dépend du signe de $f'$. La courbe de $f'$ coupe l'axe des abscisses vers $0{,}4$ et vers $2{,}6$. Elle est au-dessous de l'axe entre ces deux valeurs, et au-dessus ailleurs.

   La fonction $f$ semble donc croissante sur $]{-}\infty\,;\,0{,}4]$, décroissante sur $[0{,}4\,;\,2{,}6]$, puis croissante sur $[2{,}6\,;\,+\infty[$.
2. La fonction $f$ est convexe sur les intervalles où $f'$ est croissante. Or la courbe de $f'$ monte jusqu'à l'abscisse $-1$, descend entre $-1$ et $2$, puis remonte.

   La fonction $f$ semble donc convexe sur $]{-}\infty\,;\,-1]$ et sur $[2\,;\,+\infty[$.

**Partie B**

1.
   1. Pour $x>0$, on factorise par $x^2$ :

      $$x^2-5x+6=x^2\left(1-\dfrac{5}{x}+\dfrac{6}{x^2}\right)$$

      La parenthèse tend vers $1$ et $x^2$ tend vers $+\infty$, donc $\lim\limits_{x\to+\infty}\left(x^2-5x+6\right)=+\infty.$ De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{x}=+\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
   2. Pour tout réel $x$ :

      $$f(x)=x^2\,\mathrm{e}^{x}-5x\,\mathrm{e}^{x}+6\,\mathrm{e}^{x}$$

      Par croissances comparées, $\lim\limits_{x\to-\infty}x^2\,\mathrm{e}^{x}=0$ et $\lim\limits_{x\to-\infty}x\,\mathrm{e}^{x}=0$. De plus, $\lim\limits_{x\to-\infty}\mathrm{e}^{x}=0$. Par somme :

      $$\lim\limits_{x\to-\infty}f(x)=0.$$
2. On dérive un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&(2x-5)\,\mathrm{e}^{x}+\left(x^2-5x+6\right)\mathrm{e}^{x}\\
   &=&\left(x^2-3x+1\right)\mathrm{e}^{x}.\end{array}$$
3. Comme $\mathrm{e}^{x}>0$, $f'(x)$ a le signe de $x^2-3x+1$. Le discriminant de ce trinôme est $\Delta=(-3)^2-4\times1\times1=5$. Ses racines sont :

   $$x_1=\dfrac{3-\sqrt{5}}{2}\quad\text{et}\quad x_2=\dfrac{3+\sqrt{5}}{2}$$

   Le coefficient de $x^2$ est positif : le trinôme est négatif entre ses racines, positif à l'extérieur.

   ```variation
   variable: x
   domain: -inf, x_1, x_2, +inf

   sign: f'(x)
     -inf,x_1: +
     x_1: z
     x_1,x_2: -
     x_2: z
     x_2,+inf: +

   variation: f(x)
     -inf: 0, bottom
     x_1: f(x_1), top
     x_2: f(x_2), bottom
     +inf: +inf, top
   ```

   La fonction $f$ est croissante sur $]{-}\infty\,;\,x_1]$, décroissante sur $[x_1\,;\,x_2]$, puis croissante sur $[x_2\,;\,+\infty[$.

   *Vérification :* $x_1\approx0{,}38$ et $x_2\approx2{,}62$, ce qui correspond à la lecture de la partie A.
4. La tangente au point d'abscisse $0$ a pour équation $y=f'(0)\,x+f(0)$. Or $f(0)=6\,\mathrm{e}^{0}=6$ et $f'(0)=1\times\mathrm{e}^{0}=1$. L'équation réduite de $(\mathcal{T})$ est donc :

   $$y=x+6.$$
5.
   1. Comme $\mathrm{e}^{x}>0$, $f''(x)$ a le signe du trinôme $(x+1)(x-2)$. Ses racines sont $-1$ et $2$, et le coefficient de $x^2$ est positif : il est négatif entre $-1$ et $2$, positif à l'extérieur.

      La fonction $f$ est donc convexe sur $]{-}\infty\,;\,-1]$, concave sur $[-1\,;\,2]$, puis convexe sur $[2\,;\,+\infty[$.
   2. Sur l'intervalle $[-1\,;\,2]$, la fonction $f$ est concave : sa courbe est au-dessous de chacune de ses tangentes. Le nombre $0$ appartient à cet intervalle, donc la courbe $\mathcal{C}$ est au-dessous de la tangente $(\mathcal{T})$, d'équation $y=x+6$.

      Pour tout $x$ de $[-1\,;\,2]$, on a donc $f(x)\leqslant x+6$.

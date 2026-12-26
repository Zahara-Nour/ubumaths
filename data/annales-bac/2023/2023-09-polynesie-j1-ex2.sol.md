**Partie A**

1. **En $-\infty$.** On a $\lim\limits_{x\to-\infty}\left(x+\dfrac{1}{2}\right)=-\infty$ et $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$. Par produit, puis par somme avec $x$, qui tend vers $-\infty$ :

   $$\lim\limits_{x\to-\infty}f(x)=-\infty.$$

   **En $+\infty$.** Pour tout réel $x$ :

   $$f(x)=x\,\mathrm{e}^{-x}+\dfrac{1}{2}\,\mathrm{e}^{-x}+x$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme avec $x$, qui tend vers $+\infty$ :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
2.
   1. On dérive un produit, avec $\left(\mathrm{e}^{-x}\right)'=-\mathrm{e}^{-x}$. Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&\mathrm{e}^{-x}-\left(x+\dfrac{1}{2}\right)\mathrm{e}^{-x}+1\\
      \;\\
      &=&\left(\dfrac{1}{2}-x\right)\mathrm{e}^{-x}+1\end{array}$$

      On dérive une seconde fois :

      $$\begin{array}{rcl}f''(x)&=&-\mathrm{e}^{-x}-\left(\dfrac{1}{2}-x\right)\mathrm{e}^{-x}\\
      \;\\
      &=&\left(x-\dfrac{3}{2}\right)\mathrm{e}^{-x}.\end{array}$$
   2. Comme $\mathrm{e}^{-x}>0$, $f''(x)$ a le signe de $x-\dfrac{3}{2}$.

      On calcule $f'\left(\dfrac{3}{2}\right)=\left(\dfrac{1}{2}-\dfrac{3}{2}\right)\mathrm{e}^{-3/2}+1=1-\mathrm{e}^{-3/2}$. On note $m$ ce nombre.

      ```variation
      variable: x
      domain: -inf, 3/2, +inf

      sign: f''(x)
        -inf,3/2: -
        3/2: z
        3/2,+inf: +

      variation: f'(x)
        -inf: \;, top
        3/2: m, bottom
        +inf: \;, top
      ```

      La fonction $f'$ est décroissante sur $\left]{-}\infty\,;\,\dfrac{3}{2}\right]$ et croissante sur $\left[\dfrac{3}{2}\,;\,+\infty\right[$. Son minimum, atteint en $\dfrac{3}{2}$, est $m=1-\mathrm{e}^{-3/2}$.
   3. Comme $-\dfrac{3}{2}<0$ et que la fonction exponentielle est strictement croissante, $\mathrm{e}^{-3/2}<\mathrm{e}^{0}$, c'est-à-dire $\mathrm{e}^{-3/2}<1$. Donc $m>0$.

      Le minimum de $f'$ est strictement positif, donc $f'(x)>0$ pour tout $x\in\mathbb{R}$.
   4. La fonction $f$ est continue sur $\mathbb{R}$, car elle est dérivable. Elle est strictement croissante, car $f'(x)>0$ pour tout réel $x.$ Ses limites sont $-\infty$ en $-\infty$ et $+\infty$ en $+\infty$, et $0$ est compris entre les deux.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution sur $\mathbb{R}$.
   5. On balaie à la calculatrice : $f(-0{,}2855)\approx-0{,}0001$ et $f(-0{,}2845)\approx0{,}002$. La solution est comprise entre $-0{,}2855$ et $-0{,}2845$. Son arrondi à $10^{-3}$ est donc $-0{,}285$.

**Partie B**

1. Sur le graphique, la courbe $\mathcal{C}_h$ est d'abord concave (elle est sous ses tangentes), puis elle semble devenir légèrement convexe. On conjecture un seul point d'inflexion, d'abscisse $1{,}5$ environ.
2. Pour tout réel $x$, on factorise par $\mathrm{e}^{-x}$ :

   $$h''(x)=\left(x-\dfrac{3}{2}\right)\mathrm{e}^{-x}$$

   Comme $\mathrm{e}^{-x}>0$, $h''(x)$ a le signe de $x-\dfrac{3}{2}$. Il est négatif avant $\dfrac{3}{2}$, nul en $\dfrac{3}{2}$ et positif après. La dérivée seconde s'annule en changeant de signe une seule fois, en $\dfrac{3}{2}$.

   La courbe a donc un unique point d'inflexion, d'abscisse $\dfrac{3}{2}=1{,}5$ : la conjecture est validée.
3. Les points $A$ et $B$ n'ont pas la même abscisse. Le coefficient directeur de la droite $(AB)$ est :

   $$\dfrac{y_B-y_A}{x_B-x_A}=\dfrac{3{,}5-(-2{,}5)}{2-(-2)}=\dfrac{6}{4}=1{,}5$$

   Une équation de $(AB)$ est donc de la forme $y=1{,}5x+p$. Le point $B(2\,;\,3{,}5)$ appartient à la droite, donc $3{,}5=1{,}5\times2+p$, d'où $p=0{,}5$.

   La droite $(AB)$ a pour équation $y=1{,}5x+0{,}5$.
4. La tangente à $\mathcal{C}_h$ au point d'abscisse $0$ a pour équation $y=h'(0)\,x+h(0)$. C'est la droite $(AB)$, donc $h(0)=0{,}5$ et $h'(0)=1{,}5$.

   **Valeur de $b$.** On a $h(0)=(a\times0+b)\,\mathrm{e}^{0}+0=b$. Donc $b=0{,}5$.

   **Valeur de $a$.** Pour tout réel $x$ :

   $$h'(x)=a\,\mathrm{e}^{-x}-(ax+b)\,\mathrm{e}^{-x}+1$$

   Donc $h'(0)=a-b+1$. L'égalité $a-0{,}5+1=1{,}5$ donne $a=1$.

   On obtient $a=1$ et $b=\dfrac{1}{2}$ : la fonction $h$ est la fonction $f$ de la partie A.

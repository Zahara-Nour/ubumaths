**Partie A**

1. **En $-\infty$.** On sait que $\lim\limits_{x\to-\infty}\mathrm{e}^x=0$ et $\lim\limits_{x\to-\infty}(-x)=+\infty$. Par somme :

   $$\lim\limits_{x\to-\infty}h(x)=+\infty.$$

   **En $+\infty$.** La différence $\mathrm{e}^x-x$ est une forme indéterminée. Pour $x>0$, on met $x$ en facteur :

   $$h(x)=x\left(\dfrac{\mathrm{e}^x}{x}-1\right)$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^x}{x}=+\infty$. Donc la parenthèse tend vers $+\infty$ et, par produit :

   $$\lim\limits_{x\to+\infty}h(x)=+\infty.$$
2. La fonction $h$ est dérivable sur $\mathbb{R}$ comme différence de fonctions dérivables. Pour tout réel $x$ :

   $$h'(x)=\mathrm{e}^x-1$$

   La fonction exponentielle est strictement croissante et $\mathrm{e}^0=1$. Donc $h'(x)$ est strictement négatif si $x<0$ et strictement positif si $x>0$. De plus, $h'(0)=0$ et $h(0)=\mathrm{e}^0-0=1.$

   ```variation
   variable: x
   domain: -inf, 0, +inf

   sign: h'(x)
     -inf,0: -
     0: z
     0,+inf: +

   variation: h(x)
     -inf: +inf, top
     0: 1, bottom
     +inf: +inf, top
   ```

   La fonction $h$ est décroissante sur $]{-}\infty\,;\,0]$ et croissante sur $[0\,;\,+\infty[.$
3. Soit $a$ et $b$ deux réels tels que $0\leqslant a\leqslant b$. Ils appartiennent à $[0\,;\,+\infty[$, où la fonction $h$ est croissante. Donc $h(a)\leqslant h(b)$, c'est-à-dire $h(a)-h(b)\leqslant0.$

**Partie B**

1. La tangente $T$ a pour équation $y=f'(0)(x-0)+f(0)$. Pour tout réel $x$, $f'(x)=\mathrm{e}^x$, donc $f'(0)=1$ et $f(0)=1.$

   Une équation de $T$ est $y=x+1.$
2. On sait que $\lim\limits_{n\to+\infty}\dfrac{1}{n}=0$. La fonction exponentielle est continue en $0$, donc :

   $$\lim\limits_{n\to+\infty}\exp\left(\dfrac{1}{n}\right)=\mathrm{e}^0=1$$

   Par somme, la limite de $u_n$ est $1-0-1$ :

   $$\lim\limits_{n\to+\infty}u_n=0.$$
3.
   1. Pour tout entier $n\geqslant1$, on reconnaît la fonction $h$ dans l'expression de $u_n$ :

      $$u_n=h\left(\dfrac{1}{n}\right)-1$$

      De même, au rang suivant :

      $$u_{n+1}=h\left(\dfrac{1}{n+1}\right)-1$$

      Par différence, les deux termes $-1$ se compensent :

      $$u_{n+1}-u_n=h\left(\dfrac{1}{n+1}\right)-h\left(\dfrac{1}{n}\right).$$
   2. Soit $n$ un entier naturel non nul. Comme $0<n\leqslant n+1$, on obtient, en passant aux inverses :

      $$0\leqslant\dfrac{1}{n+1}\leqslant\dfrac{1}{n}$$

      On applique la question 3 de la partie A avec $a=\dfrac{1}{n+1}$ et $b=\dfrac{1}{n}$ :

      $$h\left(\dfrac{1}{n+1}\right)-h\left(\dfrac{1}{n}\right)\leqslant0$$

      Donc $u_{n+1}-u_n\leqslant0$ pour tout entier $n\geqslant1$ : la suite $(u_n)$ est décroissante.
4. D'après la partie A, le minimum de $h$ est $1$. Donc, pour tout réel $x$, $\mathrm{e}^x-x\geqslant1$, c'est-à-dire $\mathrm{e}^x\geqslant x+1$ : la courbe $\mathcal{C}_f$ est au-dessus de $T.$

   Au point d'abscisse $\tfrac{1}{n}$, l'écart est donc l'ordonnée sur $\mathcal{C}_f$ moins l'ordonnée sur $T$ :

   $$f\left(\dfrac{1}{n}\right)-\left(\dfrac{1}{n}+1\right)=u_n$$

   On cherche donc le premier terme inférieur à $10^{-2}=0{,}01$. Dans le tableau, $u_7\approx0{,}0107$ est supérieur à $0{,}01$ et $u_8\approx0{,}0081$ est inférieur à $0{,}01$. Comme la suite est décroissante, les termes précédant $u_7$ sont aussi supérieurs à $0{,}01.$

   La plus petite valeur cherchée est $n=8.$

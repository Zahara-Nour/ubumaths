1. Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{x}}{x}=+\infty$. Or $f(x)=\dfrac{x}{\mathrm{e}^{x}}$ est l'inverse de ce quotient, pour $x>0$. Donc :

   $$\lim\limits_{x\to+\infty}f(x)=0$$

   La courbe $\mathcal{C}_f$ possède une asymptote horizontale en $+\infty$ : l'axe des abscisses, d'équation $y=0$.
2. La fonction $f$ est un produit. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. Pour tout réel $x\geqslant0$ :

   $$\begin{array}{rcl}f'(x)&=&1\times\mathrm{e}^{-x}+x\times\left(-\mathrm{e}^{-x}\right)\\
   &=&(1-x)\,\mathrm{e}^{-x}.\end{array}$$
3. Comme $\mathrm{e}^{-x}>0$, $f'(x)$ a le signe de $1-x$ : positif avant $1$, nul en $1$, négatif après. De plus, $f(0)=0$ et $f(1)=\mathrm{e}^{-1}=\dfrac{1}{\mathrm{e}}$.

   ```variation
   variable: x
   domain: 0, 1, +inf

   sign: f'(x)
     0,1: +
     1: z
     1,+inf: -

   variation: f(x)
     0: 0, bottom
     1: \dfrac{1}{\mathrm{e}}, top
     +inf: 0, bottom
   ```
4. On compare d'abord le maximum à $\dfrac{367}{1\,000}$. À la calculatrice, $\dfrac{1}{\mathrm{e}}\approx0{,}3679$, donc $\dfrac{1}{\mathrm{e}}>0{,}367$.

   **Sur $[0\,;\,1]$.** La fonction $f$ est continue, car elle est dérivable, et strictement croissante. De plus, $f(0)=0$ et $f(1)=\dfrac{1}{\mathrm{e}}$. Comme $0{,}367$ est compris entre $0$ et $\dfrac{1}{\mathrm{e}}$, l'équation $f(x)=0{,}367$ a une unique solution dans cet intervalle, d'après le théorème des valeurs intermédiaires appliqué à une fonction strictement monotone.

   **Sur $[1\,;\,+\infty[$.** La fonction $f$ est continue et strictement décroissante. De plus, $f(1)=\dfrac{1}{\mathrm{e}}$ et $\lim\limits_{x\to+\infty}f(x)=0$. De même, l'équation a une unique solution dans cet intervalle.

   Le nombre $1$ n'est pas solution, car $f(1)\neq0{,}367$ : ces deux solutions sont différentes. L'équation $f(x)=\dfrac{367}{1\,000}$ a donc **exactement deux solutions** sur $[0\,;\,+\infty[$.
5. Comme $\mathrm{e}^{-x}>0$, $f''(x)$ a le signe de $x-2$ :

   – sur $[0\,;\,2]$, $f''(x)\leqslant0$, donc $f$ est concave ;

   – sur $[2\,;\,+\infty[$, $f''(x)\geqslant0$, donc $f$ est convexe.

   La dérivée seconde s'annule en changeant de signe en $2$ : la courbe $\mathcal{C}_f$ a un unique point d'inflexion, d'abscisse $2$.
6.
   1. La tangente $T_a$ a pour équation $y=f'(a)(x-a)+f(a)$. Son coefficient directeur est $f'(a)=(1-a)\,\mathrm{e}^{-a}$. Son ordonnée à l'origine est :

      $$\begin{array}{rcl}f(a)-a\,f'(a)&=&a\,\mathrm{e}^{-a}-a(1-a)\,\mathrm{e}^{-a}\\
      &=&\left(a-a+a^2\right)\mathrm{e}^{-a}\\
      &=&a^2\,\mathrm{e}^{-a}\end{array}$$

      Une équation réduite de $T_a$ est donc bien :

      $$y=\left((1-a)\,\mathrm{e}^{-a}\right)x+a^2\,\mathrm{e}^{-a}.$$
   2. Le point $H_a$ est le point de $T_a$ d'abscisse $0$. Son ordonnée est l'ordonnée à l'origine de $T_a$ :

      $$g(a)=a^2\,\mathrm{e}^{-a}.$$
   3. On étudie les variations de la fonction $g$ sur $[0\,;\,+\infty[$. Elle est dérivable comme produit de fonctions dérivables. Pour tout réel $a\geqslant0$ :

      $$\begin{array}{rcl}g'(a)&=&2a\,\mathrm{e}^{-a}-a^2\,\mathrm{e}^{-a}\\
      &=&a(2-a)\,\mathrm{e}^{-a}\end{array}$$

      Comme $a\geqslant0$ et $\mathrm{e}^{-a}>0$, $g'(a)$ est positif sur $[0\,;\,2]$ et négatif sur $[2\,;\,+\infty[$. La fonction $g$ est donc croissante sur $[0\,;\,2]$, puis décroissante sur $[2\,;\,+\infty[$ : elle atteint son maximum en $a=2$.

      Or, d'après la question 5, le point de $\mathcal{C}_f$ d'abscisse $2$ est son point d'inflexion. Donc $g(a)$ est maximum lorsque $A$ est le point d'inflexion de $\mathcal{C}_f$.

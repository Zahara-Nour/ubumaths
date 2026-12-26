**Partie A**

1. Sur l'intervalle $[1\,;\,2]$, la courbe $\mathcal{C}_1$ est au-dessus de l'axe des abscisses. Si $\mathcal{C}_1$ représentait $g'$, la fonction $g$, représentée par $\mathcal{C}_2$, serait croissante sur cet intervalle. Or $\mathcal{C}_2$ descend entre ces abscisses : c'est impossible.

   Donc $\mathcal{C}_1$ représente $g$ et $\mathcal{C}_2$ représente $g'$.

   *Vérification :* $\mathcal{C}_2$ est au-dessus de l'axe des abscisses entre $-2$ et $1$, et en dessous ailleurs. C'est bien entre $-2$ et $1$ que $\mathcal{C}_1$ monte.
2. La tangente au point d'abscisse $0$ a pour équation $y=g'(0)\,x+g(0)$.

   La courbe $\mathcal{C}_1$ passe par $(0\,;\,1)$, donc $g(0)=1$. La courbe $\mathcal{C}_2$ passe par $(0\,;\,2)$, donc $g'(0)=2$. L'équation réduite est bien $y=2x+1$.

**Partie B**

1. La fonction $f_0$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

   $$\begin{array}{rcl}f_0'(x)&=&(2x+3)\,\mathrm{e}^{-x}-\left(x^2+3x\right)\mathrm{e}^{-x}\\
   &=&(2x+3)\,\mathrm{e}^{-x}-f_0(x)\end{array}$$

   Donc $f_0(x)+f_0'(x)=(2x+3)\,\mathrm{e}^{-x}$ : $f_0$ est une solution de $(E)$.
2. L'équation $(E_0)$ s'écrit $y'=-y$. Ses solutions sont les fonctions $x\mapsto C\,\mathrm{e}^{-x}$, où $C$ est un réel.
3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $f_0$ aux solutions de $(E_0)$. Ce sont les fonctions :

   $$x\mapsto\left(x^2+3x+C\right)\mathrm{e}^{-x},\quad\text{où }C\in\mathbb{R}.$$
4. La fonction $g$ est une solution de $(E)$, donc $g(x)=\left(x^2+3x+C\right)\mathrm{e}^{-x}$ avec $C$ réel. Or $g(0)=1$ d'après la partie A, et $g(0)=C\,\mathrm{e}^0=C$. Donc $C=1$ et :

   $$g(x)=\left(x^2+3x+1\right)\mathrm{e}^{-x}.$$
5. Soit $h$ une solution de $(E)$ : $h(x)=\left(x^2+3x+C\right)\mathrm{e}^{-x}$. On dérive deux fois :

   $$\begin{array}{rcl}h'(x)&=&\left(2x+3-x^2-3x-C\right)\mathrm{e}^{-x}\\
   &=&\left(-x^2-x+3-C\right)\mathrm{e}^{-x}\end{array}$$

   $$\begin{array}{rcl}h''(x)&=&\left(-2x-1+x^2+x-3+C\right)\mathrm{e}^{-x}\\
   &=&\left(x^2-x+C-4\right)\mathrm{e}^{-x}\end{array}$$

   Les points d'inflexion correspondent aux changements de signe de $h''$. Comme $\mathrm{e}^{-x}>0$, $h''(x)$ a le signe du trinôme $x^2-x+C-4$. Il change de signe exactement deux fois lorsque son discriminant est strictement positif :

   $$\Delta=(-1)^2-4(C-4)=17-4C$$

   et $\Delta>0$ équivaut à $C<\dfrac{17}{4}$.

   Les solutions cherchées sont donc les fonctions $x\mapsto\left(x^2+3x+C\right)\mathrm{e}^{-x}$ avec $C<\dfrac{17}{4}$.

**Partie C**

1. Pour tout réel $x$ :

   $$f(x)=x^2\,\mathrm{e}^{-x}+3x\,\mathrm{e}^{-x}+2\,\mathrm{e}^{-x}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}x^2\,\mathrm{e}^{-x}=0$ et $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$
2.
   1. On dérive un produit. Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&(2x+3)\,\mathrm{e}^{-x}-\left(x^2+3x+2\right)\mathrm{e}^{-x}\\
      &=&\left(-x^2-x+1\right)\mathrm{e}^{-x}.\end{array}$$
   2. Comme $\mathrm{e}^{-x}>0$, $f'(x)$ a le signe de $-x^2-x+1$. Le discriminant de ce trinôme est $\Delta=(-1)^2-4\times(-1)\times1=5$. Ses racines sont :

      $$x_1=\dfrac{-1-\sqrt{5}}{2}\quad\text{et}\quad x_2=\dfrac{-1+\sqrt{5}}{2}$$

      Le coefficient de $x^2$ est négatif : le trinôme est positif entre ses racines, négatif à l'extérieur.

      ```variation
      variable: x
      domain: -inf, x_1, x_2, +inf

      sign: f'(x)
        -inf,x_1: -
        x_1: z
        x_1,x_2: +
        x_2: z
        x_2,+inf: -

      variation: f(x)
        -inf: +inf, top
        x_1: f(x_1), bottom
        x_2: f(x_2), top
        +inf: 0, bottom
      ```

      La fonction $f$ est donc décroissante sur $]-\infty\,;\,x_1]$, croissante sur $[x_1\,;\,x_2]$, puis décroissante sur $[x_2\,;\,+\infty[$.
3. Si $x\geqslant0$, alors $x^2\geqslant0$ et $3x\geqslant0$, donc $x^2+3x+2\geqslant2$. Comme $\mathrm{e}^{-x}>0$, on a $f(x)>0$ : $f$ est positive sur $[0\,;\,+\infty[$.
4. La fonction $f$ est continue et positive sur $[0\,;\,\alpha]$. L'aire cherchée est donc égale à l'intégrale de $f$ entre $0$ et $\alpha$ :

   $$\begin{array}{rcl}\mathcal{A}(\alpha)&=&\displaystyle\int_0^{\alpha}f(x)\,\mathrm{d}x\\
   &=&F(\alpha)-F(0)\\
   &=&\left(-\alpha^2-5\alpha-7\right)\mathrm{e}^{-\alpha}+7\end{array}$$

   L'aire est $\mathcal{A}(\alpha)=7-\left(\alpha^2+5\alpha+7\right)\mathrm{e}^{-\alpha}$ unités d'aire.

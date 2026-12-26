**Partie A**

1. La fonction $x\mapsto\mathrm{e}^{-\frac{1}{3}x}$ est de la forme $x\mapsto\mathrm{e}^{ax}$ : sa dérivée est $x\mapsto-\dfrac{1}{3}\,\mathrm{e}^{-\frac{1}{3}x}$. Donc, pour tout réel $x$ :

   $$\begin{array}{rcl}g'(x)&=&2\times\left(-\dfrac{1}{3}\right)\mathrm{e}^{-\frac{1}{3}x}+\dfrac{2}{3}\\
   \;\\
   &=&-\dfrac{2}{3}\,\mathrm{e}^{-\frac{1}{3}x}+\dfrac{2}{3}.\end{array}$$
2. On factorise : $g'(x)=\dfrac{2}{3}\left(1-\mathrm{e}^{-\frac{1}{3}x}\right)$. Le signe de $g'(x)$ est donc celui de $1-\mathrm{e}^{-\frac{1}{3}x}$.

   La fonction exponentielle est strictement croissante et $\mathrm{e}^0=1$, donc :

   $$\begin{array}{rcl}1-\mathrm{e}^{-\frac{1}{3}x}>0&\iff&\mathrm{e}^{-\frac{1}{3}x}<\mathrm{e}^0\\
   &\iff&-\tfrac{1}{3}x<0\\
   &\iff&x>0\end{array}$$

   De même, $g'(x)=0$ équivaut à $x=0$, et $g'(x)<0$ équivaut à $x<0$. De plus, $g(0)=2\,\mathrm{e}^0+0-2=0$.

   ```variation
   variable: x
   domain: -inf, 0, +inf

   sign: g'(x)
     -inf,0: -
     0: z
     0,+inf: +

   variation: g(x)
     -inf: \;, top
     0: 0, bottom
     +inf: \;, top
   ```

   La fonction $g$ est décroissante sur $]{-}\infty\,;\,0]$ et croissante sur $[0\,;\,+\infty[$.
3. D'après la question précédente, la fonction $g$ admet un minimum en $0$, et ce minimum vaut $g(0)=0$.

   Donc, pour tout réel $x$, $g(x)\geqslant0$. De plus, $g$ est strictement décroissante puis strictement croissante : $g(x)$ ne s'annule que pour $x=0$.

**Partie B**

1. L'équation $(E)$ s'écrit $y'=-\dfrac{1}{3}y$. Elle est de la forme $y'=ay$ avec $a=-\tfrac{1}{3}$.

   Ses solutions sont donc les fonctions $x\mapsto C\,\mathrm{e}^{-\frac{1}{3}x}$, où $C$ est un réel.
2. Soit $y$ une solution de $(E)$ : $y(x)=C\,\mathrm{e}^{-\frac{1}{3}x}$, avec $C$ réel. Sa courbe passe par $M(0\,;\,2)$ lorsque $y(0)=2$. Or $y(0)=C\,\mathrm{e}^0=C$, donc $C=2$.

   La solution cherchée est la fonction $x\mapsto2\,\mathrm{e}^{-\frac{1}{3}x}$.
3.
   1. La fonction $f$ est la solution trouvée à la question 2. Elle vérifie $3f'+f=0$, donc, pour tout réel $x$ :

      $$f'(x)=-\dfrac{1}{3}f(x)$$

      En particulier $f(0)=2$ et $f'(0)=-\dfrac{2}{3}$. La tangente au point d'abscisse $0$ a pour équation $y=f'(0)(x-0)+f(0)$, c'est-à-dire :

      $$y=-\dfrac{2}{3}x+2.$$
   2. On étudie le signe de la différence entre $f(x)$ et l'ordonnée du point de $(\Delta_0)$ d'abscisse $x$ :

      $$\begin{array}{l}f(x)-\left(-\dfrac{2}{3}x+2\right)\\
      \;\\
      =2\,\mathrm{e}^{-\frac{1}{3}x}+\dfrac{2}{3}x-2\\
      \;\\
      =g(x)\end{array}$$

      D'après la partie A, $g(x)\geqslant0$ pour tout réel $x$, et $g(x)=0$ seulement pour $x=0.$

      La courbe $\mathcal{C}_f$ est donc au-dessus de la tangente $(\Delta_0)$ sur $\mathbb{R}$, et elle ne la touche qu'au point $M$.

**Partie C**

1. Pour tout réel $x$, $f'(x)=-\dfrac{1}{3}f(x)$. La tangente $(\Delta_a)$ a donc pour équation :

   $$\begin{array}{rcl}y&=&f'(a)(x-a)+f(a)\\
   &=&-\tfrac{1}{3}f(a)(x-a)+f(a)\\
   &=&f(a)\left(1-\tfrac{x-a}{3}\right)\end{array}$$

   Le point $P$ est le point de $(\Delta_a)$ d'ordonnée $0$. Or $f(a)=2\,\mathrm{e}^{-\frac{1}{3}a}$ n'est pas nul, donc :

   $$\begin{array}{rcl}y=0&\iff&1-\tfrac{x-a}{3}=0\\
   &\iff&x-a=3\\
   &\iff&x=a+3\end{array}$$

   La tangente $(\Delta_a)$ coupe bien l'axe des abscisses au point $P$ d'abscisse $a+3$.
2. On applique la question précédente avec $a=-2$ : la tangente $(\Delta_{-2})$ coupe l'axe des abscisses au point d'abscisse $-2+3=1$.

   On place donc le point $B$ de la courbe $\mathcal{C}_f$ d'abscisse $-2$, puis le point $P(1\,;\,0)$ de l'axe des abscisses. La tangente $(\Delta_{-2})$ est la droite $(BP)$.

   ```courbe
   x: -4 ; 4
   y: -1 ; 7
   grille: 1 ; 1
   f(x) = 2*exp(-x/3)   bleu   nom=\mathcal{C}_f
   t(x) = 2*exp(2/3)*(1-(x+2)/3)   rouge
   points: B(-2 ; f(-2)), P(1 ; 0)
   description: La courbe de f, décroissante et au-dessus de l'axe des abscisses. La droite tracée passe par le point B de la courbe, d'abscisse -2, et par le point P(1 ; 0) : elle est tangente à la courbe en B.
   ```

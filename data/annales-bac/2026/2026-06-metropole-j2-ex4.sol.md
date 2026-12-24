**Partie A**

1.
   1. Au point $C$ d'abscisse $1$, la tangente à la courbe est parallèle à l'axe des abscisses : son coefficient directeur est nul. Donc $f'(1)=0$.
   2. Sur l'intervalle $[0\,;\,3]$, la courbe $\mathcal{C}_f$ coupe l'axe des abscisses en un seul point, le point $A$. La solution de l'équation $f(x)=0$ est donc $\dfrac{1}{2}$.
2. Le nombre $f'\left(\dfrac{1}{2}\right)$ est le coefficient directeur de la tangente $T_A$. Cette droite passe par $A\left(\dfrac{1}{2}\,;\,0\right)$ et $B\left(1\,;\,\mathrm{e}^2\right)$, donc :

   $$f'\left(\dfrac{1}{2}\right)=\dfrac{\mathrm{e}^2-0}{1-\tfrac{1}{2}}=2\,\mathrm{e}^2.$$
3. Soit $F$ une primitive de $f$ : on a $F'=f$, donc le signe de $f$ donne les variations de $F$.

   Sur le graphique, $f$ est négative sur $\left[0\,;\,0{,}5\right],$ puis positive à partir de $0{,}5$. Donc $F$ est décroissante sur $\left[0\,;\,0{,}5\right]$, puis croissante : son minimum est atteint en $0{,}5$.

   La courbe $\mathcal{C}_3$ descend encore après l'abscisse $0{,}5$, jusqu'à l'abscisse $0{,}9$ environ. Elle ne représente donc pas une primitive de $f$.

   Les courbes $\mathcal{C}_1$ et $\mathcal{C}_2$ ont bien leur minimum à l'abscisse $0{,}5$. Comme deux des trois courbes représentent des primitives de $f$, **ce sont** $\mathcal{C}_1$ **et** $\mathcal{C}_2$.

   *Vérification :* deux primitives d'une même fonction diffèrent d'une constante. Sur le graphique, on passe bien de $\mathcal{C}_2$ à $\mathcal{C}_1$ en montant de 2 unités.

**Partie B**

1.
   1. Pour tout $x\geqslant0$, on a $-2x+3=2-(2x-1)$. Donc :

      $$\mathrm{e}^{-2x+3}=\mathrm{e}^{2-(2x-1)}=\dfrac{\mathrm{e}^2}{\mathrm{e}^{2x-1}}$$

      En multipliant par $2x-1$, on obtient :

      $$f(x)=\mathrm{e}^2\times\dfrac{2x-1}{\mathrm{e}^{2x-1}}.$$
   2. On pose $X=2x-1$. Quand $x$ tend vers $+\infty$, $X$ tend aussi vers $+\infty$. Par croissances comparées :

      $$\lim\limits_{X\to+\infty}\dfrac{X}{\mathrm{e}^X}=0$$

      Donc, en multipliant par la constante $\mathrm{e}^2$ :

      $$\lim\limits_{x\to+\infty}f(x)=0.$$
2.
   1. On dérive un produit. La dérivée de $x\mapsto2x-1$ est $2$, et celle de $x\mapsto\mathrm{e}^{-2x+3}$ est $x\mapsto-2\,\mathrm{e}^{-2x+3}$. Pour tout $x\geqslant0$ :

      $$\begin{array}{rcl}f'(x)&=&2\,\mathrm{e}^{-2x+3}\\
      &&+(2x-1)\times(-2)\,\mathrm{e}^{-2x+3}\\
      &=&(2-4x+2)\,\mathrm{e}^{-2x+3}\\
      &=&(-4x+4)\,\mathrm{e}^{-2x+3}\end{array}$$
   2. Comme $\mathrm{e}^{-2x+3}>0$, $f'(x)$ a le signe de $-4x+4$. Or $-4x+4>0$ équivaut à $x<1.$ Donc $f'(x)$ est positif sur $[0\,;\,1[$, nul en $1$, négatif sur $]1\,;\,+\infty[$.

      On calcule $f(0)=-\mathrm{e}^3$ et $f(1)=1\times\mathrm{e}^1=\mathrm{e}$.

   ```variation
   variable: x
   domain: 0, 1, +inf

   sign: f'(x)
     0,1: +
     1: z
     1,+inf: -

   variation: f(x)
     0: -\mathrm{e}^3, bottom
     1: \mathrm{e}, top
     +inf: 0, bottom
   ```
3. **La contrainte.** À l'abscisse $\alpha$, le bord du logo va du point de $\mathcal{C}_f$, d'ordonnée $f(\alpha)$, à son symétrique, d'ordonnée $-f(\alpha)$. Sa longueur est donc $2f(\alpha)$, en centimètre. Le client impose $2f(\alpha)=0{,}3$, c'est-à-dire $f(\alpha)=0{,}15$.

   **Existence et unicité.** Sur $[1\,;\,+\infty[$, la fonction $f$ est continue, car elle est dérivable, et strictement décroissante. De plus, $f(1)=\mathrm{e}$ et $\lim\limits_{x\to+\infty}f(x)=0$.

   Or $0{,}15$ est compris entre $0$ et $\mathrm{e}$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0{,}15$ admet une unique solution $\alpha$ dans $[1\,;\,+\infty[$.

   **Valeur approchée.** À la calculatrice, $f(3{,}25)\approx0{,}166$ et $f(3{,}35)\approx0{,}141$. Donc $\alpha$ est compris entre $3{,}25$ et $3{,}35$ : sa valeur arrondie au dixième est $3{,}3$.

**Partie C**

1. On pose, pour $x\in[0{,}5\,;\,3{,}3]$ :

   $$\begin{array}{ll}u(x)=2x-1&u'(x)=2\\
   v'(x)=\mathrm{e}^{-2x+3}&v(x)=-\tfrac{1}{2}\,\mathrm{e}^{-2x+3}\end{array}$$

   Les fonctions $u$ et $v$ sont dérivables et leurs dérivées sont continues. Par intégration par parties, $I$ est la somme de deux termes.

   Le premier est :

   $$\Big[u(x)\,v(x)\Big]_{0{,}5}^{3{,}3}\,=\,\Big[{-}\dfrac{2x-1}{2}\,\mathrm{e}^{-2x+3}\Big]_{0{,}5}^{3{,}3}$$

   Il vaut $-\dfrac{5{,}6}{2}\,\mathrm{e}^{-3{,}6}-0=-2{,}8\,\mathrm{e}^{-3{,}6}$.

   Le second est :

   $$-\int_{0{,}5}^{3{,}3}u'(x)\,v(x)\,\mathrm{d}x\,=\,\int_{0{,}5}^{3{,}3}\mathrm{e}^{-2x+3}\,\mathrm{d}x$$

   Une primitive de $x\mapsto\mathrm{e}^{-2x+3}$ est $x\mapsto-\dfrac{1}{2}\,\mathrm{e}^{-2x+3}$. Ce second terme vaut donc $-0{,}5\,\mathrm{e}^{-3{,}6}+0{,}5\,\mathrm{e}^2$.

   En ajoutant les deux termes :

   $$I=0{,}5\,\mathrm{e}^2-3{,}3\,\mathrm{e}^{-3{,}6}$$

   À la calculatrice, $I\approx3{,}604$. L'intégrale $I$ arrondie au dixième est bien égale à $3{,}6$.
2. Sur $[0{,}5\,;\,3{,}3]$, la fonction $f$ est continue et positive. Avec $\alpha\approx3{,}3$, l'intégrale $I$ est donc l'aire, en $\text{cm}^2$, de la moitié du logo située au-dessus de l'axe des abscisses.

   L'autre moitié est son image par une symétrie : elle a la même aire. L'aire du logo est donc $2I$.

   L'épaisseur de la plaque est $0{,}2~\text{cm}$, donc le volume est :

   $$2I\times0{,}2=0{,}4\,I\approx1{,}44$$

   Le volume du porte-clé est d'environ $1{,}4~\text{cm}^3$.

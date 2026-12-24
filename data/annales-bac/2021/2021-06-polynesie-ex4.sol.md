**Partie 1**

1. La courbe $\mathcal{C}$ passe par $A(0\,;\,2)$, donc $f(0)=2$.

   Le nombre $f'(0)$ est le coefficient directeur de la tangente à $\mathcal{C}$ en $A$, c'est-à-dire de la droite $(AB)$ :

   $$f'(0)=\dfrac{y_B-y_A}{x_B-x_A}=\dfrac{0-2}{2-0}=-1.$$
2. À droite du point $A$, la courbe semble située au-dessus de ses tangentes. La fonction $f$ semble donc convexe sur l'intervalle $[0\,;\,+\infty[$.

**Partie 2**

1. L'équation $(H)$ est de la forme $y'=ay$ avec $a=-1$. Ses solutions sur $\mathbb{R}$ sont les fonctions $x\mapsto C\,\mathrm{e}^{-x}$, où $C$ est un réel.
2. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $g$ aux solutions de $(H)$. Ce sont les fonctions :

   $$x\mapsto x\,\mathrm{e}^{-x}+C\,\mathrm{e}^{-x},\quad\text{où }C\in\mathbb{R}.$$
3. La fonction $f$ est une solution de $(E)$, donc il existe un réel $C$ tel que, pour tout réel $x$ :

   $$f(x)=x\,\mathrm{e}^{-x}+C\,\mathrm{e}^{-x}$$

   Or $f(0)=0+C\,\mathrm{e}^0=C$ et $f(0)=2$, donc $C=2$. Ainsi, pour tout réel $x$ :

   $$f(x)=x\,\mathrm{e}^{-x}+2\,\mathrm{e}^{-x}=(x+2)\,\mathrm{e}^{-x}.$$

**Partie 3**

1.
   1. La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&1\times\mathrm{e}^{-x}+(x+2)\times\left(-\mathrm{e}^{-x}\right)\\
      &=&(1-x-2)\,\mathrm{e}^{-x}\\
      &=&(-x-1)\,\mathrm{e}^{-x}.\end{array}$$
   2. Pour tout réel $x$, $\mathrm{e}^{-x}>0$, donc $f'(x)$ a le signe de $-x-1$. Or $-x-1>0$ équivaut à $x<-1$. Donc $f'(x)$ est strictement positif sur $]{-}\infty\,;\,-1[$, nul en $-1$ et strictement négatif sur $]{-}1\,;\,+\infty[$.

      ```variation
      variable: x
      domain: -inf, -1, +inf

      sign: f'(x)
        -inf,-1: +
        -1: z
        -1,+inf: -

      variation: f(x)
        -inf: \;, bottom
        -1: \mathrm{e}, top
        +inf: \;, bottom
      ```

      La fonction $f$ est croissante sur $]{-}\infty\,;\,-1]$ et décroissante sur $[-1\,;\,+\infty[$. Elle admet donc un maximum, atteint en $-1$, égal à :

      $$f(-1)=(-1+2)\,\mathrm{e}^{1}=\mathrm{e}.$$
2.
   1. La fonction $f'$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

      $$\begin{array}{rcl}f''(x)&=&-\mathrm{e}^{-x}+(-x-1)\times\left(-\mathrm{e}^{-x}\right)\\
      &=&(-1+x+1)\,\mathrm{e}^{-x}\\
      &=&x\,\mathrm{e}^{-x}.\end{array}$$
   2. Si $x\geqslant0$, alors $x\,\mathrm{e}^{-x}\geqslant0$, car $\mathrm{e}^{-x}>0$. La dérivée seconde $f''$ est donc positive sur $[0\,;\,+\infty[$.

      Oui, on peut affirmer que $f$ est convexe sur l'intervalle $[0\,;\,+\infty[$.

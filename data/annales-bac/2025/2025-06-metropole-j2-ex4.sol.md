**Partie A**

1. On cherche l'abscisse du point de la courbe $\mathcal{C}_d$ d'ordonnée $15$. On lit environ $2$ : le chariot a parcouru 15 m au bout d'environ 2 secondes.
2. La courbe reste sous son asymptote $\Delta$ et s'en rapproche. On lit que $\Delta$ coupe l'axe des ordonnées un peu en dessous de $23$. Il faut donc prévoir une zone de freinage d'environ 23 m.
3. $d'(4{,}7)$ est le coefficient directeur de la tangente $T$. On lit que $T$ passe par $A(4{,}7\,;\,21)$ et par le point de coordonnées $(0\,;\,16{,}3)$ :

   $$d'(4{,}7)\approx\dfrac{21-16{,}3}{4{,}7-0}=1$$

   **Interprétation :** 4,7 secondes après son arrivée sur la zone de freinage, le chariot a une vitesse d'environ 1 mètre par seconde.

**Partie B**

1.
   1. L'équation $(E')$ s'écrit $y'=-0{,}6y$. Ses solutions sur $[0\,;\,+\infty[$ sont les fonctions $t\mapsto C\,\mathrm{e}^{-0{,}6t}$, où $C$ est un réel.
   2. La fonction $g$ est dérivable sur $[0\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout $t\geqslant0$ :

      $$\begin{array}{rcl}g'(t)&=&1\times\mathrm{e}^{-0{,}6t}+t\times\left(-0{,}6\,\mathrm{e}^{-0{,}6t}\right)\\
      &=&\mathrm{e}^{-0{,}6t}-0{,}6g(t)\end{array}$$

      Donc $g'(t)+0{,}6g(t)=\mathrm{e}^{-0{,}6t}$ : $g$ est une solution de $(E)$.
   3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $g$ aux solutions de $(E')$. Ce sont les fonctions :

      $$t\mapsto(C+t)\,\mathrm{e}^{-0{,}6t},\quad\text{où }C\in\mathbb{R}.$$
   4. La fonction $v$ est une solution de $(E)$ : il existe un réel $C$ tel que $v(t)=(C+t)\,\mathrm{e}^{-0{,}6t}$ pour tout $t\geqslant0$. Or $v(0)=12$ et $v(0)=(C+0)\,\mathrm{e}^0=C$. Donc $C=12$ et, pour tout $t\geqslant0$ :

      $$v(t)=(12+t)\,\mathrm{e}^{-0{,}6t}.$$
2.
   1. On dérive un produit. Pour tout $t\geqslant0$ :

      $$\begin{array}{rcl}v'(t)&=&\mathrm{e}^{-0{,}6t}+(12+t)\times\left(-0{,}6\,\mathrm{e}^{-0{,}6t}\right)\\
      &=&(1-7{,}2-0{,}6t)\,\mathrm{e}^{-0{,}6t}\\
      &=&(-6{,}2-0{,}6t)\,\mathrm{e}^{-0{,}6t}.\end{array}$$
   2. On étudie séparément les deux termes de la somme.

      - Comme $\lim\limits_{t\to+\infty}(-0{,}6t)=-\infty$ et $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$, on a par composition $\lim\limits_{t\to+\infty}12\,\mathrm{e}^{-0{,}6t}=0$.
      - Par croissances comparées, $\lim\limits_{X\to+\infty}\dfrac{\mathrm{e}^X}{X}=+\infty$, donc $\lim\limits_{X\to+\infty}\dfrac{X}{\mathrm{e}^X}=0$. Avec $X=0{,}6t$, qui tend vers $+\infty$, on obtient $\lim\limits_{t\to+\infty}\dfrac{0{,}6t}{\mathrm{e}^{0{,}6t}}=0$.

      Par produit et par somme :

      $$\lim\limits_{t\to+\infty}v(t)=0.$$
   3. Soit $t\geqslant0$. On a $\mathrm{e}^{-0{,}6t}>0$ et $-6{,}2-0{,}6t\leqslant-6{,}2<0$, donc $v'(t)<0$. La fonction $v$ est strictement décroissante sur $[0\,;\,+\infty[$.

      ```variation
      variable: t
      domain: 0, +inf

      sign: v'(t)
        0,+inf: -

      variation: v(t)
        0: 12, top
        +inf: 0, bottom
      ```
   4. La fonction $v$ est continue, car dérivable, et strictement décroissante sur $[0\,;\,+\infty[$. De plus, $v(0)=12$ et $\lim\limits_{t\to+\infty}v(t)=0$. Le nombre $1$ est compris entre $0$ et $12$.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $v(t)=1$ admet une unique solution $\alpha$ dans $[0\,;\,+\infty[$.

      À la calculatrice, $v(4{,}69)\approx1{,}001$ et $v(4{,}70)\approx0{,}995$. Donc $4{,}69<\alpha<4{,}70$, et $\alpha\approx4{,}7$.
3. La fonction $v$ est strictement décroissante et $v(\alpha)=1$. Donc $v(t)\leqslant1$ équivaut à $t\geqslant\alpha$.

   Le système entre en action au bout de $\alpha$ secondes, soit environ 4,7 secondes après l'arrivée du chariot sur la zone de freinage.

**Partie C**

1. Soit $t\geqslant0$. On pose, pour tout $x$ de $[0\,;\,t]$ :

   - $a(x)=12+x$, donc $a'(x)=1$ ;
   - $b'(x)=\mathrm{e}^{-0{,}6x}$, et on choisit $b(x)=-\dfrac{5}{3}\,\mathrm{e}^{-0{,}6x}$, car $\dfrac{1}{0{,}6}=\dfrac{5}{3}$.

   Les fonctions $a$ et $b$ sont dérivables et leurs dérivées sont continues. Par intégration par parties :

   $$d(t)=\left[a(x)b(x)\right]_0^t-\displaystyle\int_0^t a'(x)b(x)\,\mathrm{d}x$$

   On calcule le crochet :

   $$\left[a(x)b(x)\right]_0^t=-\dfrac{5}{3}(12+t)\,\mathrm{e}^{-0{,}6t}+20$$

   On calcule ensuite l'intégrale :

   $$\displaystyle\int_0^t-\dfrac{5}{3}\,\mathrm{e}^{-0{,}6x}\,\mathrm{d}x=\left[\dfrac{25}{9}\,\mathrm{e}^{-0{,}6x}\right]_0^t$$

   Elle est égale à $\dfrac{25}{9}\,\mathrm{e}^{-0{,}6t}-\dfrac{25}{9}$. On soustrait et on met $\mathrm{e}^{-0{,}6t}$ en facteur :

   $$d(t)=\mathrm{e}^{-0{,}6t}\left(-20-\dfrac{5}{3}t-\dfrac{25}{9}\right)+20+\dfrac{25}{9}$$

   Comme $20+\dfrac{25}{9}=\dfrac{180+25}{9}=\dfrac{205}{9}$, on obtient :

   $$d(t)=\mathrm{e}^{-0{,}6t}\left(-\dfrac{5}{3}t-\dfrac{205}{9}\right)+\dfrac{205}{9}.$$
2. Le dispositif se déclenche à l'instant $\alpha$. La distance parcourue avant le déclenchement est donc $d(\alpha)$.

   Pour obtenir un résultat au centième, on prend une valeur de $\alpha$ plus précise que $4{,}7$. À la calculatrice, $\alpha\approx4{,}6915$, et :

   $$d(4{,}6915)\approx20{,}94$$

   Le chariot parcourt environ 20,94 m dans la zone de freinage avant le déclenchement du dispositif.

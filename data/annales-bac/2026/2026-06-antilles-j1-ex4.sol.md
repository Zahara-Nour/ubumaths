**Partie A**

1. Le nombre $f'(1)$ est le coefficient directeur de la tangente $T$ au point $A$ d'abscisse $1$. Cette droite passe par $A(1\,;\,0)$ et $B(0\,;\,-2)$, donc :

   $$f'(1)=\dfrac{0-(-2)}{1-0}=2.$$
2. Si $f$ était concave sur $\left]\tfrac{1}{2}\,;\,+\infty\right[$, sa courbe serait en dessous de toutes ses tangentes. Or, à droite du point $A$, la courbe $\mathcal{C}$ est au-dessus de la tangente $T$. Donc $f$ **n'est pas concave** sur cet intervalle.
3. Au point $A$, la courbe $\mathcal{C}$ traverse sa tangente $T$ : elle est en dessous avant $A$, au-dessus après. Le point $A$ est donc un point d'inflexion. Comme $f$ est deux fois dérivable, $f''(1)=0$.

**Partie B**

1. Quand $x$ tend vers $\dfrac{1}{2}$ par valeurs supérieures, $2x-1$ tend vers $0$ en restant positif. Or $\ln(X)$ tend vers $-\infty$ quand $X$ tend vers $0$, donc $\ln(2x-1)$ tend vers $-\infty$. Le facteur $x$ tend vers $\dfrac{1}{2}$, qui est positif. Par produit :

   $$\lim\limits_{x\to\frac{1}{2}}f(x)=-\infty.$$

   **Interprétation :** la droite d'équation $x=\dfrac{1}{2}$ est une asymptote verticale à la courbe $\mathcal{C}$.
2. Pour $x>\dfrac{1}{2}$, le facteur $x$ n'est pas nul. On en déduit :

   $$\begin{array}{rcl}x\ln(2x-1)=0&\iff&\ln(2x-1)=0\\
   &\iff&2x-1=1\\
   &\iff&x=1\end{array}$$

   L'équation $f(x)=0$ a une unique solution : $1$.
3.
   1. On dérive chaque terme de $f'$. La fonction $x\mapsto\ln(2x-1)$ est de la forme $\ln(u)$, de dérivée $\dfrac{u'}{u}$. Sa dérivée est :

      $$\dfrac{2}{2x-1}$$

      Le second terme est un quotient. Sa dérivée est :

      $$\dfrac{2(2x-1)-2x\times2}{(2x-1)^2}=\dfrac{-2}{(2x-1)^2}$$

      On ajoute et on réduit au même dénominateur :

      $$f''(x)=\dfrac{2(2x-1)-2}{(2x-1)^2}=\dfrac{4x-4}{(2x-1)^2}$$

      Donc $f''(x)=\dfrac{4(x-1)}{(2x-1)^2}$.
   2. Pour $x>\dfrac{1}{2}$, le dénominateur $(2x-1)^2$ est strictement positif. Donc $f''(x)$ a le signe de $x-1$ : négatif avant $1,$ nul en $1,$ positif après $1$.

      La dérivée seconde s'annule en changeant de signe en $1$, et seulement là. Donc $\mathcal{C}$ admet un unique point d'inflexion, d'abscisse $1$.

      Son ordonnée est $f(1)=1\times\ln(1)=0$ : c'est un point de l'axe des abscisses. D'après la question 2, c'est le seul point commun à $\mathcal{C}$ et à cet axe. Le point d'inflexion est donc bien leur intersection.
4.
   1. Soit $x$ un réel de $[1\,;\,2]$. Alors $2x-1\geqslant1$. La fonction $\ln$ est croissante, donc $\ln(2x-1)\geqslant\ln(1)$, c'est-à-dire $\ln(2x-1)\geqslant0$. Comme $x$ est positif, le produit $f(x)$ est positif.
   2. On utilise l'égalité admise. Sur $[1\,;\,2]$, $\dfrac{2}{2x-1}$ est de la forme $\dfrac{u'}{u}$, avec $u(x)=2x-1$ strictement positif. Une primitive de $x\mapsto\dfrac{x^2}{2x-1}$ est donc la fonction $G$ définie par :

      $$G(x)=\dfrac{x^2}{4}+\dfrac{x}{4}+\dfrac{1}{8}\ln(2x-1)$$

      On calcule ses valeurs aux bornes :

      $$G(2)=1+\dfrac{1}{2}+\dfrac{1}{8}\ln(3)$$

      et $G(1)=\dfrac{1}{4}+\dfrac{1}{4}+0=\dfrac{1}{2}$. L'intégrale est égale à $G(2)-G(1)$, donc :

      $$\int_1^2\dfrac{x^2}{2x-1}\,\mathrm{d}x=1+\dfrac{1}{8}\ln(3).$$
   3. La fonction $f$ est continue et positive sur $[1\,;\,2]$, donc $\mathcal{A}$ est égale à l'intégrale de $f$ entre $1$ et $2$.

      On pose $u(x)=\ln(2x-1)$ et $v'(x)=x$. Alors $u'(x)=\dfrac{2}{2x-1}$ et on choisit $v(x)=\dfrac{x^2}{2}$. Les fonctions $u$ et $v$ sont dérivables, à dérivées continues sur $[1\,;\,2]$. Une intégration par parties donne :

      $$\mathcal{A}=\,\Big[\dfrac{x^2}{2}\ln(2x-1)\Big]_1^2\;-\;\int_1^2\dfrac{x^2}{2x-1}\,\mathrm{d}x$$

      Le crochet vaut $2\ln(3)-\dfrac{1}{2}\ln(1)=2\ln(3)$. Avec la question précédente :

      $$\begin{array}{rcl}\mathcal{A}&=&2\ln(3)-\left(1+\tfrac{1}{8}\ln(3)\right)\\
      &=&\tfrac{15}{8}\ln(3)-1\end{array}$$

      L'aire $\mathcal{A}$ vaut $\dfrac{15}{8}\ln(3)-1$ unité d'aire, soit environ $1{,}06$.

**Partie C**

1. Soit $a$ un réel strictement positif. Pour $x>\dfrac{1}{a}$, on a $(ax-1)^2>0$, et $a>0$. Donc $f_a''(x)$ a le signe de $ax-2$ : négatif avant $\dfrac{2}{a}$, nul en $\dfrac{2}{a}$, positif après.

   De plus, $\dfrac{2}{a}>\dfrac{1}{a}$, donc $\dfrac{2}{a}$ appartient bien à l'intervalle de définition. La dérivée seconde s'annule en changeant de signe en $\dfrac{2}{a}$, et seulement là. Donc $\mathcal{C}_a$ admet un unique point d'inflexion $A_a$, d'abscisse $\dfrac{2}{a}$.
2. On calcule l'ordonnée du point $A_a$ :

   $$f_a\left(\dfrac{2}{a}\right)=\dfrac{2}{a}\ln\left(a\times\dfrac{2}{a}-1\right)=\dfrac{2}{a}\ln(1)=0$$

   Quel que soit le réel $a$ strictement positif, le point $A_a$ a pour ordonnée $0$. Tous ces points sont donc sur l'axe des abscisses : ils sont alignés.

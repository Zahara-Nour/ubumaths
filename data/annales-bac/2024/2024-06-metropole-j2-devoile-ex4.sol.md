**Partie A : étude graphique**

1.
   1. La courbe $\mathcal{C}_f$ passe par le point $N(0\,;\,2)$, donc $f(0)=2$.
   2. $f'(0)$ est le coefficient directeur de la tangente $T$ à $\mathcal{C}_f$ au point d'abscisse $0$. Cette droite passe par les points $N(0\,;\,2)$ et $P(2\,;\,0)$, donc :

      $$f'(0)=\dfrac{0-2}{2-0}=-1.$$
2. La courbe $\mathcal{C}_f$ coupe l'axe des abscisses au point $M(-2\,;\,0)$, donc $f(-2)=0$. On cherche s'il y a d'autres solutions.

   La fonction $f$ est strictement croissante sur $]-\infty\,;\,-1]$, donc elle ne s'annule qu'une fois sur cet intervalle, en $-2$. Entre $-1$ et $0$, la courbe est au-dessus de l'axe des abscisses. Enfin, $f$ est strictement positive sur $[0\,;\,+\infty[$.

   L'équation $f(x)=0$ a donc une seule solution : $-2$.
3. Si $f$ était convexe sur $\mathbb{R}$, sa courbe serait au-dessus de toutes ses tangentes. Or, avant le point $N$, la courbe $\mathcal{C}_f$ est en dessous de la tangente $T$. Par exemple, le point $M(-2\,;\,0)$ de la courbe est en dessous du point de $T$ de même abscisse, dont l'ordonnée est $4$.

   La fonction $f$ **n'est pas convexe sur $\mathbb{R}$**.
4. Une primitive $F$ de $f$ vérifie $F'=f$ : le signe de $f$ donne les variations de $F$.

   D'après la question **2** et le graphique, $f$ est négative sur $]-\infty\,;\,-2]$ et positive sur $[-2\,;\,+\infty[$. Donc $F$ est décroissante sur $]-\infty\,;\,-2]$, puis croissante sur $[-2\,;\,+\infty[$ : sa courbe a son point le plus bas à l'abscisse $-2$.

   Le point le plus bas de la courbe 1 a pour abscisse $0$, et celui de la courbe 3 a pour abscisse $2$ : ces deux courbes ne conviennent pas. **Seule la courbe 2 peut représenter une primitive de $f$.**

**Partie B : recherche d'une expression algébrique**

1. D'après la partie A, $f(0)=2$. Or $f(0)=(a\times0+b)\,\mathrm{e}^0=b$. Donc $b=2$.
2. D'après la partie A, $f(-2)=0$, c'est-à-dire :

   $$(-2a+b)\,\mathrm{e}^{-2\lambda}=0$$

   Une exponentielle n'est jamais nulle, donc $-2a+b=0$. Comme $b=2$, on obtient $-2a+2=0$, donc $a=1$.
3. D'après les questions précédentes, $f(x)=(x+2)\,\mathrm{e}^{\lambda x}$. Il reste à trouver $\lambda$, à l'aide de $f'(0)=-1$.

   On dérive un produit. Pour tout réel $x$ :

   $$f'(x)=\mathrm{e}^{\lambda x}+(x+2)\times\lambda\,\mathrm{e}^{\lambda x}$$

   En particulier, $f'(0)=1+2\lambda$. Donc $1+2\lambda=-1$, d'où $\lambda=-1$. Pour tout réel $x$ :

   $$f(x)=(x+2)\,\mathrm{e}^{-x}.$$

**Partie C : étude algébrique**

1. On a $\lim\limits_{x\to-\infty}(x+2)=-\infty$ et $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$. Par produit :

   $$\lim\limits_{x\to-\infty}f(x)=-\infty.$$
2. **Signe de la dérivée.** Comme $\mathrm{e}^{-x}>0$, $f'(x)$ a le signe de $-x-1$ : positif si $x<-1$, nul si $x=-1$, négatif si $x>-1$.

   **Limite en $+\infty$.** Pour tout réel $x$, $f(x)=x\,\mathrm{e}^{-x}+2\,\mathrm{e}^{-x}$. Par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme, $\lim\limits_{x\to+\infty}f(x)=0$.

   **Maximum.** $f(-1)=(-1+2)\,\mathrm{e}^{1}=\mathrm{e}$.

   ```variation
   variable: x
   domain: -inf, -1, +inf

   sign: f'(x)
     -inf,-1: +
     -1: z
     -1,+inf: -

   variation: f(x)
     -inf: -inf, bottom
     -1: \mathrm{e}, top
     +inf: 0, bottom
   ```
3.
   1. On dérive $f'$, qui est un produit. Pour tout réel $x$ :

      $$\begin{array}{rcl}f''(x)&=&-\mathrm{e}^{-x}-(-x-1)\,\mathrm{e}^{-x}\\
      &=&(-1+x+1)\,\mathrm{e}^{-x}\\
      &=&x\,\mathrm{e}^{-x}\end{array}$$

      Comme $\mathrm{e}^{-x}>0$, $f''(x)$ a le signe de $x$. La fonction $f$ est donc concave sur $]-\infty\,;\,0]$ et convexe sur $[0\,;\,+\infty[$.
   2. La dérivée seconde $f''$ s'annule en changeant de signe en $0$, et seulement en $0$. La courbe $\mathcal{C}_f$ a donc un unique point d'inflexion, d'abscisse $0$. Comme $f(0)=2$, c'est le point $N(0\,;\,2)$.
4.
   1. On pose, pour tout réel $x$ :

      $$u(x)=x+2\quad\text{et}\quad v'(x)=\mathrm{e}^{-x}$$

      Alors $u'(x)=1$ et on peut prendre $v(x)=-\mathrm{e}^{-x}$. Les fonctions $u$ et $v$ sont dérivables, et leurs dérivées sont continues. Par intégration par parties :

      $$I(t)=\left[-(x+2)\,\mathrm{e}^{-x}\right]_{-2}^t+\int_{-2}^t\mathrm{e}^{-x}\,\mathrm{d}x$$

      Le crochet vaut $-(t+2)\,\mathrm{e}^{-t}-0$. L'intégrale vaut :

      $$\left[-\mathrm{e}^{-x}\right]_{-2}^t=-\mathrm{e}^{-t}+\mathrm{e}^2$$

      On additionne :

      $$\begin{array}{rcl}I(t)&=&-(t+2)\,\mathrm{e}^{-t}-\mathrm{e}^{-t}+\mathrm{e}^2\\
      &=&(-t-3)\,\mathrm{e}^{-t}+\mathrm{e}^2.\end{array}$$
   2. Si $x\geqslant-2$, alors $x+2\geqslant0$ et $\mathrm{e}^{-x}>0$, donc $f(x)\geqslant0$. La fonction $f$ est continue et positive sur $[-2\,;\,t]$ : $I(t)$ est l'aire, en unités d'aire, du domaine délimité par $\mathcal{C}_f$, l'axe des abscisses et les droites d'équation $x=-2$ et $x=t$.

      On cherche la limite de $I(t)$ quand $t$ tend vers $+\infty$ :

      $$I(t)=-t\,\mathrm{e}^{-t}-3\,\mathrm{e}^{-t}+\mathrm{e}^2$$

      Par croissances comparées, $\lim\limits_{t\to+\infty}t\,\mathrm{e}^{-t}=0$. De plus, $\lim\limits_{t\to+\infty}\mathrm{e}^{-t}=0$. On en déduit :

      $$\lim\limits_{t\to+\infty}I(t)=\mathrm{e}^2$$

      La surface comprise entre l'axe des abscisses et la courbe $\mathcal{C}_f$, pour $x\geqslant-2$, n'est pas limitée vers la droite. Pourtant son aire est finie : elle est égale à $\mathrm{e}^2$ unités d'aire, soit environ $7{,}39$.

**Partie A**

1. Comme $\ln(\mathrm{e})=1$ :

   $$g(\mathrm{e})=1+\mathrm{e}^2(1-2)=1-\mathrm{e}^2$$

   Or $\mathrm{e}>1$, donc $\mathrm{e}^2>1$ : $g(\mathrm{e})$ est strictement négatif.
2. On a $\lim\limits_{x\to+\infty}\ln(x)=+\infty$, donc $\lim\limits_{x\to+\infty}\left(1-2\ln(x)\right)=-\infty$. De plus, $\lim\limits_{x\to+\infty}x^2=+\infty$. Par produit, $\lim\limits_{x\to+\infty}x^2\left(1-2\ln(x)\right)=-\infty$. En ajoutant $1$ :

   $$\lim\limits_{x\to+\infty}g(x)=-\infty.$$
3.
   1. On dérive le produit $x^2\left(1-2\ln(x)\right)$. Pour tout $x>0$ :

      $$\begin{array}{rcl}g'(x)&=&2x\left(1-2\ln(x)\right)+x^2\times\dfrac{-2}{x}\\
      &=&2x-4x\ln(x)-2x\\
      &=&-4x\ln(x).\end{array}$$
   2. Pour $x>0$, $-4x$ est strictement négatif, donc $g'(x)$ a le signe contraire de $\ln(x)$.

      – Si $0<x<1$, alors $\ln(x)<0$, donc $g'(x)>0.$

      – Si $x>1$, alors $\ln(x)>0$, donc $g'(x)<0.$

      De plus, $g'(1)=0$. La fonction $g$ est donc strictement croissante sur $]0\,;\,1]$ et strictement décroissante sur $[1\,;\,+\infty[$.
   3. La fonction $g$ est dérivable, donc continue, sur $[1\,;\,+\infty[$. Elle y est strictement décroissante. De plus :

      $$g(1)=1+1^2\times(1-0)=2$$

      et $\lim\limits_{x\to+\infty}g(x)=-\infty$. Or $0$ appartient à l'intervalle $]{-}\infty\,;\,2]$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ sur $[1\,;\,+\infty[$.
   4. À la calculatrice, $g(1{,}89)\approx0{,}024$ et $g(1{,}90)\approx-0{,}024$. Donc $g(1{,}89)>g(\alpha)>g(1{,}90)$ et, comme $g$ est strictement décroissante sur $[1\,;\,+\infty[$ :

      $$1{,}89<\alpha<1{,}90.$$
4. La fonction $g$ est strictement décroissante sur $[1\,;\,+\infty[$ et $g(\alpha)=0$. Donc :

   – si $1\leqslant x<\alpha$, alors $g(x)>0$ ;

   – si $x=\alpha$, alors $g(x)=0$ ;

   – si $x>\alpha$, alors $g(x)<0$.

**Partie B**

1. Soit $x$ un réel de $[1\,;\,\alpha]$. Comme $x\geqslant1$, on a $\ln(x)\geqslant0$, donc $\ln(x)+1>0$ et $g''(x)=-4\left(\ln(x)+1\right)<0$. La dérivée seconde de $g$ est négative sur $[1\,;\,\alpha]$ : $g$ est concave sur cet intervalle.
2.
   1. On a $g(1)=2$ et $g(\alpha)=0$, donc $A(1\,;\,2)$ et $B(\alpha\,;\,0)$. Comme $\alpha\neq1$, la droite $(AB)$ a une équation réduite $y=mx+p$. Son coefficient directeur est :

      $$m=\dfrac{0-2}{\alpha-1}=\dfrac{-2}{\alpha-1}$$

      Le point $B$ appartient à la droite, donc $m\alpha+p=0$ et :

      $$p=-m\alpha=\dfrac{2\alpha}{\alpha-1}$$

      L'équation réduite de la droite $(AB)$ est donc :

      $$y=\dfrac{-2}{\alpha-1}x+\dfrac{2\alpha}{\alpha-1}.$$
   2. La fonction $g$ est concave sur $[1\,;\,\alpha]$. Entre deux de ses points, sa courbe est donc au-dessus de la sécante qui les joint. Or $A$ et $B$ sont les points de $\mathcal{C}$ d'abscisses $1$ et $\alpha$ : sur $[1\,;\,\alpha]$, $\mathcal{C}$ est au-dessus de la droite $(AB)$. Pour tout réel $x$ de $[1\,;\,\alpha]$ :

      $$g(x)\geqslant\dfrac{-2}{\alpha-1}x+\dfrac{2\alpha}{\alpha-1}.$$

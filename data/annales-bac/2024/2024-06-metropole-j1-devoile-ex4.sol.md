1.
   1. **Affirmation 1 : fausse.**

      Une droite d'équation $y=b$ est asymptote horizontale à $\mathcal{C}_f$ lorsque $f$ a pour limite $b$ en $-\infty$ ou en $+\infty$. Or, d'après le tableau, $\lim\limits_{x\to-\infty}f(x)=5$ et $\lim\limits_{x\to+\infty}f(x)=1$. Aucune de ces limites n'est égale à $-2$.

      Les asymptotes horizontales de $\mathcal{C}_f$ ont pour équations $y=5$ et $y=1$. La valeur $-2$ correspond à une asymptote verticale, d'équation $x=-2$.
   2. **Affirmation 2 : fausse.**

      D'après le tableau, $\lim\limits_{x\to-\infty}f(x)=5$, donc $\lim\limits_{x\to-\infty}\left(f(x)-5\right)=0$. Il reste à trouver le signe de $f(x)-5$.

      La fonction $f$ est strictement décroissante sur $]-\infty\,;\,-2[$ et a pour limite $5$ en $-\infty$. Donc $f(x)<5$ pour tout $x<-2$, c'est-à-dire $f(x)-5<0$.

      Le dénominateur tend vers $0$ en restant strictement négatif et le numérateur est égal à $2$, positif. Par quotient :

      $$\lim\limits_{x\to-\infty}\dfrac{2}{f(x)-5}=-\infty.$$
2.
   1. **Affirmation 3 : vraie.**

      La fonction $g$ est deux fois dérivable sur $\mathbb{R}$, comme produit de fonctions deux fois dérivables. Pour tout réel $x$ :

      $$g'(x)=\mathrm{e}^{-x}-x\,\mathrm{e}^{-x}=(1-x)\,\mathrm{e}^{-x}$$

      puis :

      $$\begin{array}{rcl}g''(x)&=&-\mathrm{e}^{-x}-(1-x)\,\mathrm{e}^{-x}\\
      &=&(x-2)\,\mathrm{e}^{-x}\end{array}$$

      Comme $\mathrm{e}^{-x}>0$, $g''(x)$ a le signe de $x-2$ : négatif avant $2$, positif après. La dérivée seconde change donc de signe en $2$, et seulement en $2$. La courbe $\mathcal{C}_g$ a un unique point d'inflexion, d'abscisse $2$.

      Son ordonnée est $g(2)=2\,\mathrm{e}^{-2}=\dfrac{2}{\mathrm{e}^2}$ : c'est bien le point $A$.
   2. **Affirmation 4 : vraie.**

      On étudie le signe de la différence. Pour tout réel $x$ :

      $$g(x)-x=x\left(\mathrm{e}^{-x}-1\right)$$

      **Si $x\leqslant0$.** Alors $-x\geqslant0$, donc $\mathrm{e}^{-x}\geqslant1$ : le facteur $\mathrm{e}^{-x}-1$ est positif ou nul. Comme $x\leqslant0$, le produit est négatif ou nul.

      **Si $x\geqslant0$.** Alors $-x\leqslant0$, donc $\mathrm{e}^{-x}\leqslant1$ : le facteur $\mathrm{e}^{-x}-1$ est négatif ou nul. Comme $x\geqslant0$, le produit est encore négatif ou nul.

      Dans les deux cas, $g(x)-x\leqslant0$. On a donc $g(x)\leqslant x$ pour tout réel $x$, et en particulier pour tout $x$ de $]-\infty\,;\,2[$.
3. **Affirmation 5 : fausse.**

   On note $h$ la fonction définie sur $]0\,;\,+\infty[$ par $h(x)=x\ln(x)$. On cherche les solutions de $h(x)=1$.

   **Sur $]0\,;\,1]$.** On a $x>0$ et $\ln(x)\leqslant0$, donc $h(x)\leqslant0$ : l'équation n'a pas de solution dans cet intervalle.

   **Sur $[1\,;\,+\infty[$.** La fonction $h$ est dérivable, et :

   $$h'(x)=\ln(x)+x\times\dfrac{1}{x}=\ln(x)+1$$

   Pour $x\geqslant1$, $\ln(x)\geqslant0$, donc $h'(x)>0$. La fonction $h$ est continue et strictement croissante sur $[1\,;\,+\infty[$. De plus, $h(1)=0$ et, par produit, $\lim\limits_{x\to+\infty}h(x)=+\infty$. Comme $1$ appartient à $[0\,;\,+\infty[$, le corollaire du théorème des valeurs intermédiaires donne une unique solution dans $[1\,;\,+\infty[$.

   L'équation $x\ln(x)=1$ a donc exactement **une** solution sur $]0\,;\,+\infty[$, et non deux.

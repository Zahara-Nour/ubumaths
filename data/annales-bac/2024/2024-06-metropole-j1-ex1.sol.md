1.
   **Affirmation 1 : vraie.**

   Pour tout réel $x$ :

   $$f(x)=5\times\dfrac{x}{\mathrm{e}^{x}}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{x}}{x}=+\infty$, donc $\lim\limits_{x\to+\infty}\dfrac{x}{\mathrm{e}^{x}}=0$. On en déduit :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$

   La droite d'équation $y=0$, c'est-à-dire l'axe des abscisses, est donc une asymptote horizontale à la courbe $C_f$ en $+\infty$.

   **Affirmation 2 : vraie.**

   La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&5\,\mathrm{e}^{-x}+5x\times\left(-\mathrm{e}^{-x}\right)\\
   &=&5\,\mathrm{e}^{-x}-f(x)\end{array}$$

   Donc $f'(x)+f(x)=5\,\mathrm{e}^{-x}$ : la fonction $f$ est bien une solution de $(E)$ sur $\mathbb{R}$.
2.
   **Affirmation 3 : fausse.**

   Les suites $(u_n)$ et $(w_n)$ n'ont pas la même limite : le théorème des gendarmes ne s'applique pas. On cherche un contre-exemple.

   On prend, pour tout entier naturel $n$, $u_n=-1$, $w_n=1$ et $v_n=(-1)^n$. Alors :

   – $u_n\leqslant v_n\leqslant w_n$ pour tout $n$, car $v_n$ vaut $-1$ ou $1$ ;

   – $(u_n)$ converge vers $-1$ et $(w_n)$ converge vers $1$.

   Toutes les hypothèses sont vérifiées. Pourtant, la suite $(v_n)$ prend alternativement les valeurs $1$ et $-1$ : elle ne converge pas.

   **Affirmation 4 : vraie.**

   Soit $n$ un entier naturel.

   La suite $(u_n)$ est croissante, donc $u_0\leqslant u_n$. La suite $(w_n)$ est décroissante, donc $w_n\leqslant w_0$. Comme $u_n\leqslant v_n\leqslant w_n$, on obtient :

   $$u_0\leqslant u_n\leqslant v_n\leqslant w_n\leqslant w_0$$

   Donc $u_0\leqslant v_n\leqslant w_0$ pour tout entier naturel $n$.

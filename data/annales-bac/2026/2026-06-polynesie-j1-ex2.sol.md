1. **Affirmation 1 : fausse.**

   Pour tout réel $x$, $f(x)=x\,\mathrm{e}^{-x}+\mathrm{e}^{-x}$.

   Par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$

   La limite de $f$ en $+\infty$ est $0$, et non $+\infty$.
2. **Affirmation 2 : vraie.**

   La fonction $g$ est deux fois dérivable sur $\mathbb{R}$, comme produit de fonctions qui le sont. Pour tout réel $x$ :

   $$g'(x)=1\times\mathrm{e}^{x}+x\,\mathrm{e}^{x}=(x+1)\,\mathrm{e}^{x}$$

   puis

   $$g''(x)=1\times\mathrm{e}^{x}+(x+1)\,\mathrm{e}^{x}=(x+2)\,\mathrm{e}^{x}$$

   Comme $\mathrm{e}^{x}>0$, $g''(x)$ a le signe de $x+2$. Sur $[-2\,;\,+\infty[$, $x+2\geqslant0$, donc $g''(x)\geqslant0$ : la fonction $g$ est convexe sur cet intervalle.
3. **Affirmation 3 : fausse.**

   On pose $u(x)=x$ et $v'(x)=\sin x$. Alors $u'(x)=1$ et on peut prendre $v(x)=-\cos x$. Les fonctions $u$ et $v$ sont dérivables sur $[0\,;\,\pi]$ et leurs dérivées sont continues. On intègre par parties :

   $$\displaystyle\int_0^{\pi}x\sin x\,\mathrm{d}x=\,\Big[{-}x\cos x\Big]_0^{\pi}\;+\int_0^{\pi}\cos x\,\mathrm{d}x$$

   On calcule séparément les deux termes. Le crochet vaut $-\pi\cos\pi+0=\pi$. L'intégrale restante est :

   $$\displaystyle\int_0^{\pi}\cos x\,\mathrm{d}x=\sin\pi-\sin0=0$$

   Donc :

   $$\displaystyle\int_0^{\pi}x\sin x\,\mathrm{d}x=\pi.$$

   *Remarque :* on pouvait le voir sans calcul. Sur $[0\,;\,\pi]$, $x\sin x\geqslant0$ : l'intégrale est positive et ne peut pas être égale à $-\pi$.
4. **Affirmation 4 : vraie.**

   La fonction $h$ est dérivable sur $\mathbb{R}$ et, pour tout réel $x$ :

   $$h'(x)=-\dfrac{3}{2}\times2\,\mathrm{e}^{2x}=-3\,\mathrm{e}^{2x}$$

   D'autre part :

   $$\begin{array}{rcl}2h(x)-5&=&-3\,\mathrm{e}^{2x}+5-5\\
   &=&-3\,\mathrm{e}^{2x}\end{array}$$

   Donc $h'(x)=2h(x)-5$ pour tout réel $x$ : $h$ est une solution de $(E)$.

   De plus, $h(0)=-\dfrac{3}{2}\mathrm{e}^0+\dfrac{5}{2}=1$. Or l'équation $(E)$ a une unique solution qui vaut $1$ en $0$ : c'est la fonction $h$.
5. **Affirmation 5 : vraie.**

   La variable `f` vaut $1$ au départ. Dans la boucle, `k` prend toutes les valeurs entières de $1$ à $n$, car `range(1, n+1)` s'arrête juste avant $n+1$. À chaque tour, `f` est multipliée par `k`.

   Pour $n=5$, on suit les valeurs de `f` :

   | Valeur de k | Valeur de f |
   | :---: | :---: |
   | 1 | 1 |
   | 2 | 2 |
   | 3 | 6 |
   | 4 | 24 |
   | 5 | 120 |

   La fonction renvoie donc bien $1\times2\times3\times4\times5=120$, c'est-à-dire $5!$.

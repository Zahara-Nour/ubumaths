**Partie A**

1.
   1. La fonction $f$ est dérivable sur $[0\,;\,\pi]$ comme produit de fonctions dérivables. Pour tout réel $x$ de $[0\,;\,\pi]$ :

      $$\begin{array}{rcl}f'(x)&=&\mathrm{e}^{x}\sin(x)+\mathrm{e}^{x}\cos(x)\\
      &=&\mathrm{e}^{x}\left[\sin(x)+\cos(x)\right].\end{array}$$
   2. Soit $x$ un réel de $\left[0\,;\,\dfrac{\pi}{2}\right]$. On a $\sin(x)\geqslant0$ et $\cos(x)\geqslant0$. Ces deux nombres ne sont pas nuls en même temps, car $\cos^2(x)+\sin^2(x)=1$. Donc $\sin(x)+\cos(x)>0$.

      Comme $\mathrm{e}^{x}>0$, on obtient $f'(x)>0$ : $f$ est strictement croissante sur $\left[0\,;\,\dfrac{\pi}{2}\right]$.
2.
   1. La tangente $T$ a pour équation $y=f'(0)\,x+f(0)$. Or $f(0)=\mathrm{e}^{0}\sin(0)=0$ et $f'(0)=\mathrm{e}^{0}\left[\sin(0)+\cos(0)\right]=1$.

      Une équation de $T$ est donc $y=x$.
   2. La fonction $f'$ est un produit de fonctions dérivables. Pour tout réel $x$ de $[0\,;\,\pi]$ :

      $$\begin{array}{rcl}f''(x)&=&\mathrm{e}^{x}\left[\sin(x)+\cos(x)\right]\\
      &&+\,\mathrm{e}^{x}\left[\cos(x)-\sin(x)\right]\\
      &=&2\,\mathrm{e}^{x}\cos(x)\end{array}$$

      Si $x$ appartient à $\left[0\,;\,\dfrac{\pi}{2}\right]$, alors $\cos(x)\geqslant0$, donc $f''(x)\geqslant0$. La fonction $f$ est convexe sur $\left[0\,;\,\dfrac{\pi}{2}\right]$.
   3. La fonction $f$ est convexe sur $\left[0\,;\,\dfrac{\pi}{2}\right]$, donc sa courbe est au-dessus de ses tangentes sur cet intervalle. En particulier, elle est au-dessus de $T$, d'équation $y=x$. Donc, pour tout réel $x$ de $\left[0\,;\,\dfrac{\pi}{2}\right]$ :

      $$\mathrm{e}^{x}\sin(x)\geqslant x.$$
3. Pour tout réel $x$ de $[0\,;\,\pi]$, $f''(x)=2\,\mathrm{e}^{x}\cos(x)$ a le signe de $\cos(x)$ :
   - sur $\left[0\,;\,\dfrac{\pi}{2}\right[$, $\cos(x)>0$ ;
   - sur $\left]\dfrac{\pi}{2}\,;\,\pi\right]$, $\cos(x)<0$.

   La dérivée seconde $f''$ s'annule en $\dfrac{\pi}{2}$ en changeant de signe. Le point de $\mathcal{C}_f$ d'abscisse $\dfrac{\pi}{2}$ est donc un point d'inflexion.

**Partie B**

1. **Première manière.** On pose $u(x)=\mathrm{e}^{x}$ et $v'(x)=\sin(x)$. Alors $u'(x)=\mathrm{e}^{x}$, et on peut prendre $v(x)=-\cos(x)$. Les fonctions $u$ et $v$ sont dérivables, de dérivées continues, sur $\left[0\,;\,\dfrac{\pi}{2}\right]$. Par intégration par parties :

   $$I=\left[-\mathrm{e}^{x}\cos(x)\right]_0^{\frac{\pi}{2}}+\displaystyle\int_0^{\frac{\pi}{2}}\mathrm{e}^{x}\cos(x)\,\mathrm{d}x$$

   Comme $\cos\left(\dfrac{\pi}{2}\right)=0$ et $\mathrm{e}^{0}\cos(0)=1$, le crochet vaut $0-(-1)=1$. Donc :

   $$I=1+J.$$

   **Seconde manière.** On pose $u(x)=\sin(x)$ et $v'(x)=\mathrm{e}^{x}$. Alors $u'(x)=\cos(x)$, et on peut prendre $v(x)=\mathrm{e}^{x}$. Les fonctions $u$ et $v$ sont dérivables, de dérivées continues, donc :

   $$I=\left[\mathrm{e}^{x}\sin(x)\right]_0^{\frac{\pi}{2}}-\displaystyle\int_0^{\frac{\pi}{2}}\mathrm{e}^{x}\cos(x)\,\mathrm{d}x$$

   Comme $\sin\left(\dfrac{\pi}{2}\right)=1$ et $\sin(0)=0$, le crochet vaut $\mathrm{e}^{\frac{\pi}{2}}$. Donc :

   $$I=\mathrm{e}^{\frac{\pi}{2}}-J.$$
2. En ajoutant les deux relations membre à membre, $J$ disparait :

   $$2I=1+\mathrm{e}^{\frac{\pi}{2}}$$

   Donc $I=\dfrac{1+\mathrm{e}^{\frac{\pi}{2}}}{2}$.
3. D'après la question **2. c)** de la partie A, $f(x)\geqslant g(x)$ sur $\left[0\,;\,\dfrac{\pi}{2}\right]$. Les fonctions $f$ et $g$ sont continues, donc l'aire $\mathcal{A}$ du domaine hachuré, en unités d'aire, est l'intégrale de $f-g$. Par linéarité :

   $$\mathcal{A}=\displaystyle\int_0^{\frac{\pi}{2}}f(x)\,\mathrm{d}x-\displaystyle\int_0^{\frac{\pi}{2}}x\,\mathrm{d}x$$

   La première intégrale est $I$. La seconde vaut :

   $$\left[\dfrac{x^2}{2}\right]_0^{\frac{\pi}{2}}=\dfrac{1}{2}\times\dfrac{\pi^2}{4}=\dfrac{\pi^2}{8}$$

   L'aire du domaine hachuré est donc, en unités d'aire :

   $$\mathcal{A}=\dfrac{1+\mathrm{e}^{\frac{\pi}{2}}}{2}-\dfrac{\pi^2}{8}.$$

   *Ordre de grandeur :* $\mathcal{A}\approx1{,}67$ unité d'aire.

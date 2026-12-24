**Partie A**

1. On utilise le lien entre le sens de variation d'une fonction et le signe de sa dérivée.

   **La courbe de $f''$.** Entre les abscisses $3{,}6$ et $4{,}4$, la courbe $\mathcal{C}_1$ descend. La dérivée de la fonction qu'elle représente est donc négative ou nulle entre ces abscisses. Or $\mathcal{C}_2$ et $\mathcal{C}_3$ y sont au-dessus de l'axe des abscisses : aucune des deux ne représente cette dérivée. La courbe $\mathcal{C}_1$ ne représente donc ni $f$, ni $f'$, dont les dérivées sont tracées : elle représente $f''$.

   **La courbe de $f'$.** Juste après l'abscisse $4$, la courbe $\mathcal{C}_1$ est sous l'axe des abscisses : $f''$ y est négative, donc $f'$ y est décroissante. Or, à cet endroit, $\mathcal{C}_2$ monte et $\mathcal{C}_3$ descend. C'est donc $\mathcal{C}_3$ qui représente $f'$.

   **Conclusion.** $\mathcal{C}_2$ représente $f$, $\mathcal{C}_3$ représente $f'$ et $\mathcal{C}_1$ représente $f''$.

   *Vérification :* $\mathcal{C}_3$ est au-dessus de l'axe des abscisses, et $\mathcal{C}_2$ monte toujours.
2. La courbe $\mathcal{C}_2$ représente $f$. Le coefficient directeur de sa tangente au point d'abscisse $4$ est $f'(4)$. On le lit sur la courbe $\mathcal{C}_3$, qui passe par le point $(4\,;\,3)$.

   Le coefficient directeur est environ $3$.
3. En un point d'inflexion, la courbe traverse sa tangente : elle passe de convexe à concave, ou l'inverse. On suit $\mathcal{C}_1$ de gauche à droite.

   – Elle est d'abord convexe, puis concave autour de son sommet : elle change de convexité vers $x=3{,}2$.

   – Elle redevient convexe autour de son point le plus bas : elle change de convexité pour $x=4$ environ.

   – Elle est ensuite de nouveau concave, en remontant vers l'axe des abscisses : elle change de convexité vers $x=4{,}8$.

   La courbe $\mathcal{C}_1$ a donc trois points d'inflexion, d'abscisses $3{,}2$, $4$ et $4{,}8$ environ.

**Partie B**

1. **En $+\infty$.** Comme $k>0$, $\lim\limits_{x\to+\infty}(-kx)=-\infty$, donc $\lim\limits_{x\to+\infty}\mathrm{e}^{-kx}=0$. Le dénominateur tend vers $1$. Par quotient :

   $$\lim\limits_{x\to+\infty}g(x)=4.$$

   **En $-\infty$.** Comme $k>0$, $\lim\limits_{x\to-\infty}(-kx)=+\infty$, donc $\lim\limits_{x\to-\infty}\mathrm{e}^{-kx}=+\infty$. Le dénominateur tend vers $+\infty$. Par quotient :

   $$\lim\limits_{x\to-\infty}g(x)=0.$$
2. Pour tout réel $x$, $1+\mathrm{e}^{-kx}>0$. La fonction $g$ est donc dérivable sur $\mathbb{R}$. Elle s'écrit $g=\dfrac{4}{u}$ avec $u(x)=1+\mathrm{e}^{-kx}$ et $u'(x)=-k\,\mathrm{e}^{-kx}$. Comme $g'=-\dfrac{4u'}{u^2}$ :

   $$g'(x)=\dfrac{4k\,\mathrm{e}^{-kx}}{\left(1+\mathrm{e}^{-kx}\right)^2}$$

   Pour $x=0$, $\mathrm{e}^{0}=1$, donc :

   $$g'(0)=\dfrac{4k}{(1+1)^2}=\dfrac{4k}{4}=k.$$
3. D'après le logiciel, pour tout réel $x$ :

   $$g''(x)=-4\,\mathrm{e}^{kx}\left(\mathrm{e}^{kx}-1\right)\dfrac{k^2}{\left(\mathrm{e}^{kx}+1\right)^3}$$

   Les nombres $4\,\mathrm{e}^{kx}$, $k^2$ et $\left(\mathrm{e}^{kx}+1\right)^3$ sont strictement positifs. Donc $g''(x)$ a le signe de $-\left(\mathrm{e}^{kx}-1\right)$, c'est-à-dire de $1-\mathrm{e}^{kx}$.

   Comme $k>0$ et que la fonction exponentielle est strictement croissante :

   – si $x<0$, alors $kx<0$, donc $\mathrm{e}^{kx}<1$ et $g''(x)>0$ ;

   – si $x=0$, alors $\mathrm{e}^{kx}=1$ et $g''(0)=0$ ;

   – si $x>0$, alors $kx>0$, donc $\mathrm{e}^{kx}>1$ et $g''(x)<0$.

   La dérivée seconde s'annule en $0$ en changeant de signe. La courbe de $g$ admet donc un point d'inflexion au point d'abscisse $0$.

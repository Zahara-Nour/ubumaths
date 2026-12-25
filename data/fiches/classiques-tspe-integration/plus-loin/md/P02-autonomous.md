On sait multiplier les entiers de $1$ à $3$, ou de $1$ à $4$. Mais que mettre entre les deux ? Au XVIIIe siècle, Leonhard Euler répond avec une intégrale : elle redonne la factorielle des entiers, et garde un sens pour les autres nombres. Elle permet même de calculer le volume d'une boule dans un espace de dimension $20$.

**La factorielle.** Pour tout entier $n\geqslant1$, on note $n!$ (« factorielle $n$ ») le produit $1\times2\times\ldots\times n$. On pose $0!=1$. Par exemple, $3!=6$ et $4!=24$. Pour tout entier $n\geqslant0$ :

$$(n+1)!=(n+1)\times n!$$

**L'intégrale jusqu'à $+\infty$.** Soit $f$ une fonction continue sur $[0\,;+\infty[$. Si $\displaystyle\int_0^a f(t)\,\mathrm{d}t$ a une limite finie quand $a$ tend vers $+\infty$, on dit que l'intégrale de $f$ jusqu'à $+\infty$ **existe**, et on note cette limite :

$$\int_0^{+\infty} f(t)\,\mathrm{d}t=\lim\limits_{a \to +\infty} \int_0^a f(t)\,\mathrm{d}t$$

**Puissances d'exposant réel.** Soit $x$ un réel, $x>0$. On pose $t^x=\mathrm{e}^{x\ln(t)}$ pour $t>0$, et $0^x=0$. Si $x$ est entier, c'est la puissance habituelle. On admet que $t\mapsto t^x$ est continue sur $[0\,;+\infty[$, et que $t\mapsto t^{x+1}$ y est dérivable, de dérivée $t\mapsto(x+1)t^x$.

**Fonction croissante et majorée.** On admet qu'une fonction croissante et majorée sur $[0\,;+\infty[$ a une limite finie en $+\infty$.

1. **La factorielle.** Démontrer que, pour tout entier $n\geqslant0$, l'intégrale suivante existe et qu'elle est égale à $n!$. On convient que $t^0=1$.

   $$F(n)=\int_0^{+\infty} t^n\mathrm{e}^{-t}\,\mathrm{d}t$$

2. **Entre les entiers.** Pour tout réel $x>0$, on pose $F(x)=\displaystyle\int_0^{+\infty} t^x\mathrm{e}^{-t}\,\mathrm{d}t$. À l'aide d'un entier $n\geqslant x$ et de l'inégalité $t^x\leqslant1+t^n$, que l'on justifiera, démontrer que cette intégrale existe. Démontrer que $F(x+1)=(x+1)F(x)$. On admet que $F\left(\dfrac{1}{2}\right)=\dfrac{\sqrt{\pi}}{2}$ : calculer $F\left(\dfrac{3}{2}\right)$ et $F\left(\dfrac{5}{2}\right)$.

   Le nombre $F(x)$ se note aussi $\Gamma(x+1)$ : $\Gamma$ (« gamma ») est la **fonction Gamma d'Euler**.
3. **Des boules en toute dimension.** Dans un espace de dimension $n$, un point est repéré par $n$ coordonnées. La **boule de rayon $1$** est l'ensemble des points dont la somme des carrés des coordonnées est inférieure ou égale à $1$ : un disque si $n=2$, une boule ordinaire si $n=3$. On note $V(n)$ son volume (son aire si $n=2$). On admet que, pour tout entier $n\geqslant1$ :

   $$V(n)=\dfrac{\pi^{\frac{n}{2}}}{F\left(\dfrac{n}{2}\right)}$$

   Retrouver $V(2)$ et $V(3)$, puis calculer $V(4)$, $V(5)$ et $V(6)$. Exprimer $\dfrac{V(n+2)}{V(n)}$ en fonction de $n$, puis déterminer la limite de $V(n)$ quand $n$ tend vers $+\infty$.

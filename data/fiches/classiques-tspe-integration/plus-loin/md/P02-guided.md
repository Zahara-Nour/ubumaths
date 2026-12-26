On sait multiplier les entiers de $1$ à $3$, ou de $1$ à $4$. Mais que mettre entre les deux ? Au XVIIIe siècle, Leonhard Euler répond avec une intégrale : elle redonne la factorielle des entiers, et garde un sens pour les autres nombres. Elle permet même de calculer le volume d'une boule dans un espace de dimension $20$.

**La factorielle.** Pour tout entier $n\geqslant1$, on note $n!$ (« factorielle $n$ ») le produit $1\times2\times\ldots\times n$. On pose $0!=1$. Par exemple, $3!=6$ et $4!=24$. Pour tout entier $n\geqslant0$ :

$$(n+1)!=(n+1)\times n!$$

**L'intégrale jusqu'à $+\infty$.** Soit $f$ une fonction continue sur $[0\,;+\infty[$. Si $\displaystyle\int_0^a f(t)\,\mathrm{d}t$ a une limite finie quand $a$ tend vers $+\infty$, on dit que l'intégrale de $f$ jusqu'à $+\infty$ **existe**, et on note cette limite :

$$\int_0^{+\infty} f(t)\,\mathrm{d}t=\lim\limits_{a \to +\infty} \int_0^a f(t)\,\mathrm{d}t$$

1. **Une relation.** Pour tout entier $n\geqslant0$ et tout réel $a\geqslant0$, on pose :

   $$I_n(a)=\int_0^a t^n\mathrm{e}^{-t}\,\mathrm{d}t$$

   Pour $n=0$, on convient que $t^0=1$.
   a. Calculer $I_0(a)$, puis sa limite quand $a$ tend vers $+\infty$.
   b. À l'aide d'une intégration par parties, démontrer que :

      $$I_{n+1}(a)=-a^{n+1}\mathrm{e}^{-a}+(n+1)I_n(a)$$

2. **La factorielle.** On note $F(n)$ l'intégrale jusqu'à $+\infty$ de la fonction $t\mapsto t^n\mathrm{e}^{-t}$. Démontrer par récurrence que, pour tout entier $n\geqslant0$, cette intégrale existe et que :

   $$F(n)=\int_0^{+\infty} t^n\mathrm{e}^{-t}\,\mathrm{d}t=n!$$

3. **Entre les entiers.** On remplace l'entier $n$ par un réel $x>0$.

   **Puissances d'exposant réel.** Soit $x$ un réel, $x>0$. On pose $t^x=\mathrm{e}^{x\ln(t)}$ pour $t>0$, et $0^x=0$. Si $x$ est entier, c'est la puissance habituelle. On admet que $t\mapsto t^x$ est continue sur $[0\,;+\infty[$, et que $t\mapsto t^{x+1}$ y est dérivable, de dérivée $t\mapsto(x+1)t^x$.

   **Fonction croissante et majorée.** On admet qu'une fonction croissante et majorée sur $[0\,;+\infty[$ a une limite finie en $+\infty$.

   On pose $F(x)=\displaystyle\int_0^{+\infty} t^x\mathrm{e}^{-t}\,\mathrm{d}t$. Il faut montrer que cette intégrale existe. Soit $n$ un entier tel que $n\geqslant x$.
   a. En distinguant $t\leqslant1$ et $t>1$, démontrer que $0\leqslant t^x\leqslant1+t^n$ pour tout $t\geqslant0$.
   b. Justifier que $I_0(a)\leqslant1$ et $I_n(a)\leqslant n!$ pour tout $a\geqslant0$. En déduire que :

      $$\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t\leqslant1+n!$$

   c. Démontrer que la fonction $a\mapsto\displaystyle\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t$ est croissante sur $[0\,;+\infty[$. Conclure.
4. **La même relation.** Soit $x$ un réel, $x>0$.
   a. À l'aide de la question 3) a), écrite avec $x+1$ à la place de $x$, démontrer que $a^{x+1}\mathrm{e}^{-a}$ tend vers $0$ quand $a$ tend vers $+\infty$.
   b. Démontrer que $F(x+1)=(x+1)F(x)$.
   c. On admet que $F\left(\dfrac{1}{2}\right)=\dfrac{\sqrt{\pi}}{2}$. Calculer $F\left(\dfrac{3}{2}\right)$ et $F\left(\dfrac{5}{2}\right)$. Vérifier que $F\left(\dfrac{5}{2}\right)$ est compris entre $2!$ et $3!$.

   Le nombre $F(x)$ se note aussi $\Gamma(x+1)$ : $\Gamma$ (« gamma ») est la **fonction Gamma d'Euler**.
5. **Des boules en toute dimension.** Dans un espace de dimension $n$, un point est repéré par $n$ coordonnées. La **boule de rayon $1$** est l'ensemble des points dont la somme des carrés des coordonnées est inférieure ou égale à $1$ : un disque si $n=2$, une boule ordinaire si $n=3$. On note $V(n)$ son volume (son aire si $n=2$). On admet que, pour tout entier $n\geqslant1$ :

   $$V(n)=\dfrac{\pi^{\frac{n}{2}}}{F\left(\dfrac{n}{2}\right)}$$

   a. Retrouver l'aire du disque et le volume de la boule ordinaire. Calculer $V(4)$, $V(5)$ et $V(6)$.
   b. Démontrer que, pour tout entier $n\geqslant1$ :

      $$\dfrac{V(n+2)}{V(n)}=\dfrac{2\pi}{n+2}$$

      À partir de quel entier $n$ ce quotient est-il inférieur à $1$ ?
   c. Calculer $V(20)$. En comparant les nombres $V(5)$, $V(7)$, $V(9)$, … à une suite géométrique, puis les nombres $V(6)$, $V(8)$, $V(10)$, …, démontrer que $V(n)$ tend vers $0$. Est-ce surprenant ?

La fraction $\dfrac{22}{7}$ est une valeur approchée célèbre de $\pi$. Est-elle trop grande ou trop petite ? Une calculatrice répond, mais n'explique rien. On va le démontrer sans connaître aucune décimale de $\pi$, avec une intégrale qui fait apparaître $\dfrac{22}{7}-\pi$.

**La fonction $A$.** La fonction $x\mapsto\dfrac{1}{1+x^2}$ est continue sur $\mathbb{R}$, donc elle a des primitives sur $\mathbb{R}$. On note $A$ celle qui s'annule en $0$ :

$$A(0)=0 \text{ et } A'(x)=\dfrac{1}{1+x^2}$$

On n'a pas d'autre formule pour $A$, et on n'en a pas besoin. (Dans le supérieur, on l'appelle « arc tangente ».)

**Une intégrale strictement positive.** On admet que, si une fonction continue sur $[a\,;b]$, avec $a<b$, est positive et n'est pas la fonction nulle, alors son intégrale de $a$ à $b$ est strictement positive.

1. **Le nombre $\pi$ entre en scène.** Pour tout $t$ de $\left[0\,;\dfrac{\pi}{4}\right]$, on pose $q(t)=\dfrac{\sin(t)}{\cos(t)}$. En dérivant $t\mapsto A(q(t))$, démontrer que $A(1)=\dfrac{\pi}{4}$. En déduire que :

   $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=\pi$$

2. **Trop grand ou trop petit ?** On pose :

   $$J=\int_0^1 \dfrac{x^4(1-x)^4}{1+x^2}\,\mathrm{d}x$$

   Démontrer que, pour tout réel $x$ :

   $$\begin{align*} & x^4(1-x)^4 \\ &= (1+x^2)(x^6-4x^5+5x^4-4x^2+4)-4 \end{align*}$$

   En déduire que $J=\dfrac{22}{7}-\pi$, puis comparer $\pi$ et $\dfrac{22}{7}$.
3. **De combien ?** Calculer $\displaystyle\int_0^1 x^4(1-x)^4\,\mathrm{d}x$. En encadrant $\dfrac{1}{1+x^2}$ sur $[0\,;1]$, démontrer que $3.1412<\pi<3.1421$.

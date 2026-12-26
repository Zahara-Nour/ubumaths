La fraction $\dfrac{22}{7}$ est une valeur approchée célèbre de $\pi$. Est-elle trop grande ou trop petite ? Une calculatrice répond, mais n'explique rien. On va le démontrer sans connaître aucune décimale de $\pi$, avec une intégrale qui fait apparaître $\dfrac{22}{7}-\pi$.

**La fonction $A$.** La fonction $x\mapsto\dfrac{1}{1+x^2}$ est continue sur $\mathbb{R}$, donc elle a des primitives sur $\mathbb{R}$. On note $A$ celle qui s'annule en $0$ :

$$A(0)=0 \text{ et } A'(x)=\dfrac{1}{1+x^2}$$

On n'a pas d'autre formule pour $A$, et on n'en a pas besoin. (Dans le supérieur, on l'appelle « arc tangente ».)

**Une intégrale strictement positive.** On admet que, si une fonction continue sur $[a\,;b]$, avec $a<b$, est positive et n'est pas la fonction nulle, alors son intégrale de $a$ à $b$ est strictement positive.

1. **Le nombre $\pi$ entre en scène.** Pour tout $t$ de $\left[0\,;\dfrac{\pi}{4}\right]$, on pose $q(t)=\dfrac{\sin(t)}{\cos(t)}$.
   a. Justifier que $q$ est dérivable sur $\left[0\,;\dfrac{\pi}{4}\right]$, puis démontrer que $q'(t)=1+q(t)^2$.
   b. On pose $g(t)=A(q(t))$. Démontrer que $g'(t)=1$. En déduire que $A(q(t))=t$ pour tout $t$ de $\left[0\,;\dfrac{\pi}{4}\right]$.
   c. Calculer $q\left(\dfrac{\pi}{4}\right)$. En déduire que $A(1)=\dfrac{\pi}{4}$, puis que :

      $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=\pi$$

2. **Une identité.** Démontrer que, pour tout réel $x$ :

   $$\begin{align*} & x^4(1-x)^4 \\ &= (1+x^2)(x^6-4x^5+5x^4-4x^2+4)-4 \end{align*}$$

3. **L'intégrale cachée.** On pose :

   $$J=\int_0^1 \dfrac{x^4(1-x)^4}{1+x^2}\,\mathrm{d}x$$

   a. À l'aide des questions 1) et 2), démontrer que $J=\dfrac{22}{7}-\pi$.
   b. Démontrer que $J>0$. Conclure.
4. **De combien ?**
   a. Développer $x^4(1-x)^4$, puis démontrer que $\displaystyle\int_0^1 x^4(1-x)^4\,\mathrm{d}x=\dfrac{1}{630}$.
   b. En encadrant $\dfrac{1}{1+x^2}$ sur $[0\,;1]$, démontrer que $\dfrac{1}{1260}\leqslant J\leqslant\dfrac{1}{630}$.
   c. En déduire que $3.1412<\pi<3.1421$.
5. **Une autre route : la somme de Leibniz.** Pour tout entier $n\geqslant0$, on pose :

   $$L_n=1-\dfrac{1}{3}+\dfrac{1}{5}-\ldots+\dfrac{(-1)^n}{2n+1}$$

   a. À l'aide d'une somme de termes d'une suite géométrique de raison $-x^2$, démontrer que, pour tout réel $x$ :

      $$\begin{align*} \dfrac{1}{1+x^2} &= 1-x^2+x^4-\ldots+(-1)^nx^{2n} \\ & +\dfrac{(-1)^{n+1}x^{2n+2}}{1+x^2} \end{align*}$$

   b. En intégrant de $0$ à $1$, démontrer que :

      $$\left|\dfrac{\pi}{4}-L_n\right|\leqslant\dfrac{1}{2n+3}$$

      En déduire la limite de $L_n$ quand $n$ tend vers $+\infty$.
   c. À partir de quel entier $n$ cette majoration garantit-elle que $4L_n$ est une valeur approchée de $\pi$ à $0.001$ près ? Comparer avec la question 4).
6. **Avec l'exposant $8$.** On donne, sans les démontrer :

   $$\begin{align*} \int_0^1 \dfrac{x^8(1-x)^8}{1+x^2}\,\mathrm{d}x &= 4\pi-\dfrac{188684}{15015} \\ \int_0^1 x^8(1-x)^8\,\mathrm{d}x &= \dfrac{1}{218790} \end{align*}$$

   En reprenant la méthode de la question 4), démontrer que $3.141592<\pi<3.141593$.

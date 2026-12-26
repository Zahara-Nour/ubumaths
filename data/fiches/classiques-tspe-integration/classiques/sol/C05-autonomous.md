Sur chaque intervalle $[k\,;k+1]$, l'aire sous la courbe est comprise entre celles de deux rectangles. On ajoute ensuite ces encadrements.

1. Soit ~k~ un entier, $k\geqslant1$. La fonction $x\mapsto\dfrac{1}{x}$ est continue et décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{k+1}\leqslant\dfrac{1}{x}\leqslant\dfrac{1}{k}$ pour tout ~x~ de $[k\,;k+1]$. On intègre de ~k~ à $k+1$, sur un intervalle de longueur ~1~ :

   $$\dfrac{1}{k+1}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant\dfrac{1}{k}$$

   **Minoration.** On ajoute les inégalités de droite pour ~k~ de ~1~ à ~n~. D'après la relation de Chasles, la somme des intégrales est $\displaystyle\int_1^{n+1}\dfrac{1}{x}\,\mathrm{d}x=\ln(n+1)$. Donc $\ln(n+1)\leqslant H_n$.

   **Majoration.** Pour $n\geqslant2$, on ajoute les inégalités de gauche pour ~k~ de ~1~ à $n-1$ : $H_n-1\leqslant\displaystyle\int_1^n\dfrac{1}{x}\,\mathrm{d}x=\ln(n)$. Pour ~n=1~, $H_1=1=1+\ln(1)$.

   **Donc $\ln(n+1)\leqslant H_n\leqslant1+\ln(n)$ pour tout $n\geqslant1$.**

   Comme $\ln(n+1)$ tend vers $+\infty$, **$H_n$ tend vers $+\infty$**, par comparaison. Pour $n\geqslant2$, $\ln(n)>0$ et $H_n\geqslant\ln(n+1)\geqslant\ln(n)$. On divise par $\ln(n)$ :

   $$1\leqslant\dfrac{H_n}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$$

   D'après le théorème des gendarmes, **$\dfrac{H_n}{\ln(n)}$ tend vers ~1~**.

   Pour $n=10^6$, $\ln(n+1)\approx13.816$ et $1+\ln(n)\approx14.816$. **Donc $13.8\leqslant H_n\leqslant14.9$** : la somme d'un million de termes reste inférieure à ~15~.

2. Les termes de $T_n$ sont les $\dfrac{1}{k}$, pour ~k~ de $n+1$ à $2n$. On ajoute les inégalités de droite pour ces valeurs de ~k~, puis celles de gauche pour ~k~ de ~n~ à $2n-1$ :

   $$\displaystyle\int_{n+1}^{2n+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant T_n\leqslant\displaystyle\int_n^{2n}\dfrac{1}{x}\,\mathrm{d}x$$

   L'intégrale de gauche vaut $\ln(2n+1)-\ln(n+1)$, et celle de droite $\ln(2n)-\ln(n)=\ln(2)$. Donc :

   $$\ln\left(\dfrac{2n+1}{n+1}\right)\leqslant T_n\leqslant\ln(2)$$

   Or $\dfrac{2n+1}{n+1}=2-\dfrac{1}{n+1}$ tend vers ~2~, et la fonction $\ln$ est continue en ~2~. D'après le théorème des gendarmes, **$T_n$ tend vers $\ln(2)$**.

3. Dans $A_n$, les fractions de dénominateur pair sont retranchées. On part de $H_{2n}$, où elles sont ajoutées, et on les retranche deux fois :

   $$\begin{align*} A_n &= H_{2n}-2\left(\dfrac{1}{2}+\dfrac{1}{4}+\ldots+\dfrac{1}{2n}\right) \\ &= H_{2n}-\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{n}\right) \\ &= H_{2n}-H_n \end{align*}$$

   Quand on retranche de $H_{2n}$ ses ~n~ premiers termes, il reste les termes de $\dfrac{1}{n+1}$ à $\dfrac{1}{2n}$ : **$A_n=T_n$**. D'après la question 2), **$A_n$ tend vers $\ln(2)$**. En changeant un signe sur deux, une somme qui tend vers $+\infty$ devient une somme de limite finie, environ ~0.693~.

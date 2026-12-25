Une somme de Riemann est une aire de rectangles, proche de l'aire sous la courbe : sa limite est une intégrale, que l'on calcule avec une primitive.

1. **Sur un intervalle.** Soit $k$ un entier compris entre $1$ et $n$. La fonction $f$ est croissante, donc, pour tout $x$ de $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$ :

   $$f\left(\dfrac{k-1}{n}\right)\leqslant f(x)\leqslant f\left(\dfrac{k}{n}\right)$$

   Les bornes sont dans l'ordre croissant et les fonctions sont continues : on intègre sur cet intervalle, de longueur $\dfrac{1}{n}$. À gauche et à droite, on intègre une constante :

   $$\dfrac{1}{n}f\left(\dfrac{k-1}{n}\right)\leqslant\int_{\frac{k-1}{n}}^{\frac{k}{n}} f(x)\,\mathrm{d}x\leqslant\dfrac{1}{n}f\left(\dfrac{k}{n}\right)$$

   **On additionne** ces encadrements pour $k=1$, $k=2$, …, $k=n$. Au milieu, la relation de Chasles donne $\displaystyle\int_0^1 f(x)\,\mathrm{d}x$. À droite, on obtient $R(n)$. À gauche, il y a $f(0)$ en plus et $f(1)$ en moins : on obtient $R(n)-\dfrac{f(1)-f(0)}{n}$. Ainsi :

   $$R(n)-\dfrac{f(1)-f(0)}{n}\leqslant\int_0^1 f(x)\,\mathrm{d}x\leqslant R(n)$$

   Ces deux inégalités donnent **l'encadrement demandé**.

   **La limite.** Le nombre $f(1)-f(0)$ ne dépend pas de $n$, donc $\dfrac{f(1)-f(0)}{n}$ tend vers $0$. D'après le théorème des gendarmes :

   $$\lim\limits_{n \to +\infty} R(n)=\int_0^1 f(x)\,\mathrm{d}x$$

2. **Une primitive.** Pour tout $x$ de $]0\,;1]$, la dérivée de $x\sqrt{x}$ est :

   $$\sqrt{x}+x\times\dfrac{1}{2\sqrt{x}}=\sqrt{x}+\dfrac{\sqrt{x}}{2}=\dfrac{3}{2}\sqrt{x}$$

   La fonction $x\mapsto\dfrac{2}{3}x\sqrt{x}$ est donc une primitive de la fonction racine carrée (on admet que c'est encore vrai en $0$), et :

   $$\int_0^1 \sqrt{x}\,\mathrm{d}x=\left[\dfrac{2}{3}x\sqrt{x}\right]_0^1=\dfrac{2}{3}$$

   **La limite.** On a $\dfrac{\sqrt{k}}{\sqrt{n}}=\sqrt{\dfrac{k}{n}}$ pour chaque entier $k$ de $1$ à $n$, donc :

   $$\dfrac{S(n)}{n\sqrt{n}}=\dfrac{1}{n}\left(\sqrt{\dfrac{1}{n}}+\ldots+\sqrt{\dfrac{n}{n}}\right)$$

   C'est la somme de Riemann de la fonction racine carrée, continue et croissante sur $[0\,;1]$. D'après la question 1), **$\dfrac{S(n)}{n\sqrt{n}}$ tend vers $\dfrac{2}{3}$**.

   **Pour $n=100$.** Ici $f(1)-f(0)=1$ et $n\sqrt{n}=1000$. La question 1) donne :

   $$0\leqslant\dfrac{S(100)}{1000}-\dfrac{2}{3}\leqslant\dfrac{1}{100}$$

   Donc $\dfrac{2000}{3}\leqslant S(100)\leqslant\dfrac{2000}{3}+10$, et **$666.6\leqslant S(100)\leqslant676.7$**. La calculatrice donne $S(100)\approx671.46$.

3. **Le logarithme.** Tous les facteurs sont strictement positifs, et le logarithme d'un produit est la somme des logarithmes :

   $$\begin{align*} & \ln(P(n)) \\ &= \dfrac{1}{n}\left(\ln\left(1+\dfrac{1}{n}\right)+\ldots+\ln\left(1+\dfrac{n}{n}\right)\right) \end{align*}$$

   C'est la somme de Riemann de la fonction $x\mapsto\ln(1+x)$, continue et croissante sur $[0\,;1]$. D'après la question 1), $\ln(P(n))$ tend vers $\displaystyle\int_0^1 \ln(1+x)\,\mathrm{d}x$.

   **L'intégrale.** Sur $[0\,;1]$, $1+x>0$. La dérivée de $(1+x)\ln(1+x)$ est :

   $$\ln(1+x)+(1+x)\times\dfrac{1}{1+x}=\ln(1+x)+1$$

   La fonction $x\mapsto(1+x)\ln(1+x)-x$ est donc une primitive de $x\mapsto\ln(1+x)$, et :

   $$\begin{align*} & \int_0^1 \ln(1+x)\,\mathrm{d}x \\ &= \left[(1+x)\ln(1+x)-x\right]_0^1 \\ &= 2\ln(2)-1 \end{align*}$$

   **La limite.** La fonction exponentielle est continue, donc $P(n)=\mathrm{e}^{\ln(P(n))}$ tend vers :

   $$\mathrm{e}^{2\ln(2)-1}=\dfrac{\left(\mathrm{e}^{\ln(2)}\right)^2}{\mathrm{e}}=\dfrac{4}{\mathrm{e}}$$

   **$P(n)$ tend vers $\dfrac{4}{\mathrm{e}}\approx1.4715$.**

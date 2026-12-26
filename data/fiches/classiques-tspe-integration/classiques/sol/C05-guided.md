Sur chaque intervalle $[k\,;k+1]$, l'aire sous la courbe est comprise entre celles de deux rectangles. On ajoute ensuite ces encadrements.

1.
   a. La fonction $x\mapsto\dfrac{1}{x}$ est continue et décroissante sur $]0\,;+\infty[$. Pour tout ~x~ de $[k\,;k+1]$, on a donc $\dfrac{1}{k+1}\leqslant\dfrac{1}{x}\leqslant\dfrac{1}{k}$. On intègre ces inégalités de ~k~ à $k+1$. L'intervalle a pour longueur ~1~, donc les intégrales des deux constantes sont $\dfrac{1}{k+1}$ et $\dfrac{1}{k}$. **C'est l'encadrement demandé.**
   b. **Minoration.** On ajoute les inégalités de droite, pour ~k~ de ~1~ à ~n~. D'après la relation de Chasles, la somme des intégrales est l'intégrale de ~1~ à $n+1$ :

      $$\displaystyle\int_1^{n+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant1+\dfrac{1}{2}+\ldots+\dfrac{1}{n}$$

      **Donc $\ln(n+1)\leqslant H_n$.**

      **Majoration.** Pour $n\geqslant2$, on ajoute les inégalités de gauche, pour ~k~ de ~1~ à $n-1$ :

      $$\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}\leqslant\displaystyle\int_1^n\dfrac{1}{x}\,\mathrm{d}x$$

      C'est $H_n-1\leqslant\ln(n)$, **donc $H_n\leqslant1+\ln(n)$**. Pour ~n=1~, on a $H_1=1$ et $1+\ln(1)=1$ : l'inégalité reste vraie.

2.
   a. Comme $\ln(n+1)$ tend vers $+\infty$ et que $H_n\geqslant\ln(n+1)$, **$H_n$ tend vers $+\infty$**, par comparaison.

      Pour $n\geqslant2$, $\ln(n)>0$ et $H_n\geqslant\ln(n+1)\geqslant\ln(n)$. On divise l'encadrement par $\ln(n)$ :

      $$1\leqslant\dfrac{H_n}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$$

      Or $\dfrac{1}{\ln(n)}$ tend vers ~0~. D'après le théorème des gendarmes, **$\dfrac{H_n}{\ln(n)}$ tend vers ~1~** : $H_n$ grandit comme le logarithme, donc très lentement.
   b. On calcule $\ln(10^6+1)\approx13.816$ et $1+\ln(10^6)\approx14.816$. On arrondit la première borne par défaut et la seconde par excès : **pour $n=10^6$, $13.8\leqslant H_n\leqslant14.9$**.
   c. L'encadrement garantit $H_n\geqslant20$ dès que $\ln(n+1)\geqslant20$. La fonction exponentielle étant strictement croissante, c'est équivalent à $n\geqslant\mathrm{e}^{20}-1\approx485\,165\,194.4$. **C'est donc garanti à partir de $n=485\,165\,195$.**

      Si $n<\mathrm{e}^{19}$, alors $\ln(n)<19$, donc $H_n\leqslant1+\ln(n)<20$. **Tant que $n<\mathrm{e}^{19}$, soit environ $1.78\times10^8$, $H_n$ est strictement inférieur à ~20~.**

3.
   a. La fonction $x\mapsto\dfrac{1}{\sqrt{x}}$ est continue et décroissante sur $]0\,;+\infty[$, donc la même méthode s'applique :

      $$\dfrac{1}{\sqrt{k+1}}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{\sqrt{x}}\,\mathrm{d}x\leqslant\dfrac{1}{\sqrt{k}}$$

      Une primitive de $\dfrac{1}{\sqrt{x}}$ est $2\sqrt{x}$. On ajoute les inégalités de droite pour ~k~ de ~1~ à ~n~ : $2\sqrt{n+1}-2\leqslant R_n$. Pour $n\geqslant2$, on ajoute celles de gauche pour ~k~ de ~1~ à $n-1$ : $R_n-1\leqslant2\sqrt{n}-2$. Pour ~n=1~, $R_1=1=2\sqrt{1}-1$. **Donc $2\sqrt{n+1}-2\leqslant R_n\leqslant2\sqrt{n}-1$.**

      Pour $n=10^6$, $2\sqrt{n}-1=1\,999$ et $2\sqrt{n+1}-2>2\sqrt{n}-2=1\,998$. **La somme $R_n$ est comprise entre $1\,998$ et $1\,999$.**
   b. La fonction $x\mapsto\dfrac{1}{x^2}$ est continue et décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{(k+1)^2}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{x^2}\,\mathrm{d}x$. Pour $n\geqslant2$, on ajoute ces inégalités pour ~k~ de ~1~ à $n-1$ :

      $$U_n-1\leqslant\displaystyle\int_1^n\dfrac{1}{x^2}\,\mathrm{d}x=\left[-\dfrac{1}{x}\right]_1^n=1-\dfrac{1}{n}$$

      **Donc $U_n\leqslant2-\dfrac{1}{n}$.** C'est aussi vrai pour ~n=1~, car $U_1=1$.

      De plus, $U_{n+1}-U_n=\dfrac{1}{(n+1)^2}>0$ : la suite $(U_n)$ est croissante. Elle est majorée par ~2~. **Une suite croissante et majorée converge : $(U_n)$ converge.**

4. Les termes de $T_n$ sont les $\dfrac{1}{k}$, pour ~k~ de $n+1$ à $2n$.

   **Minoration.** On ajoute les inégalités de droite de la question 1) a), pour ~k~ de $n+1$ à $2n$ :

   $$\displaystyle\int_{n+1}^{2n+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant T_n$$

   Cette intégrale vaut $\ln(2n+1)-\ln(n+1)=\ln\left(\dfrac{2n+1}{n+1}\right)$.

   **Majoration.** On ajoute les inégalités de gauche, pour ~k~ de ~n~ à $2n-1$ :

   $$T_n\leqslant\displaystyle\int_n^{2n}\dfrac{1}{x}\,\mathrm{d}x=\ln(2n)-\ln(n)=\ln(2)$$

   **Donc $\ln\left(\dfrac{2n+1}{n+1}\right)\leqslant T_n\leqslant\ln(2)$.**

   Or $\dfrac{2n+1}{n+1}=2-\dfrac{1}{n+1}$ tend vers ~2~, et la fonction $\ln$ est continue en ~2~ : la borne de gauche tend vers $\ln(2)$. D'après le théorème des gendarmes, **$T_n$ tend vers $\ln(2)$**.

5.
   a. Dans $A_n$, les fractions de dénominateur pair sont retranchées. On part de $H_{2n}$, où elles sont ajoutées, et on les retranche deux fois :

      $$\begin{align*} A_n &= H_{2n}-2\left(\dfrac{1}{2}+\dfrac{1}{4}+\ldots+\dfrac{1}{2n}\right) \\ &= H_{2n}-\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{n}\right) \end{align*}$$

      **Donc $A_n=H_{2n}-H_n$.** Quand on retranche de $H_{2n}$ ses ~n~ premiers termes, il reste les termes de $\dfrac{1}{n+1}$ à $\dfrac{1}{2n}$. **Donc $A_n=T_n$, et d'après la question 4), $A_n$ tend vers $\ln(2)$.**
   b. Au rang ~k~, on ajoute $\dfrac{1}{2k-1}$ et on retranche $\dfrac{1}{2k}$ :

      ```python
      def alternee(n):
          A = 0
          for k in range(1, n + 1):
              A = A + 1/(2*k - 1) - 1/(2*k)
          return A
      ```

      **On obtient $A_{1000}\approx0.69290$, et $\ln(2)\approx0.69315$** : l'écart est inférieur à ~0.0003~, et $A_n$ est bien inférieur à $\ln(2)$.

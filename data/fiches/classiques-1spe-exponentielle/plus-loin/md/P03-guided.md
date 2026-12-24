Comment calculer beaucoup de décimales du nombre $\mathrm{e}$ avec seulement des additions et des divisions ?

**Factorielle.** Pour un entier ~n>=1~, le nombre ~n!~ (lire « factorielle ~n~ ») est le produit de tous les entiers de ~1~ à ~n~. Par convention, $0!=1$. *Exemple.* $4!=1\times2\times3\times4=24$. Pour passer à la factorielle suivante, on multiplie par l'entier suivant : $(n+1)!=(n+1)\times n!$.

On pose, pour tout entier naturel ~n~ et tout réel ~x~ :

$$\begin{align*} S_n &= 1+\dfrac{1}{1!}+\dfrac{1}{2!}+\ldots+\dfrac{1}{n!} \\ P_n(x) &= 1+x+\dfrac{x^2}{2!}+\ldots+\dfrac{x^n}{n!} \end{align*}$$

Ainsi $S_0=1$, $P_0(x)=1$, $P_1(x)=1+x$ et $S_n=P_n(1)$.

**Démontrer de proche en proche.** Pour démontrer qu'une propriété est vraie pour tous les entiers naturels ~n~, on procède en deux étapes : on vérifie qu'elle est vraie pour ~n=0~ ; puis on démontre que, si elle est vraie pour un entier, elle est vraie pour l'entier suivant. Elle passe alors de ~0~ à ~1~, de ~1~ à ~2~, et ainsi de suite.

*Exemple.* Démontrons que ~2^n>n~. Pour ~n=0~ : ~2^0=1>0~. Si ~2^n>n~ pour un certain ~n~, alors ~2^n>=n+1~ car ce sont des entiers, donc $2^{n+1}=2^n+2^n\geqslant(n+1)+1>n+1$ : c'est vrai pour l'entier suivant. Donc ~2^n>n~ pour tout ~n~.

1. Premiers calculs.
   a. Calculer ~5!~, puis $S_4$ et $S_5$ sous forme de fractions irréductibles.
   b. Écrire $P_4(x)$, le dériver et vérifier que $P_4'(x)=P_3(x)$.
   c. Justifier que $\dfrac{n}{n!}=\dfrac{1}{(n-1)!}$ pour tout entier ~n>=1~. En déduire que $P_n'(x)=P_{n-1}(x)$.
2. Une minoration. On veut démontrer que, pour tout ~x>=0~ et tout entier naturel ~n~ :

   $$\mathrm{e}^x\geqslant P_n(x)$$

   a. Vérifier l'inégalité pour ~n=0~.
   b. Soit ~n>=1~. On suppose que $\mathrm{e}^x\geqslant P_{n-1}(x)$ pour tout ~x>=0~. Étudier les variations de $D_n(x)=\mathrm{e}^x-P_n(x)$ sur $[0\,;+\infty[$, calculer $D_n(0)$ et en déduire que $\mathrm{e}^x\geqslant P_n(x)$. Conclure.
3. Une majoration. On admet que $2<\mathrm{e}<3$. On veut démontrer que, pour tout ~x~ de $[0\,;1]$ et tout entier naturel ~n~ :

   $$\mathrm{e}^x\leqslant P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$$

   a. Que dit l'inégalité pour ~n=0~ ? La démontrer en étudiant les variations de $g(x)=\mathrm{e}^x-1-3x$ sur $[0\,;1]$.
   b. On note $Q_n(x)$ le membre de droite. Démontrer que $Q_n'(x)=Q_{n-1}(x)$ pour ~n>=1~. En déduire la majoration, de proche en proche.
4. Des décimales de $\mathrm{e}$.
   a. En prenant ~x=1~, démontrer que, pour tout entier naturel ~n~ :

      $$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

   b. Trouver le plus petit entier ~n~ pour lequel cet encadrement garantit que $S_n$ approche $\mathrm{e}$ à moins de ~10^{-6}~.
   c. La fonction Python `somme(n)` doit renvoyer $S_n$. La variable `t` contient l'inverse de la factorielle de `k`. Compléter les pointillés, puis exécuter `somme(10)`.

      ```python
      def somme(n):
          s = 1
          t = 1
          for k in range(1, n + 1):
              t = ............
              s = ............
          return s
      ```

   d. On approche aussi $\mathrm{e}$ par $\left(1+\dfrac{1}{n}\right)^n$. Pour ~n=10^6~, calculer l'écart avec $\mathrm{e}$ à la calculatrice ou en Python. Comparer les deux méthodes.

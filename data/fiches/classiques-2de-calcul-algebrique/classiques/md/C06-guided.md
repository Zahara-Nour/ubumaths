Pour tout entier $n\geqslant1$, on additionne ~n~ fractions :

$$S_n=\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\ldots+\dfrac{1}{n(n+1)}$$

Par exemple, $S_1=\dfrac{1}{1\times2}$ et $S_2=\dfrac{1}{1\times2}+\dfrac{1}{2\times3}$. Mettre cent fractions au même dénominateur serait très long. En changeant leur écriture, la somme se simplifie presque toute seule.

1. Les premières valeurs.
   a. Calculer $S_1$, $S_2$, $S_3$ et $S_4$. Donner des fractions irréductibles.
   b. Quelle formule peut-on conjecturer pour $S_n$ ?
2. La bonne écriture. Soit ~k~ un entier, $k\geqslant1$.
   a. Montrer que $\dfrac{1}{k}-\dfrac{1}{k+1}=\dfrac{1}{k(k+1)}$.
   b. Écrire $S_4$ comme une somme de quatre différences, puis la simplifier.
   c. Démontrer la formule de la question 1) b) pour tout entier $n\geqslant1$. En déduire $S_{99}$.
3. Près de ~1~.
   a. Montrer que $S_n<1$ pour tout entier $n\geqslant1$.
   b. Calculer $S_{999}$. Quel est le plus petit entier ~n~ tel que $S_n>0.999$ ?
   c. La fonction `somme(n)` doit renvoyer $S_n$. La compléter, puis comparer `somme(99)` au résultat de la question 2) c).

      ```python
      def somme(n):
          s = 0
          for k in range(1, n + 1):
              s = s + ......
          return s
      ```

4. La même idée, avec d'autres fractions.
   a. Montrer que, pour tout entier $k\geqslant1$ :

      $$\dfrac{1}{2k-1}-\dfrac{1}{2k+1}=\dfrac{2}{(2k-1)(2k+1)}$$

   b. En déduire la somme $\dfrac{1}{1\times3}+\dfrac{1}{3\times5}+\ldots+\dfrac{1}{99\times101}$.
   c. En 1672, Huygens propose au jeune Leibniz d'additionner les inverses des nombres triangulaires ~1~, ~3~, ~6~, ~10~… Le nombre triangulaire numéro ~k~ est $\dfrac{k(k+1)}{2}$. Exprimer la somme des ~n~ premiers inverses à l'aide de $S_n$. Montrer qu'elle est toujours inférieure à ~2~.
5. Avec des racines carrées. Soit ~k~ un entier, $k\geqslant1$.
   a. Développer $(\sqrt{k+1}-\sqrt{k})(\sqrt{k+1}+\sqrt{k})$. En déduire que $\dfrac{1}{\sqrt{k}+\sqrt{k+1}}=\sqrt{k+1}-\sqrt{k}$.
   b. Calculer la somme $\dfrac{1}{\sqrt{1}+\sqrt{2}}+\dfrac{1}{\sqrt{2}+\sqrt{3}}+\ldots+\dfrac{1}{\sqrt{99}+\sqrt{100}}$.
6. Majorer sans calculer. On pose $T=1+\dfrac{1}{2^2}+\dfrac{1}{3^2}+\ldots+\dfrac{1}{100^2}$.
   a. Soit ~k~ un entier, $k\geqslant2$. Montrer que $\dfrac{1}{k^2}<\dfrac{1}{(k-1)k}$.
   b. En déduire que $T<1+S_{99}$, puis que $T<2$.

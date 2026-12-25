On montre que les deux suites se rapprochent, l'une en descendant, l'autre en montant, puis on mesure l'écart qui les sépare.

1.
   a. $a_1=\dfrac{2+1}{2}=\dfrac{3}{2}$ et $b_1=\sqrt{2\times1}=\sqrt{2}$. Ensuite :

      $$\begin{align*} a_2 &= \dfrac{1.5+\sqrt{2}}{2}\approx1.4571 \\ b_2 &= \sqrt{1.5\times\sqrt{2}}\approx1.4565 \end{align*}$$

   b. Pour tout entier naturel ~n~, on note $P(n)$ la propriété : « ~a_n~ et ~b_n~ existent et sont strictement positifs ».

      **Initialisation.** ~a_0=2~ et ~b_0=1~ sont strictement positifs : $P(0)$ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que $P(n)$ est vraie. La somme ~a_n+b_n~ est strictement positive, donc ~a_{n+1}>0~. Le produit $a_n\times b_n$ est strictement positif, donc sa racine carrée existe et ~b_{n+1}>0~. Ainsi $P(n+1)$ est vraie.

      **Conclusion.** Par récurrence, pour tout entier naturel ~n~, **~a_n~ et ~b_n~ existent et sont strictement positifs**.

2.
   a. Les nombres ~a_n~ et ~b_n~ sont positifs, donc $\sqrt{a_n\times b_n}=\sqrt{a_n}\times\sqrt{b_n}$. On développe :

      $$\begin{align*} \left(\sqrt{a_n}-\sqrt{b_n}\right)^2 &= a_n-2\sqrt{a_n}\times\sqrt{b_n}+b_n \\ &= a_n+b_n-2\sqrt{a_n\times b_n} \end{align*}$$

      On divise par ~2~ :

      $$\begin{align*} \dfrac{\left(\sqrt{a_n}-\sqrt{b_n}\right)^2}{2} &= \dfrac{a_n+b_n}{2}-\sqrt{a_n\times b_n} \\ &= a_{n+1}-b_{n+1} \end{align*}$$

   b. Un carré est positif, donc $a_{n+1}-b_{n+1}\geqslant0$ pour tout entier naturel ~n~. Donc $a_n\geqslant b_n$ pour tout entier ~n>=1~. C'est encore vrai pour ~n=0~, car $2\geqslant1$. Ainsi, **$a_n\geqslant b_n$ pour tout entier naturel ~n~**.

   c. Soit ~n~ un entier naturel. Pour la suite ~(a_n)~ :

      $$a_{n+1}-a_n=\dfrac{a_n+b_n}{2}-a_n=\dfrac{b_n-a_n}{2}$$

      Comme $b_n\leqslant a_n$, cette différence est négative ou nulle : **la suite ~(a_n)~ est décroissante**.

      Pour la suite ~(b_n)~ : comme $a_n\geqslant b_n>0$, on a $a_n\times b_n\geqslant b_n^2$. La fonction racine carrée est croissante, donc $\sqrt{a_n\times b_n}\geqslant\sqrt{b_n^2}$, c'est-à-dire $b_{n+1}\geqslant b_n$ : **la suite ~(b_n)~ est croissante**.

3.
   a. La suite ~(b_n)~ est croissante, donc $b_n\geqslant b_0=1$. La suite ~(a_n)~ est décroissante, donc $a_n\leqslant a_0=2$. Avec la question 2) b), **$1\leqslant b_n\leqslant a_n\leqslant2$**.
   b. La suite ~(a_n)~ est décroissante et minorée par ~1~ : elle converge. La suite ~(b_n)~ est croissante et majorée par ~2~ : elle converge.
   c. La suite de terme général ~a_{n+1}~ a la même limite $\ell$ que ~(a_n)~. D'après les opérations sur les limites, $\dfrac{a_n+b_n}{2}$ tend vers $\dfrac{\ell+m}{2}$. Une suite n'a qu'une limite, donc :

      $$\ell=\dfrac{\ell+m}{2}$$

      On multiplie par ~2~ : $2\ell=\ell+m$. Donc **$\ell=m$**.

4.
   a. On reconnaît une identité remarquable :

      $$\left(\sqrt{a_n}-\sqrt{b_n}\right)\left(\sqrt{a_n}+\sqrt{b_n}\right)=a_n-b_n$$

      D'après la question 3) a), $a_n\geqslant1$ et $b_n\geqslant1$. La fonction racine carrée est croissante, donc $\sqrt{a_n}\geqslant1$ et $\sqrt{b_n}\geqslant1$. On additionne : $\sqrt{a_n}+\sqrt{b_n}\geqslant2$.

   b. La somme $\sqrt{a_n}+\sqrt{b_n}$ n'est pas nulle, donc $\sqrt{a_n}-\sqrt{b_n}=\dfrac{e_n}{\sqrt{a_n}+\sqrt{b_n}}$. On remplace dans l'égalité de la question 2) a) :

      $$e_{n+1}=\dfrac{e_n^2}{2\left(\sqrt{a_n}+\sqrt{b_n}\right)^2}$$

      Or $\left(\sqrt{a_n}+\sqrt{b_n}\right)^2\geqslant4$, donc le dénominateur est supérieur ou égal à ~8~. Comme $e_n^2\geqslant0$, on obtient **$e_{n+1}\leqslant\dfrac{e_n^2}{8}$**.

   c. On a ~e_0=2-1=1~. Tous les nombres ~e_n~ sont positifs ou nuls, donc majorer ~e_n~ permet de majorer son carré.

      $$\begin{align*} e_1 &\leqslant \dfrac{1}{8} \\ e_2 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{8}\right)^2=\dfrac{1}{512} \\ e_3 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{512}\right)^2=\dfrac{1}{2097152} \\ e_4 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{2097152}\right)^2 \end{align*}$$

      Comme $2097152=2^{21}$, la dernière ligne donne $e_4\leqslant\dfrac{1}{2^{45}}$. Or $\dfrac{1}{2^{45}}\approx2.8\times10^{-14}$, donc **$e_4<3\times10^{-14}$**. De même, $e_3<5\times10^{-7}$. Le nombre de décimales exactes garanties double à peu près à chaque étape.

5.
   a. La suite ~(b_n)~ est croissante et converge vers $\ell$. Soit ~n~ un entier naturel. Pour tout entier ~p>=n~, $b_n\leqslant b_p$. On fait tendre ~p~ vers $+\infty$ : $b_n\leqslant\ell$. De même, ~(a_n)~ est décroissante, donc $a_p\leqslant a_n$ pour tout entier ~p>=n~, et à la limite $\ell\leqslant a_n$. Ainsi **$b_n\leqslant\ell\leqslant a_n$**.
   b. À chaque étape, les deux nouvelles valeurs se calculent avec les deux anciennes. En Python, l'affectation double `a, b = ..., ...` calcule les deux membres de droite avant de modifier `a` et `b`.

      ```python
      from math import sqrt

      a = 2
      b = 1
      for n in range(1, 5):
          a, b = (a+b) / 2, sqrt(a*b)
          print(n, a, b)
      ```

      Pour ~n=3~, on lit $a_3\approx1.45679105$ et $b_3\approx1.45679101$. Pour ~n=4~, les deux nombres affichés ont les mêmes dix premières décimales. D'après les questions 4) c) et 5) a), l'écart entre ~a_4~ et $\ell$ est inférieur à $3\times10^{-14}$. Donc :

      $$\ell\approx1.4567910310$$

      On sait calculer cette limite aussi précisément qu'on veut, mais aucune formule n'utilisant que les quatre opérations et des racines carrées ne la donne exactement.

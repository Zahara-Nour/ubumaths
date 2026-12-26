On montre que les deux suites se rapprochent, l'une en descendant, l'autre en montant, puis on mesure l'écart qui les sépare.

1. Soit ~n~ un entier naturel. Les nombres ~a_n~ et ~b_n~ sont strictement positifs, donc $\sqrt{a_n\times b_n}=\sqrt{a_n}\times\sqrt{b_n}$, et :

   $$\begin{align*} a_{n+1}-b_{n+1} &= \dfrac{a_n+b_n-2\sqrt{a_n}\times\sqrt{b_n}}{2} \\ &= \dfrac{\left(\sqrt{a_n}-\sqrt{b_n}\right)^2}{2} \end{align*}$$

   Un carré est positif, donc $a_{n+1}\geqslant b_{n+1}$ pour tout entier naturel ~n~. De plus, ~a_0=2~ et ~b_0=1~, donc $a_0\geqslant b_0$. Ainsi, **$a_n\geqslant b_n$ pour tout entier naturel ~n~**.

   On en déduit :

   $$a_{n+1}-a_n=\dfrac{b_n-a_n}{2}\leqslant0$$

   Donc **la suite ~(a_n)~ est décroissante**.

   Comme $a_n\geqslant b_n>0$, on a $a_n\times b_n\geqslant b_n^2$. La fonction racine carrée est croissante, donc $b_{n+1}\geqslant\sqrt{b_n^2}=b_n$ : **la suite ~(b_n)~ est croissante**.

2. Pour tout entier naturel ~n~, $b_n\geqslant b_0=1$ et $a_n\leqslant a_0=2$, donc $1\leqslant b_n\leqslant a_n\leqslant2$.

   La suite ~(a_n)~ est décroissante et minorée par ~1~ : elle converge vers un réel $\ell$. La suite ~(b_n)~ est croissante et majorée par ~2~ : elle converge vers un réel ~m~.

   La suite de terme général ~a_{n+1}~ tend aussi vers $\ell$. Or $\dfrac{a_n+b_n}{2}$ tend vers $\dfrac{\ell+m}{2}$. Une suite n'a qu'une limite, donc $\ell=\dfrac{\ell+m}{2}$, d'où $2\ell=\ell+m$ et $\ell=m$. **Les deux suites ont la même limite.**

3. Soit ~n~ un entier naturel. D'après une identité remarquable :

   $$\left(\sqrt{a_n}-\sqrt{b_n}\right)\left(\sqrt{a_n}+\sqrt{b_n}\right)=a_n-b_n$$

   La somme $\sqrt{a_n}+\sqrt{b_n}$ n'est pas nulle. On remplace dans l'égalité de la question 1) :

   $$a_{n+1}-b_{n+1}=\dfrac{(a_n-b_n)^2}{2\left(\sqrt{a_n}+\sqrt{b_n}\right)^2}$$

   Or $a_n\geqslant1$ et $b_n\geqslant1$, donc $\sqrt{a_n}+\sqrt{b_n}\geqslant2$ et $2\left(\sqrt{a_n}+\sqrt{b_n}\right)^2\geqslant8$. Comme $(a_n-b_n)^2\geqslant0$, on obtient :

   $$a_{n+1}-b_{n+1}\leqslant\dfrac{(a_n-b_n)^2}{8}$$

4. On note ~e_n=a_n-b_n~. Alors $e_n\geqslant0$, ~e_0=1~ et $e_{n+1}\leqslant\dfrac{e_n^2}{8}$. Donc :

   $$\begin{align*} e_1 &\leqslant \dfrac{1}{8} \\ e_2 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{8}\right)^2=\dfrac{1}{512} \\ e_3 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{512}\right)^2=\dfrac{1}{2097152} \\ e_4 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{2097152}\right)^2 \end{align*}$$

   La dernière ligne donne $e_4<3\times10^{-14}$.

   De plus, pour tous entiers naturels ~n~ et ~p>=n~, $b_n\leqslant b_p$ et $a_p\leqslant a_n$. En faisant tendre ~p~ vers $+\infty$, on obtient $b_n\leqslant\ell\leqslant a_n$. L'écart entre ~a_n~ et $\ell$ est donc au plus ~e_n~. **L'entier ~n=4~ convient**, car $3\times10^{-14}<10^{-12}$.

   ```python
   from math import sqrt

   a = 2
   b = 1
   for n in range(1, 5):
       a, b = (a+b) / 2, sqrt(a*b)
       print(n, a, b)
   ```

   Les deux nouvelles valeurs se calculent avec les deux anciennes : l'affectation double le permet. On lit, pour ~n=4~ :

   $$\ell\approx1.456791031047$$

   Quatre étapes suffisent. Pourtant, aucune formule n'utilisant que les quatre opérations et des racines carrées ne donne exactement cette limite.

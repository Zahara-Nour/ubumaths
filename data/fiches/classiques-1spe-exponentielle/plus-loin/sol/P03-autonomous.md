On encadre l'exponentielle entre deux polynômes de plus en plus proches. À chaque étape, le signe d'une dérivée est donné par l'inégalité de l'étape précédente.

1. On additionne :

   $$\begin{align*} S_4 &= 1+1+\dfrac{1}{2}+\dfrac{1}{6}+\dfrac{1}{24}=\dfrac{65}{24} \\ S_5 &= \dfrac{65}{24}+\dfrac{1}{120}=\dfrac{326}{120}=\dfrac{163}{60} \end{align*}$$

   Soit ~k~ un entier de ~1~ à ~n~. Comme $k!=k\times(k-1)!$, le terme $\dfrac{x^k}{k!}$ a pour dérivée :

   $$\dfrac{k\,x^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$$

   C'est le terme précédent. Le premier terme, ~1~, a pour dérivée ~0~. Il reste donc les termes de degré ~0~ à ~n-1~ : **$P_n'(x)=P_{n-1}(x)$**.

2. Pour ~n=0~ : si ~x>=0~, $\mathrm{e}^x\geqslant\mathrm{e}^0=1=P_0(x)$, car l'exponentielle est croissante.

   Soit ~n>=1~. On suppose que $\mathrm{e}^x\geqslant P_{n-1}(x)$ pour tout ~x>=0~. On pose $D_n(x)=\mathrm{e}^x-P_n(x)$. Alors $D_n'(x)=\mathrm{e}^x-P_{n-1}(x)\geqslant0$, donc $D_n$ est croissante sur $[0\,;+\infty[$. Comme $D_n(0)=1-1=0$, on a $D_n(x)\geqslant0$ pour ~x>=0~, c'est-à-dire $\mathrm{e}^x\geqslant P_n(x)$.

   L'inégalité est vraie pour ~n=0~ et passe d'un entier au suivant : de proche en proche, **elle est vraie pour tout entier naturel ~n~**.

3. On note $Q_n(x)=P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$.

   Pour ~n=0~, il s'agit de démontrer que $\mathrm{e}^x\leqslant1+3x$ sur $[0\,;1]$. Soit $g(x)=\mathrm{e}^x-1-3x$. Alors $g'(x)=\mathrm{e}^x-3\leqslant\mathrm{e}-3<0$, donc ~g~ est décroissante et ~g(x)<=g(0)=0~ : l'inégalité est vraie.

   Soit ~n>=1~. Le dernier terme de $Q_n(x)$ a pour dérivée $\dfrac{3(n+1)x^n}{(n+1)!}=\dfrac{3x^n}{n!}$, donc :

   $$Q_n'(x)=P_{n-1}(x)+\dfrac{3x^n}{n!}=Q_{n-1}(x)$$

   On suppose que $\mathrm{e}^x\leqslant Q_{n-1}(x)$ pour tout ~x~ de $[0\,;1]$. La fonction $x\mapsto\mathrm{e}^x-Q_n(x)$ a une dérivée négative ou nulle, $\mathrm{e}^x-Q_{n-1}(x)$ : elle est décroissante sur $[0\,;1]$. Elle vaut ~1-1=0~ en ~0~, donc elle est négative ou nulle : $\mathrm{e}^x\leqslant Q_n(x)$.

   De proche en proche, **la majoration est vraie pour tout entier naturel ~n~**.

4. Pour ~x=1~, la majoration donne $\mathrm{e}\leqslant S_n+\dfrac{3}{(n+1)!}$. La minoration, appliquée à l'entier ~n+1~, donne :

   $$\mathrm{e}\geqslant S_{n+1}=S_n+\dfrac{1}{(n+1)!}>S_n$$

   Donc :

   $$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

   Le quotient $\dfrac{3}{(n+1)!}$ diminue quand ~n~ augmente. Il vaut environ $8.3\times10^{-6}$ pour ~n=8~ et $8.3\times10^{-7}$ pour ~n=9~. Le plus petit entier pour lequel la précision ~10^{-6}~ est garantie est donc **~n=9~**.

   Pour passer de l'inverse de $(k-1)!$ à celui de ~k!~, on divise par ~k~ :

   ```python
   def somme(n):
       s = 1
       t = 1
       for k in range(1, n + 1):
           t = t / k
           s = s + t
       return s
   ```

   `somme(10)` renvoie environ ~2.718281801~, alors que $\mathrm{e}\approx2.718281828$ : l'écart est inférieur à ~3*10^{-8}~.

   Pour ~n=10^6~, $\left(1+\dfrac{1}{n}\right)^n\approx2.718280469$ : l'écart avec $\mathrm{e}$ est environ $1.36\times10^{-6}$. Avec un million, la précision ~10^{-6}~ n'est pas encore atteinte. **La somme des inverses de factorielles est bien plus rapide** : neuf divisions et neuf additions suffisent.

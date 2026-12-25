On écrit que la dette est nulle après la dernière mensualité. On prouve que l'équation obtenue a au plus une solution, puis on en calcule une valeur approchée par dichotomie : le même programme sert pour tous les crédits.

1. Chaque mois, la dette est multipliée par ~1+t=q~, puis elle diminue de ~m~. Donc :

   $$\begin{align*} D_1 &= Mq-m \\ D_2 &= q(Mq-m)-m \\ &= Mq^2-mq-m \\ D_3 &= q(Mq^2-mq-m)-m \\ &= Mq^3-mq^2-mq-m \end{align*}$$

   Les calculs continuent de la même façon jusqu'à :

   $$D_n=Mq^n-m(q^{n-1}+\ldots+q+1)$$

   Le nombre ~t~ est le taux mensuel si et seulement si $D_n=0$, c'est-à-dire :

   $$Mq^n=m(q^{n-1}+\ldots+q+1)$$

   Comme $q\neq0$, on obtient une égalité équivalente en divisant par $q^n$. Or $\dfrac{q^{n-1}}{q^n}=\dfrac{1}{q}=v$, $\dfrac{q^{n-2}}{q^n}=v^2$, et ainsi de suite jusqu'à $\dfrac{1}{q^n}=v^n$. Donc :

   $$M=m(v+v^2+\ldots+v^n)$$

   On divise par ~m~, qui n'est pas nul : **~t~ est le taux mensuel si et seulement si $v+v^2+\ldots+v^n=\dfrac{M}{m}$**.

2. Pour tout ~v~ de $[0\,;1]$, on pose $S(v)=v+v^2+\ldots+v^n$. La fonction ~S~ est un polynôme, donc elle est dérivable sur $[0\,;1]$, et :

   $$S'(v)=1+2v+\ldots+nv^{n-1}$$

   Tous les termes sont positifs et le premier vaut ~1~, donc $S'(v)>0$. La fonction ~S~ est continue, car dérivable, et strictement croissante sur $[0\,;1]$. De plus, ~S(0)=0~ et ~S(1)=n~.

   - **Si ~nm>M~**, alors $0<\dfrac{M}{m}<n$ : le nombre $\dfrac{M}{m}$ est strictement compris entre ~S(0)~ et ~S(1)~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, l'équation a **une unique solution dans $]0\,;1[$**.
   - **Si $nm\leqslant M$**, alors $\dfrac{M}{m}\geqslant n$. Pour tout ~v~ de $]0\,;1[$, on a $S(v)<S(1)=n$, donc $S(v)<\dfrac{M}{m}$ : l'équation n'a **aucune solution dans $]0\,;1[$**.

   **L'équation a donc une solution dans $]0\,;1[$ si et seulement si ~nm>M~, et cette solution est alors unique.**

   Un nombre ~v~ de $]0\,;1[$ correspond à un taux $t=\dfrac{1}{v}-1$ strictement positif. Le nombre ~nm~ est le total des versements. **Le crédit a un taux strictement positif exactement quand on rembourse plus que la somme empruntée.**

3. On cherche ~v~ par dichotomie dans $[0\,;1]$. La variable `c` est le milieu de l'intervalle. Si $S(c)<\dfrac{M}{m}$, la solution est à droite de `c`, car ~S~ est strictement croissante. On calcule ensuite $t=\dfrac{1}{v}-1$.

   En ~12~ mois, une dette sur laquelle on ne verse rien est multipliée ~12~ fois par ~q~, donc $T=q^{12}-1=(1+t)^{12}-1$.

   ```python
   def S(v, n):
       somme = 0
       for k in range(1, n+1):
           somme = somme + v**k
       return somme

   def taux(M, n, m):
       a = 0
       b = 1
       while b - a > 10**(-9):
           c = (a + b) / 2
           if S(c, n) < M/m:
               a = c
           else:
               b = c
       t = 1/b - 1
       return t, (1+t)**12 - 1

   print(taux(1200, 6, 220))
   print(taux(1200, 12, 110))
   print(taux(1200, 24, 55))
   ```

   Dans les trois cas, on rembourse ~1320~ €, donc ~nm>M~ et le taux existe. On obtient :

   | Mensualités | $6$ | $12$ | $24$ |
   | --- | --- | --- | --- |
   | Taux mensuel | $2.79\,\%$ | $1.50\,\%$ | $0.78\,\%$ |
   | Taux annuel | $39.2\,\%$ | $19.5\,\%$ | $9.7\,\%$ |

   **Payer « ~10~ % de plus » correspond à des taux annuels très différents : plus le crédit est court, plus le taux est élevé.** La somme payée en plus est la même, mais on dispose de l'argent moins longtemps.

4. L'achat coûte ~400~ € et on verse ~108~ € tout de suite. La somme empruntée est donc ~400-108=292~ €, remboursée en ~3~ mensualités de ~100~ €. L'instruction `taux(292, 3, 100)` donne $t\approx0.01364$ et $T\approx0.17649$.

   **Le taux annuel de ce crédit est d'environ ~17.6~ %**, alors que les frais ne sont que de ~2~ % du prix.

   **Le pourcentage de frais ne permet donc pas de comparer deux crédits.** Avec ~2~ % de frais, le paiement en quatre fois a un taux annuel plus élevé que le crédit en ~24~ mensualités, qui coûte pourtant « ~10~ % de plus ». Il faut comparer les taux annuels, qui tiennent compte de la durée et des remboursements.

On compte les dérangements de proche en proche, puis on compare leur proportion à un nombre fixe : $\dfrac{1}{\mathrm{e}}$.

1.
   a. Un invité seul reprend forcément son chapeau : **$D(1)=0$**. Deux invités doivent échanger leurs chapeaux : **$D(2)=1$**. Pour ~n=3~, on écrit dans l'ordre les chapeaux des invités ~1~, ~2~ et ~3~. Les dérangements sont 231 et 312 : **$D(3)=2$**.
   b. Soit $n\geqslant3$. L'invité ~n~ prend un chapeau ~k~ autre que le sien : il y a ~n-1~ choix pour ~k~. On fixe ~k~.

      **Premier cas : l'invité ~k~ prend le chapeau ~n~.** Les ~n-2~ autres invités se partagent leurs ~n-2~ chapeaux, et aucun ne doit avoir le sien : il y a $D(n-2)$ dérangements.

      **Second cas : l'invité ~k~ ne prend pas le chapeau ~n~.** On laisse de côté l'invité ~n~ et le chapeau ~k~. Il reste ~n-1~ invités et ~n-1~ chapeaux. Chaque invité a exactement un chapeau interdit : le sien pour les invités autres que ~k~, et le chapeau ~n~ pour l'invité ~k~. Si l'on change le numéro ~n~ de ce chapeau en ~k~, on obtient exactement un dérangement de ~n-1~ invités, et chacun est obtenu une seule fois : il y en a $D(n-1)$.

      Les deux cas sont disjoints, donc il y a $D(n-1)+D(n-2)$ dérangements pour chaque ~k~ (principe additif). Ce nombre ne dépend pas de ~k~. D'après le principe multiplicatif :

      $$D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$$

   c. On applique la relation de proche en proche :

      | $n$ | $D(n)$ |
      | --- | --- |
      | $4$ | $3\times(2+1)=9$ |
      | $5$ | $4\times(9+2)=44$ |
      | $6$ | $5\times(44+9)=265$ |
      | $7$ | $6\times(265+44)=1\,854$ |
      | $8$ | $7\times(1\,854+265)=14\,833$ |
      | $9$ | $8\times(14\,833+1\,854)=133\,496$ |
      | $10$ | $9\times(133\,496+14\,833)=1\,334\,961$ |

      **On trouve $D(10)=1\,334\,961$.** Il y a $10!=3\,628\,800$ permutations équiprobables, donc :

      $$p(10)=\dfrac{1\,334\,961}{3\,628\,800}\approx0.3679$$

2. On raisonne par récurrence.

   **Initialisation.** Pour ~n=2~ : $2D(1)+(-1)^2=1=D(2)$. L'égalité est vraie.

   **Hérédité.** Soit $n\geqslant2$ un entier tel que $D(n)=nD(n-1)+(-1)^n$. Alors $nD(n-1)=D(n)-(-1)^n$. On applique la relation de la question 1) b) au rang ~n+1~ :

   $$\begin{align*} D(n+1) &= n\left(D(n)+D(n-1)\right) \\ &= nD(n)+D(n)-(-1)^n \\ &= (n+1)D(n)+(-1)^{n+1} \end{align*}$$

   L'égalité est vraie au rang ~n+1~.

   **Conclusion.** Par récurrence, **l'égalité est vraie pour tout entier $n\geqslant2$**.

   Les $n!$ répartitions sont équiprobables, donc $p(n)=\dfrac{D(n)}{n!}$. On divise l'égalité par $n!=n\times(n-1)!$ :

   $$p(n)=p(n-1)+\dfrac{(-1)^n}{n!}$$

3.
   a. Pour $n\geqslant1$, on intègre par parties : on dérive $x\mapsto x^n$ et on prend pour primitive de $x\mapsto\mathrm{e}^x$ la fonction elle-même. Ces fonctions sont dérivables, de dérivées continues, sur $[0\,;1]$ :

      $$\begin{align*} I(n) &= \left[x^n\mathrm{e}^x\right]_0^1-\int_0^1 nx^{n-1}\mathrm{e}^x\,\mathrm{d}x \\ &= \mathrm{e}-nI(n-1) \end{align*}$$

      On démontre la formule par récurrence.

      **Initialisation.** On a $I(0)=\mathrm{e}-1$, donc $I(1)=\mathrm{e}-(\mathrm{e}-1)=1$. Pour ~n=1~, le membre de droite vaut $\dfrac{1}{\mathrm{e}}-\dfrac{1}{\mathrm{e}}=0=p(1)$. La formule est vraie.

      **Hérédité.** Soit $n\geqslant1$ un entier pour lequel la formule est vraie. On a $I(n+1)=\mathrm{e}-(n+1)I(n)$, donc $I(n)=\dfrac{\mathrm{e}-I(n+1)}{n+1}$. On remplace :

      $$p(n)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n}{(n+1)!}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!}$$

      Or $p(n+1)=p(n)+\dfrac{(-1)^{n+1}}{(n+1)!}$ d'après la question 2). Le deuxième terme disparaît :

      $$p(n+1)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!}$$

      La formule est vraie au rang ~n+1~.

      **Conclusion.** Par récurrence, **la formule est vraie pour tout entier $n\geqslant1$**.
   b. Pour tout ~x~ de $[0\,;1]$, $0\leqslant x^n\mathrm{e}^x\leqslant\mathrm{e}x^n$. L'intégrale conserve l'ordre, donc $0\leqslant I(n)\leqslant\dfrac{\mathrm{e}}{n+1}$. On en déduit :

      $$\left|p(n)-\dfrac{1}{\mathrm{e}}\right|=\dfrac{I(n)}{\mathrm{e}\times n!}\leqslant\dfrac{1}{(n+1)!}$$

      Ce majorant tend vers ~0~. D'après le théorème des gendarmes, **$p(n)$ tend vers $\dfrac{1}{\mathrm{e}}\approx0.3679$**.

      Dès ~10~ invités, l'écart est au plus $\dfrac{1}{11!}$, soit moins de $3\times10^{-8}$. **Avec ~10~ ou $10\,000$ invités, la probabilité est pratiquement la même.**

4. On note ~X~ le nombre d'invités qui ont leur propre chapeau. Pour chaque invité ~i~, on note $X_i$ la variable aléatoire qui vaut ~1~ s'il a son propre chapeau et ~0~ sinon. Alors $X=X_1+X_2+\ldots+X_n$.

   Si l'invité ~i~ a son chapeau, les ~n-1~ autres se partagent les ~n-1~ chapeaux restants sans contrainte : il y a $(n-1)!$ répartitions. Donc :

   $$E(X_i)=P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

   Par linéarité de l'espérance, $E(X)=n\times\dfrac{1}{n}=1$. **En moyenne, un seul invité reprend son propre chapeau, quel que soit le nombre d'invités.**

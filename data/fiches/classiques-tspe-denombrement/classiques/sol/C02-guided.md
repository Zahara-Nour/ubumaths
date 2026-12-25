On compte les dérangements de proche en proche, puis on compare leur proportion à un nombre fixe : $\dfrac{1}{\mathrm{e}}$.

1.
   a. Il y a **$n!$ répartitions**, car ce sont les permutations des ~n~ numéros. Elles sont équiprobables, donc :

      $$p(n)=\dfrac{D(n)}{n!}$$

   b. Un invité seul reprend forcément son chapeau : **$D(1)=0$**. Deux invités doivent échanger leurs chapeaux : **$D(2)=1$**. Pour ~n=3~, on écrit dans l'ordre les chapeaux des invités ~1~, ~2~ et ~3~. Les dérangements sont 231 et 312, donc **$D(3)=2$**.
   c. Les dérangements où l'invité ~1~ prend le chapeau ~2~ sont 2143, 2341 et 2413 : il y en a ~3~. Les trois chapeaux ~2~, ~3~ et ~4~ jouent le même rôle pour l'invité ~1~. Les cas sont disjoints, donc, d'après le principe additif, **$D(4)=3\times3=9$** et $p(4)=\dfrac{9}{24}=0.375$.

2.
   a. L'invité ~n~ prend un chapeau autre que le sien : **il y a ~n-1~ valeurs possibles pour ~k~**.
   b. Les invités ~n~ et ~k~ ont échangé leurs chapeaux. Les ~n-2~ autres invités se partagent leurs ~n-2~ chapeaux, et aucun ne doit avoir le sien : **il y a $D(n-2)$ dérangements**.
   c. On laisse de côté l'invité ~n~ et le chapeau ~k~, qu'il a pris. Il reste ~n-1~ invités, de ~1~ à ~n-1~, et ~n-1~ chapeaux : tous sauf le chapeau ~k~. Chaque invité a exactement un chapeau interdit : le sien pour les invités autres que ~k~, et le chapeau ~n~ pour l'invité ~k~. Si l'on change le numéro ~n~ de ce chapeau en ~k~, on obtient exactement un dérangement de ~n-1~ invités, et chacun est obtenu une seule fois. **Il y en a $D(n-1)$.**
   d. Pour un ~k~ fixé, les cas b) et c) sont disjoints et couvrent tout : d'après le principe additif, il y a $D(n-1)+D(n-2)$ dérangements. Ce nombre ne dépend pas de ~k~, et il y a ~n-1~ choix pour ~k~. D'après le principe multiplicatif :

      $$D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$$

      On calcule **$D(5)=4\times(9+2)=44$** et **$D(6)=5\times(44+9)=265$**.

3.
   a. **Initialisation.** Pour ~n=2~ : $2D(1)+(-1)^2=0+1=1=D(2)$. L'égalité est vraie.

      **Hérédité.** Soit $n\geqslant2$ un entier tel que $D(n)=nD(n-1)+(-1)^n$. Alors $nD(n-1)=D(n)-(-1)^n$. On applique la relation de la question 2) d) au rang ~n+1~, qui est au moins ~3~ :

      $$\begin{align*} D(n+1) &= n\left(D(n)+D(n-1)\right) \\ &= nD(n)+nD(n-1) \\ &= nD(n)+D(n)-(-1)^n \\ &= (n+1)D(n)+(-1)^{n+1} \end{align*}$$

      L'égalité est vraie au rang ~n+1~.

      **Conclusion.** Par récurrence, **$D(n)=nD(n-1)+(-1)^n$ pour tout entier $n\geqslant2$**.
   b. On divise par $n!=n\times(n-1)!$ :

      $$\begin{align*} p(n) &= \dfrac{nD(n-1)}{n\times(n-1)!}+\dfrac{(-1)^n}{n!} \\ &= p(n-1)+\dfrac{(-1)^n}{n!} \end{align*}$$

      On trouve $p(5)=0.375-\dfrac{1}{120}\approx0.3667$ et $p(6)=p(5)+\dfrac{1}{720}\approx0.3681$. **Les probabilités changent de moins en moins** : elles semblent se stabiliser autour de ~0.368~.

4.
   a. On a $I(0)=\displaystyle\int_0^1\mathrm{e}^x\,\mathrm{d}x=\mathrm{e}-1$. Pour $n\geqslant1$, on intègre par parties. On dérive $x\mapsto x^n$, de dérivée $x\mapsto nx^{n-1}$, et on prend pour primitive de $x\mapsto\mathrm{e}^x$ la fonction elle-même. Ces fonctions sont dérivables, de dérivées continues, sur $[0\,;1]$ :

      $$\begin{align*} I(n) &= \left[x^n\mathrm{e}^x\right]_0^1-\int_0^1 nx^{n-1}\mathrm{e}^x\,\mathrm{d}x \\ &= \mathrm{e}-nI(n-1) \end{align*}$$

      En effet, $x^n\mathrm{e}^x$ vaut $\mathrm{e}$ en ~1~ et ~0~ en ~0~, car $n\geqslant1$. Donc **$I(1)=\mathrm{e}-(\mathrm{e}-1)=1$**.
   b. **Initialisation.** Pour ~n=1~ : $\dfrac{1}{\mathrm{e}}-\dfrac{I(1)}{\mathrm{e}\times1!}=\dfrac{1}{\mathrm{e}}-\dfrac{1}{\mathrm{e}}=0=p(1)$. L'égalité est vraie.

      **Hérédité.** Soit $n\geqslant1$ un entier pour lequel l'égalité est vraie. D'après la question 4) a), $I(n+1)=\mathrm{e}-(n+1)I(n)$, donc $I(n)=\dfrac{\mathrm{e}-I(n+1)}{n+1}$. On remplace, avec $(n+1)\times n!=(n+1)!$ :

      $$\begin{align*} p(n) &= \dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n(\mathrm{e}-I(n+1))}{\mathrm{e}\times(n+1)!} \\ &= \dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n}{(n+1)!}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!} \end{align*}$$

      Or $p(n+1)=p(n)+\dfrac{(-1)^{n+1}}{(n+1)!}$ d'après la question 3) b). Le deuxième terme disparaît :

      $$p(n+1)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!}$$

      L'égalité est vraie au rang ~n+1~.

      **Conclusion.** Par récurrence, **l'égalité est vraie pour tout entier $n\geqslant1$**.
   c. Pour tout ~x~ de $[0\,;1]$, $0\leqslant\mathrm{e}^x\leqslant\mathrm{e}$ et $x^n\geqslant0$, donc $0\leqslant x^n\mathrm{e}^x\leqslant\mathrm{e}x^n$. L'intégrale conserve l'ordre :

      $$0\leqslant I(n)\leqslant\mathrm{e}\int_0^1x^n\,\mathrm{d}x=\dfrac{\mathrm{e}}{n+1}$$

      On en déduit la distance entre $p(n)$ et $\dfrac{1}{\mathrm{e}}$ :

      $$\left|p(n)-\dfrac{1}{\mathrm{e}}\right|=\dfrac{I(n)}{\mathrm{e}\times n!}\leqslant\dfrac{1}{(n+1)\times n!}=\dfrac{1}{(n+1)!}$$

      Ce majorant tend vers ~0~. D'après le théorème des gendarmes, **$p(n)$ tend vers $\dfrac{1}{\mathrm{e}}\approx0.3679$**. Dès ~10~ invités, l'écart est au plus $\dfrac{1}{11!}$, soit moins de $3\times10^{-8}$. **Avec ~10~ ou $10\,000$ invités, la probabilité est pratiquement la même**, environ ~0.368~.
   d. On multiplie l'inégalité précédente par $n!$. Comme $n!\times p(n)=D(n)$ :

      $$\left|D(n)-\dfrac{n!}{\mathrm{e}}\right|\leqslant\dfrac{n!}{(n+1)!}=\dfrac{1}{n+1}$$

      Pour $n\geqslant2$, cette distance est au plus $\dfrac{1}{3}$, donc inférieure à $\dfrac{1}{2}$. **L'entier $D(n)$ est donc l'entier le plus proche de $\dfrac{n!}{\mathrm{e}}$.** À la calculatrice, $\dfrac{10!}{\mathrm{e}}\approx1\,334\,960.92$, donc **$D(10)=1\,334\,961$**.

5.
   a. Si l'invité ~i~ a son propre chapeau, les ~n-1~ autres invités se partagent les ~n-1~ autres chapeaux, sans contrainte : il y a $(n-1)!$ répartitions. Elles sont équiprobables :

      $$P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

      Donc $E(X_i)=1\times\dfrac{1}{n}+0\times\left(1-\dfrac{1}{n}\right)=\dfrac{1}{n}$.
   b. Chaque invité qui a son propre chapeau ajoute ~1~ à la somme, les autres ajoutent ~0~ : $X=X_1+X_2+\ldots+X_n$. Par linéarité de l'espérance :

      $$E(X)=n\times\dfrac{1}{n}=1$$

      **En moyenne, un seul invité reprend son propre chapeau, quel que soit le nombre d'invités.**

6. Il y a dérangement si aucun numéro n'est à sa place. On ne peut donc renvoyer `True` qu'après avoir examiné tous les invités.

   ```python
   from random import shuffle

   def derangement(n):
       chapeaux = list(range(n))
       shuffle(chapeaux)
       for i in range(n):
           if chapeaux[i] == i :
               return False
       return True

   def frequence(n, essais):
       total = 0
       for j in range(essais):
           if derangement(n):
               total = total + 1
       return total / essais
   ```

   Le résultat change à chaque exécution. Avec $10\,000$ essais, **la fréquence est le plus souvent comprise entre ~0.36~ et ~0.38~**, ce qui s'accorde avec $\dfrac{1}{\mathrm{e}}\approx0.368$.

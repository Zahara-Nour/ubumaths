On écrit ~X~ comme la somme des variables $X_i$. L'espérance se calcule terme à terme ; la variance demande plus de soin.

1. Si la lettre numéro ~i~ est bien placée, il reste à ranger les ~n-1~ autres : il y a $(n-1)!$ rangements de ce type, sur $n!$ rangements équiprobables. Donc :

   $$E(X_i)=P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

   Or $X=X_1+X_2+\ldots+X_n$. Par linéarité de l'espérance, qui ne demande aucune indépendance :

   $$E(X)=n\times\dfrac{1}{n}=1$$

   **En moyenne, une seule lettre est bien placée, qu'il y en ait ~2~ ou $1\,000$.**

2. Avec trois lettres, il y a six rangements équiprobables. Un seul place bien les trois lettres. Trois en placent bien une seule : on choisit cette lettre et on échange les deux autres. Les deux derniers n'en placent bien aucune. On ne peut pas en placer bien exactement deux, car la troisième le serait aussi.

   | $k$ | $0$ | $1$ | $3$ |
   | --- | --- | --- | --- |
   | $P(X=k)$ | $\dfrac{1}{3}$ | $\dfrac{1}{2}$ | $\dfrac{1}{6}$ |

   On a $E(X)=1$ et $E(X^2)=1\times\dfrac{1}{2}+9\times\dfrac{1}{6}=2$. D'après la formule de König-Huygens, $V(X)=2-1^2=1$.

   Par ailleurs, $X_i$ ne vaut que ~0~ ou ~1~, donc $X_i^2=X_i$ et :

   $$V(X_i)=\dfrac{1}{3}-\left(\dfrac{1}{3}\right)^2=\dfrac{2}{9}$$

   La somme des trois variances vaut $\dfrac{2}{3}$, et non ~1~. Si les variables étaient indépendantes, la variance de leur somme serait la somme de leurs variances. **Donc $X_1$, $X_2$ et $X_3$ ne sont pas indépendantes.**

3. On ne peut pas additionner les variances. On calcule donc $E(X^2)$. Le développement de $(X_1+X_2+\ldots+X_n)^2$ contient les ~n~ carrés $X_i^2$, et les produits $X_i\times X_j$ où $i\neq j$ : il y a ~n~ choix pour ~i~, puis ~n-1~ choix pour ~j~, soit ~n(n-1)~ produits.

   Pour les carrés, $X_i^2=X_i$, donc $E(X_i^2)=\dfrac{1}{n}$.

   Pour $i\neq j$, le produit $X_i\times X_j$ vaut ~1~ si les lettres ~i~ et ~j~ sont toutes les deux bien placées, et ~0~ sinon. Il reste alors ~n-2~ lettres à ranger :

   $$E(X_i\times X_j)=\dfrac{(n-2)!}{n!}=\dfrac{1}{n(n-1)}$$

   Par linéarité de l'espérance :

   $$\begin{align*} E(X^2) &= n\times\dfrac{1}{n}+n(n-1)\times\dfrac{1}{n(n-1)} \\ &= 2 \end{align*}$$

   Donc $V(X)=E(X^2)-E(X)^2=2-1=1$. **La variance vaut ~1~ pour tout $n\geqslant 2$.**

4. ~X~ est positive ou nulle, donc ~X-1~ est supérieur ou égal à ~-1~. Ainsi, $|X-1|\geqslant 4$ équivaut à $X-1\geqslant 4$, c'est-à-dire à $X\geqslant 5$. On applique l'inégalité de Bienaymé-Tchebychev à ~X~, d'espérance ~1~ et de variance ~1~, avec $\delta=4$ :

   $$P(X\geqslant 5)=P(|X-1|\geqslant 4)\leqslant\dfrac{1}{4^2}=\dfrac{1}{16}$$

   **La probabilité qu'au moins cinq lettres soient bien placées est d'au plus $\dfrac{1}{16}=0.0625$.** Même avec $1\,000$ lettres, il est donc rare d'en placer correctement cinq ou plus.

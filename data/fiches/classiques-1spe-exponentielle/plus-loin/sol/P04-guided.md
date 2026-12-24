L'idée : si $\mathrm{e}$ était une fraction, on pourrait fabriquer un entier strictement compris entre ~0~ et ~1~. Or il n'y en a pas.

1.
   a. On additionne, puis on multiplie par $4!=24$ :

      $$\begin{align*} S_4 &= 1+1+\dfrac{1}{2}+\dfrac{1}{6}+\dfrac{1}{24}=\dfrac{65}{24} \\ 4!\times S_4 &= 24\times\dfrac{65}{24}=65 \end{align*}$$

   b. Par exemple, $\dfrac{6!}{4!}=\dfrac{1\times2\times3\times4\times5\times6}{1\times2\times3\times4}=5\times6=30$.

      De même, si ~k<n~, tous les facteurs de ~k!~ se simplifient avec les premiers facteurs de ~n!~. Il reste le produit des entiers de ~k+1~ à ~n~, qui est un **entier**. Si ~k=n~, le quotient vaut ~1~. Pour ~k=0~, il vaut ~n!~, car $0!=1$.

   c. On multiplie chaque terme de $S_n$ par ~n!~ (le premier terme, ~1~, est aussi $\dfrac{1}{0!}$) :

      $$n!\times S_n=\dfrac{n!}{0!}+\dfrac{n!}{1!}+\dfrac{n!}{2!}+\ldots+\dfrac{n!}{n!}$$

      D'après b), chaque terme est un entier. Une somme d'entiers est un entier : **$n!\times S_n$ est un entier**.

2.
   a. Pour ~n=4~, l'encadrement admis s'écrit $0<\mathrm{e}-S_4\leqslant\dfrac{3}{5!}$. On multiplie par ~24~, qui est strictement positif. Comme $24\times S_4=65$ et $\dfrac{24\times3}{120}=\dfrac{3}{5}$ :

      $$0<24\,\mathrm{e}-65\leqslant\dfrac{3}{5}$$

   b. Donc $65<24\,\mathrm{e}\leqslant65.6$. Il n'y a aucun entier strictement compris entre ~65~ et ~66~ : **$24\,\mathrm{e}$ n'est pas un entier**.

   c. Si $\mathrm{e}=\dfrac{p}{6}$ avec ~p~ entier, alors $24\,\mathrm{e}=\dfrac{24p}{6}=4p$ serait un entier, ce qui est impossible d'après b).

      Le même calcul marche pour tout dénominateur ~q~ qui divise ~24~, car $\dfrac{24}{q}$ est alors un entier : on écarte **~1~, ~2~, ~3~, ~4~, ~6~, ~8~, ~12~ et ~24~**.

3.
   a. On a $n!\times\mathrm{e}=\dfrac{n!}{q}\times p$. Comme $1\leqslant q\leqslant n$, l'entier ~q~ est l'un des facteurs du produit $n!=1\times2\times\ldots\times n$. Donc $\dfrac{n!}{q}$ est un entier, et **$n!\times\mathrm{e}$ est un entier**.

   b. On multiplie l'encadrement admis par ~n!~, qui est strictement positif :

      $$0<n!\times\mathrm{e}-n!\times S_n\leqslant\dfrac{3\times n!}{(n+1)!}$$

      Or $(n+1)!=(n+1)\times n!$, donc le membre de droite est égal à $\dfrac{3}{n+1}$. Enfin ~n>=3~, donc ~n+1>=4~ et :

      $$\dfrac{3}{n+1}\leqslant\dfrac{3}{4}<1$$

   c. Le nombre $n!\times\mathrm{e}$ est un entier d'après a), et $n!\times S_n$ est un entier d'après la question 1) c). Leur différence est donc un entier. D'après b), cet entier est strictement compris entre ~0~ et ~1~ : c'est une contradiction, car il n'existe aucun entier strictement entre ~0~ et ~1~.

      La supposition « $\mathrm{e}$ est rationnel » est donc fausse : **le nombre $\mathrm{e}$ est irrationnel**.

4. Dans chaque cas, on suppose que le nombre est rationnel, égal à $\dfrac{p}{q}$, où ~p~ et ~q~ sont des entiers et ~q>=1~.

   **Pour $1+\mathrm{e}$.** Si $1+\mathrm{e}=\dfrac{p}{q}$, alors $\mathrm{e}=\dfrac{p}{q}-1=\dfrac{p-q}{q}$ serait rationnel : contradiction.

   **Pour $\dfrac{\mathrm{e}}{2}$.** Si $\dfrac{\mathrm{e}}{2}=\dfrac{p}{q}$, alors $\mathrm{e}=\dfrac{2p}{q}$ serait rationnel : contradiction.

   **Pour $\dfrac{1}{\mathrm{e}}$.** Si $\dfrac{1}{\mathrm{e}}=\dfrac{p}{q}$, alors ~p~ n'est pas nul, et même ~p>=1~, car $\dfrac{1}{\mathrm{e}}>0$. On aurait $\mathrm{e}=\dfrac{q}{p}$, rationnel : contradiction.

   Donc **$1+\mathrm{e}$, $\dfrac{\mathrm{e}}{2}$ et $\dfrac{1}{\mathrm{e}}$ sont irrationnels**.

5. On obtient :

   $$\dfrac{193}{71}\approx2.71831$$

   $$\mathrm{e}\approx2.71828$$

   L'écart est environ $2.8\times10^{-5}$. Avec quatre décimales, les deux nombres s'affichent ~2.7183~ : une telle calculatrice **ne permet pas** de les distinguer. La question 3), elle, répond sans calcul : $\mathrm{e}$ est irrationnel, donc il n'est égal à **aucune fraction**, ni $\dfrac{193}{71}$ ni une autre, même très proche.

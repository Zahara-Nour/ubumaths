Développer une puissance, c'est choisir une lettre dans chaque facteur : les coefficients comptent ces choix.

1.
   a. On écrit $(a+b)^n=(a+b)\times(a+b)\times\ldots\times(a+b)$, avec ~n~ facteurs. Développer, c'est choisir ~a~ ou ~b~ dans chaque facteur, multiplier les lettres choisies, puis ajouter tous les produits obtenus.

      Un produit est égal à $a^kb^{n-k}$ quand on a choisi ~a~ dans exactement ~k~ facteurs. Choisir ces facteurs, c'est choisir une combinaison de ~k~ facteurs parmi ~n~ : il y a donc $\dbinom{n}{k}$ produits égaux à $a^kb^{n-k}$. L'entier ~k~ prend toutes les valeurs de ~0~ à ~n~. **En regroupant les produits égaux, on obtient la formule du binôme.**
   b. **Initialisation.** Pour ~n=1~, la formule donne $\dbinom{1}{0}b+\dbinom{1}{1}a=b+a$ : elle est vraie.

      **Hérédité.** On suppose la formule vraie pour un entier $n\geqslant1$. On développe $(a+b)^{n+1}=a(a+b)^n+b(a+b)^n$.

      Soit ~k~ un entier de ~1~ à ~n~. Un terme en $a^kb^{n+1-k}$ vient de $a\times a^{k-1}b^{n+1-k}$, avec le coefficient $\dbinom{n}{k-1}$, et de $b\times a^kb^{n-k}$, avec le coefficient $\dbinom{n}{k}$. D'après la relation de Pascal, son coefficient est :

      $$\dbinom{n}{k-1}+\dbinom{n}{k}=\dbinom{n+1}{k}$$

      Les termes extrêmes $a^{n+1}$ et $b^{n+1}$ ont chacun le coefficient ~1~, égal à $\dbinom{n+1}{n+1}$ et à $\dbinom{n+1}{0}$. La formule est vraie au rang ~n+1~.

      **Conclusion.** Par récurrence, **la formule est vraie pour tout entier $n\geqslant1$**.
   c. On prend ~a=x~, ~b=2~ et ~n=5~. Les coefficients sont ~1~, ~5~, ~10~, ~10~, ~5~, ~1~ :

      $$\begin{align*} (x+2)^5 &= x^5+5x^4\times2+10x^3\times2^2 \\ &+10x^2\times2^3+5x\times2^4+2^5 \\ &= x^5+10x^4+40x^3 \\ &+80x^2+80x+32 \end{align*}$$

      Pour $(2x-1)^6$, on prend ~a=2x~, ~b=-1~ et ~n=6~. Le terme en $x^3$ est obtenu pour ~k=3~ :

      $$\dbinom{6}{3}(2x)^3(-1)^3=20\times8x^3\times(-1)=-160x^3$$

      **Le coefficient est ~-160~.**

2.
   a. Le nombre de parties à ~k~ éléments est $\dbinom{n}{k}$. On prend ~a=1~ et ~b=1~ dans la formule du binôme :

      $$\dbinom{n}{0}+\dbinom{n}{1}+\ldots+\dbinom{n}{n}=2^n$$

      **L'ensemble a $2^n$ parties.**
   b. On prend $a=-1$ et ~b=1~. Comme $n\geqslant1$, $(-1+1)^n=0$ :

      $$\dbinom{n}{0}-\dbinom{n}{1}+\dbinom{n}{2}-\ldots+(-1)^n\times\dbinom{n}{n}=0$$

      Les termes où ~k~ est pair sont précédés du signe $+$ : ils comptent les parties dont le nombre d'éléments est pair. Les autres sont précédés du signe $-$. La différence est nulle : **il y a autant de parties de chaque sorte**, c'est-à-dire $2^{n-1}$.
   c. On pose $f(x)=(1+x)^n$. En dérivant la puissance, $f'(x)=n(1+x)^{n-1}$. En développant d'abord, avec ~a=x~ et ~b=1~, puis en dérivant chaque terme :

      $$f'(x)=\dbinom{n}{1}+2\dbinom{n}{2}x+\ldots+n\times\dbinom{n}{n}x^{n-1}$$

      Pour ~x=1~, on obtient :

      $$\dbinom{n}{1}+2\dbinom{n}{2}+\ldots+n\times\dbinom{n}{n}=n\,2^{n-1}$$

      C'est le total des nombres d'éléments de toutes les parties. On divise par leur nombre $2^n$, puisqu'elles sont équiprobables :

      $$\dfrac{n\,2^{n-1}}{2^n}=\dfrac{n}{2}$$

      **En moyenne, une partie contient la moitié des éléments.**

3. On note ~S~ cette somme. Dans $(2+\sqrt{3})^{10}$, le terme numéro ~k~ est $\dbinom{10}{k}(\sqrt{3})^k\,2^{10-k}$. Dans $(2-\sqrt{3})^{10}$, c'est $\dbinom{10}{k}(-\sqrt{3})^k\,2^{10-k}$.

   Si ~k~ est impair, ces deux termes sont opposés et se compensent. Si ~k~ est pair, ils sont égaux, et $(\sqrt{3})^k=3^{\frac{k}{2}}$ est un entier. **Donc ~S~ est un entier.** Il vaut deux fois la somme des termes où ~k~ est pair :

   | $k$ | calcul | valeur |
   | --- | --- | --- |
   | $0$ | $1\times1\times1\,024$ | $1\,024$ |
   | $2$ | $45\times3\times256$ | $34\,560$ |
   | $4$ | $210\times9\times64$ | $120\,960$ |
   | $6$ | $210\times27\times16$ | $90\,720$ |
   | $8$ | $45\times81\times4$ | $14\,580$ |
   | $10$ | $1\times243\times1$ | $243$ |

   Le total est $262\,087$, donc **$S=2\times262\,087=524\,174$**.

   On a $1.73<\sqrt{3}<2$, donc $0<2-\sqrt{3}<0.27$. La fonction $x\mapsto x^{10}$ est strictement croissante sur $[0\,;+\infty[$, et $0.27^{10}\approx2.1\times10^{-6}$. Donc :

   $$0<(2-\sqrt{3})^{10}<0.27^{10}<10^{-5}$$

   Or $(2+\sqrt{3})^{10}=S-(2-\sqrt{3})^{10}$, donc :

   $$524\,173.99999<(2+\sqrt{3})^{10}<524\,174$$

   **Après la virgule, l'écriture décimale commence bien par cinq chiffres 9** : ce nombre est presque entier.

Développer une puissance, c'est choisir une lettre dans chaque facteur : les coefficients comptent ces choix.

1.
   a. On multiplie par $(a+b)$, puis on regroupe :

      $$\begin{align*} (a+b)^3 &= (a^2+2ab+b^2)(a+b) \\ &= a^3+a^2b+2a^2b \\ &+2ab^2+ab^2+b^3 \\ &= a^3+3a^2b+3ab^2+b^3 \end{align*}$$

   b. Pour ~n=2~, les coefficients $\dbinom{2}{0}$, $\dbinom{2}{1}$, $\dbinom{2}{2}$ valent ~1~, ~2~, ~1~ : la formule donne $b^2+2ab+a^2$. Pour ~n=3~, les coefficients valent ~1~, ~3~, ~3~, ~1~ : elle donne $b^3+3ab^2+3a^2b+a^3$. **Dans les deux cas, on retrouve le bon développement.**

2.
   a. On choisit entre ~2~ lettres dans chacun des ~n~ facteurs : d'après le principe multiplicatif, on obtient **$2^n$ produits**. Un produit est égal à $a^kb^{n-k}$ quand on a choisi ~a~ **dans exactement ~k~ facteurs**, et donc ~b~ dans les ~n-k~ autres.
   b. Choisir les ~k~ facteurs où l'on prend ~a~, c'est choisir une combinaison de ~k~ facteurs parmi ~n~. Il y a donc $\dbinom{n}{k}$ produits égaux à $a^kb^{n-k}$. L'entier ~k~ peut prendre toutes les valeurs de ~0~ à ~n~. On regroupe les produits égaux : le coefficient de $a^kb^{n-k}$ est $\dbinom{n}{k}$. **C'est la formule du binôme.**

3.
   a. Un terme en $a^kb^{n+1-k}$ peut venir de deux endroits.

      Dans $a(a+b)^n$, il vient du terme en $a^{k-1}b^{n+1-k}$ de $(a+b)^n$. Son coefficient est $\dbinom{n}{k-1}$, puisque $n-(k-1)=n+1-k$.

      Dans $b(a+b)^n$, il vient du terme en $a^kb^{n-k}$ de $(a+b)^n$. Son coefficient est $\dbinom{n}{k}$.

      **Le coefficient de $a^kb^{n+1-k}$ est donc $\dbinom{n}{k-1}+\dbinom{n}{k}$.**
   b. **Initialisation.** Pour ~n=1~, la formule donne $\dbinom{1}{0}b+\dbinom{1}{1}a=b+a$ : elle est vraie.

      **Hérédité.** On suppose la formule vraie pour un entier $n\geqslant1$. D'après la relation de Pascal, pour ~k~ de ~1~ à ~n~ :

      $$\dbinom{n}{k-1}+\dbinom{n}{k}=\dbinom{n+1}{k}$$

      Il reste les deux termes extrêmes. Le terme $a^{n+1}$ vient seulement de $a\times a^n$, avec le coefficient $1=\dbinom{n+1}{n+1}$. Le terme $b^{n+1}$ vient seulement de $b\times b^n$, avec le coefficient $1=\dbinom{n+1}{0}$. La formule est vraie au rang ~n+1~.

      **Conclusion.** Par récurrence, **la formule du binôme est vraie pour tout entier $n\geqslant1$**.

4.
   a. On prend ~a=x~, ~b=2~ et ~n=5~. Les coefficients sont ~1~, ~5~, ~10~, ~10~, ~5~, ~1~. En commençant par la plus grande puissance de ~x~ :

      $$\begin{align*} (x+2)^5 &= x^5+5x^4\times2+10x^3\times2^2 \\ &+10x^2\times2^3+5x\times2^4+2^5 \\ &= x^5+10x^4+40x^3 \\ &+80x^2+80x+32 \end{align*}$$

   b. On prend ~a=2x~, ~b=-1~ et ~n=6~. Le terme en $x^3$ est obtenu pour ~k=3~ :

      $$\dbinom{6}{3}(2x)^3(-1)^3=20\times8x^3\times(-1)=-160x^3$$

      **Le coefficient est ~-160~.**
   c. On trouve **$11^4=14\,641$** et **$11^5=161\,051$**. On écrit $11=10+1$ :

      $$\begin{align*} 11^4 &= 1\times10^4+4\times10^3+6\times10^2 \\ &+4\times10+1 \end{align*}$$

      Tous les coefficients ont un seul chiffre : ce sont les chiffres de $11^4$, et **on lit la ligne ~4~ du triangle de Pascal**, 1, 4, 6, 4, 1.

      La ligne ~5~ est 1, 5, 10, 10, 5, 1. Le nombre ~10~ n'est pas un chiffre : en posant l'addition, **il crée des retenues**, et on ne lit plus la ligne ~5~.
   d. On prend ~a=0.01~, ~b=1~ et ~n=10~. Les quatre premiers termes sont ~1~, $10\times0.01$, $45\times0.01^2$ et $120\times0.01^3$. Leur somme est :

      $$1+0.1+0.0045+0.00012=1.10462$$

      La calculatrice donne $1.01^{10}\approx1.104622$. **L'écart n'est que d'environ ~0.000002~** : les termes suivants sont minuscules.

5.
   a. On prend ~a=1~ et ~b=1~ dans la formule du binôme :

      $$\dbinom{n}{0}+\dbinom{n}{1}+\ldots+\dbinom{n}{n}=2^n$$

      Le nombre $\dbinom{n}{k}$ compte les parties à ~k~ éléments. **La somme compte donc toutes les parties d'un ensemble à ~n~ éléments : il y en a $2^n$.**
   b. Pour $a=-1$ et ~b=1~, le terme numéro ~k~ est $\dbinom{n}{k}(-1)^k$, et $(-1+1)^n=0$ car $n\geqslant1$ :

      $$\dbinom{n}{0}-\dbinom{n}{1}+\dbinom{n}{2}-\ldots+(-1)^n\times\dbinom{n}{n}=0$$

      Les termes précédés du signe $+$ sont ceux où ~k~ est pair : leur somme est le nombre de parties dont le nombre d'éléments est pair. Les termes précédés du signe $-$ comptent les autres parties. La différence est nulle : **il y a autant de parties de chaque sorte**, c'est-à-dire $2^{n-1}$.
   c. **Première façon.** On dérive la puissance : $f'(x)=n(1+x)^{n-1}$.

      **Seconde façon.** On développe avec ~a=x~ et ~b=1~, puis on dérive chaque terme :

      $$\begin{align*} f(x) &= \dbinom{n}{0}+\dbinom{n}{1}x+\ldots+\dbinom{n}{n}x^n \\ f'(x) &= \dbinom{n}{1}+2\dbinom{n}{2}x+\ldots+n\times\dbinom{n}{n}x^{n-1} \end{align*}$$

      Pour ~x=1~, la première façon donne $n\,2^{n-1}$ et la seconde donne la somme cherchée. **Elles sont égales.**

      Cette somme est le total des nombres d'éléments de toutes les parties, car il y a $\dbinom{n}{k}$ parties à ~k~ éléments. On divise par le nombre $2^n$ de parties, qui sont équiprobables :

      $$\dfrac{n\,2^{n-1}}{2^n}=\dfrac{n}{2}$$

      **En moyenne, une partie contient la moitié des éléments.**

6.
   a. Dans $(2+\sqrt{3})^{10}$, le terme numéro ~k~ est $\dbinom{10}{k}(\sqrt{3})^k\,2^{10-k}$. Dans $(2-\sqrt{3})^{10}$, c'est $\dbinom{10}{k}(-\sqrt{3})^k\,2^{10-k}$.

      Si ~k~ est impair, ces deux termes sont opposés : ils se compensent. Si ~k~ est pair, ils sont égaux, et $(\sqrt{3})^k=3^{\frac{k}{2}}$ est un entier. **La somme ~S~ ne contient donc que des entiers : c'est un entier.**
   b. Il reste deux fois la somme des termes où ~k~ est pair :

      | $k$ | calcul | valeur |
      | --- | --- | --- |
      | $0$ | $1\times1\times1\,024$ | $1\,024$ |
      | $2$ | $45\times3\times256$ | $34\,560$ |
      | $4$ | $210\times9\times64$ | $120\,960$ |
      | $6$ | $210\times27\times16$ | $90\,720$ |
      | $8$ | $45\times81\times4$ | $14\,580$ |
      | $10$ | $1\times243\times1$ | $243$ |

      Le total est $262\,087$, donc **$S=2\times262\,087=524\,174$**.
   c. On a $1.73<\sqrt{3}<2$, donc $0<2-\sqrt{3}<0.27$. La fonction $x\mapsto x^{10}$ est strictement croissante sur $[0\,;+\infty[$, donc :

      $$0<(2-\sqrt{3})^{10}<0.27^{10}<10^{-5}$$

      En effet, $0.27^{10}\approx2.1\times10^{-6}$. Or $(2+\sqrt{3})^{10}=S-(2-\sqrt{3})^{10}$, donc :

      $$524\,173.99999<(2+\sqrt{3})^{10}<524\,174$$

      **Après la virgule, l'écriture décimale commence par cinq chiffres 9** : ce nombre est presque entier. Plus précisément, $(2+\sqrt{3})^{10}\approx524\,173.999998$.

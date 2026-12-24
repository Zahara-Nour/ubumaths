Comment calculer beaucoup de décimales du nombre $\mathrm{e}$ avec seulement des additions et des divisions ?

**Factorielle.** Pour un entier ~n>=1~, le nombre ~n!~ (lire « factorielle ~n~ ») est le produit de tous les entiers de ~1~ à ~n~. Par convention, $0!=1$. *Exemple.* $4!=1\times2\times3\times4=24$. Pour passer à la factorielle suivante, on multiplie par l'entier suivant : $(n+1)!=(n+1)\times n!$.

On pose, pour tout entier naturel ~n~ et tout réel ~x~ :

$$\begin{align*} S_n &= 1+\dfrac{1}{1!}+\dfrac{1}{2!}+\ldots+\dfrac{1}{n!} \\ P_n(x) &= 1+x+\dfrac{x^2}{2!}+\ldots+\dfrac{x^n}{n!} \end{align*}$$

Ainsi $S_0=1$, $P_0(x)=1$, $P_1(x)=1+x$ et $S_n=P_n(1)$.

**Démontrer de proche en proche.** Pour démontrer qu'une propriété est vraie pour tous les entiers naturels ~n~, on procède en deux étapes : on vérifie qu'elle est vraie pour ~n=0~ ; puis on démontre que, si elle est vraie pour un entier, elle est vraie pour l'entier suivant. Elle passe alors de ~0~ à ~1~, de ~1~ à ~2~, et ainsi de suite.

*Exemple.* Démontrons que ~2^n>n~. Pour ~n=0~ : ~2^0=1>0~. Si ~2^n>n~ pour un certain ~n~, alors ~2^n>=n+1~ car ce sont des entiers, donc $2^{n+1}=2^n+2^n\geqslant(n+1)+1>n+1$ : c'est vrai pour l'entier suivant. Donc ~2^n>n~ pour tout ~n~.

1. Calculer $S_4$ et $S_5$ sous forme de fractions. Démontrer que $P_n'(x)=P_{n-1}(x)$ pour tout entier ~n>=1~.
2. En étudiant les variations de $x\mapsto\mathrm{e}^x-P_n(x)$, démontrer de proche en proche que $\mathrm{e}^x\geqslant P_n(x)$ pour tout ~x>=0~ et tout entier naturel ~n~.
3. On admet que $2<\mathrm{e}<3$. Démontrer, par la même méthode, que pour tout ~x~ de $[0\,;1]$ et tout entier naturel ~n~ :

   $$\mathrm{e}^x\leqslant P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$$

4. En déduire que $0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$. Pour quel entier ~n~, le plus petit possible, cet encadrement garantit-il que $S_n$ approche $\mathrm{e}$ à moins de ~10^{-6}~ ? Écrire une fonction Python `somme(n)` qui renvoie $S_n$, puis comparer avec la précision de $\left(1+\dfrac{1}{n}\right)^n$ pour ~n=10^6~.

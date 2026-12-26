Au XVIIe siècle, John Wallis écrit $\pi$ comme la limite d'un produit de fractions très simples. On retrouve ici son résultat avec une suite d'intégrales. Pour tout entier naturel ~n~, on pose :

$$W_n=\displaystyle\int_0^{\pi/2}\sin^n x\,\mathrm{d}x$$

On convient que $\sin^0x=1$ pour tout ~x~.

1. Démontrer que, pour tout entier naturel ~n~, $W_{n+2}=\dfrac{n+1}{n+2}W_n$. On pourra écrire $\sin^{n+2}x=\sin^{n+1}x\times\sin x$ et intégrer par parties.
2. Montrer que la suite $(W_n)$ est décroissante et que tous ses termes sont strictement positifs. En déduire la limite de $\dfrac{W_{n+1}}{W_n}$.
3. Pour tout entier $n\geqslant1$, on pose :

   $$P_n=\dfrac{2\times2}{1\times3}\times\dfrac{4\times4}{3\times5}\times\ldots\times\dfrac{2n\times2n}{(2n-1)(2n+1)}$$

   a. Démontrer que $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$. En déduire la limite de $P_n$.
   b. Le nombre $2P_n$ est une valeur approchée de $\pi$. Trouver un entier ~n~ pour lequel l'erreur est inférieure à ~0.001~ à coup sûr. La méthode est-elle rapide ?

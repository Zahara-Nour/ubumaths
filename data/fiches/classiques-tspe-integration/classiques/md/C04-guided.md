Au XVIIe siècle, John Wallis écrit $\pi$ comme la limite d'un produit de fractions très simples. On retrouve ici son résultat avec une suite d'intégrales. Pour tout entier naturel ~n~, on pose :

$$W_n=\displaystyle\int_0^{\pi/2}\sin^n x\,\mathrm{d}x$$

On convient que $\sin^0x=1$ pour tout ~x~.

1. Premières propriétés.
   a. Calculer $W_0$ et $W_1$.
   b. Montrer que la suite $(W_n)$ est décroissante.
   c. Montrer que $\sin x\geqslant\dfrac{1}{2}$ pour tout ~x~ de $\left[\dfrac{\pi}{6}\,;\dfrac{\pi}{2}\right]$. En déduire que $W_n>0$ pour tout ~n~.
2. Une relation de récurrence.
   a. À l'aide d'une intégration par parties, avec $u(x)=\sin^{n+1}x$ et $v'(x)=\sin x$, montrer que, pour tout entier naturel ~n~ :

      $$W_{n+2}=\dfrac{n+1}{n+2}W_n$$

   b. Calculer $W_2$, $W_3$, $W_4$ et $W_5$. Quelle est la valeur moyenne de la fonction $\sin^2$ sur $\left[0\,;\dfrac{\pi}{2}\right]$ ?
3. Le comportement de $W_n$ quand ~n~ est grand.
   a. Montrer que, pour tout entier naturel ~n~, $(n+1)\times W_n\times W_{n+1}=\dfrac{\pi}{2}$.
   b. Montrer que $\dfrac{n+1}{n+2}\leqslant\dfrac{W_{n+1}}{W_n}\leqslant1$. En déduire la limite de $\dfrac{W_{n+1}}{W_n}$.
   c. En déduire que $n\times W_n^2$ tend vers $\dfrac{\pi}{2}$. Donner les limites de $\sqrt{n}\times W_n$ et de $W_n$.
4. Le produit de Wallis. Pour tout entier $n\geqslant1$, on pose :

   $$P_n=\dfrac{2\times2}{1\times3}\times\dfrac{4\times4}{3\times5}\times\ldots\times\dfrac{2n\times2n}{(2n-1)(2n+1)}$$

   a. Démontrer par récurrence que, pour tout $n\geqslant1$ :

      $$\begin{align*} W_{2n} &= \dfrac{\pi}{2}\times\dfrac{1\times3\times\ldots\times(2n-1)}{2\times4\times\ldots\times2n} \\ W_{2n+1} &= \dfrac{2\times4\times\ldots\times2n}{3\times5\times\ldots\times(2n+1)} \end{align*}$$

   b. En déduire que $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$, puis la limite de $P_n$.
5. Une valeur approchée de $\pi$.
   a. Compléter la fonction suivante, qui renvoie $2P_n$. L'exécuter pour ~n=10~, ~n=100~ et $n=1\,000$.

      ```python
      def wallis(n):
          P = 1
          for k in range(1, n + 1):
              P = P * .........
          return 2 * P
      ```

   b. Montrer que $0\leqslant\pi-2P_n\leqslant\dfrac{\pi}{2n+2}$. Est-ce une bonne méthode pour calculer $\pi$ ?

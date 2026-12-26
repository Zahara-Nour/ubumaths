Pour tout entier ~n>=1~, on note :

$$S_n=1+\dfrac{1}{2^2}+\dfrac{1}{3^2}+\ldots+\dfrac{1}{n^2}$$

On ajoute des termes de plus en plus petits. La somme finit-elle par dépasser n'importe quel nombre, ou s'approche-t-elle d'une limite ?

1. Premiers termes.
   a. Calculer ~S_1~, ~S_2~ et ~S_3~ sous forme de fractions.
   b. Déterminer le sens de variation de la suite ~(S_n)~.
2. La convergence.
   a. Montrer que, pour tout entier ~k>=2~, $\dfrac{1}{k(k-1)}=\dfrac{1}{k-1}-\dfrac{1}{k}$. En déduire que $\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$.
   b. Démontrer par récurrence que, pour tout entier ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}$.
   c. Justifier que la suite ~(S_n)~ converge. On note $\ell$ sa limite. Montrer que $\ell\leqslant2$.
3. Un encadrement de la limite. Soit ~n>=1~ et ~p>n~ deux entiers.
   a. En écrivant la dernière inégalité de la question 2) a) pour ~k~ allant de ~n+1~ à ~p~, montrer que $S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$.
   b. Montrer que, pour tout entier ~k>=1~, $\dfrac{1}{k^2}\geqslant\dfrac{1}{k}-\dfrac{1}{k+1}$. En déduire que $S_p-S_n\geqslant\dfrac{1}{n+1}-\dfrac{1}{p+1}$.
   c. On fixe ~n~ et on fait tendre ~p~ vers $+\infty$. Montrer que :

      $$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$$

4. Une valeur approchée.
   a. Écrire une fonction Python `somme(n)` qui renvoie ~S_n~. Donner ~S_{10}~ à $10^{-6}$ près, puis en déduire que $1.640<\ell<1.650$. Quelle est l'amplitude exacte de l'encadrement obtenu à la question 3) c) pour ~n=10~ ?
   b. Leonhard Euler a démontré que $\ell=\dfrac{\pi^2}{6}$ ; on l'admet. On note ~m~ le milieu de l'encadrement obtenu pour ~n=10~. Parmi ~S_{100}~, ~S_{1000}~ et ~m~, quel nombre est le plus proche de $\ell$ ? Commenter.

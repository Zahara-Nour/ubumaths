On part de deux nombres et on les remplace, encore et encore, par leur moyenne et par la racine carrée de leur produit. Carl Friedrich Gauss a étudié ce procédé. On note ~a_0=2~, ~b_0=1~ et, pour tout entier naturel ~n~ :

$$\begin{align*} a_{n+1} &= \dfrac{a_n+b_n}{2} \\ b_{n+1} &= \sqrt{a_n\times b_n} \end{align*}$$

1. Premiers termes.
   a. Calculer les valeurs exactes de ~a_1~ et ~b_1~, puis des valeurs approchées de ~a_2~ et ~b_2~ à $10^{-4}$ près.
   b. Démontrer par récurrence que, pour tout entier naturel ~n~, ~a_n~ et ~b_n~ existent et sont strictement positifs.
2. Comparer les deux suites.
   a. Montrer que, pour tout entier naturel ~n~ :

      $$a_{n+1}-b_{n+1}=\dfrac{\left(\sqrt{a_n}-\sqrt{b_n}\right)^2}{2}$$

   b. En déduire que, pour tout entier naturel ~n~, $a_n\geqslant b_n$.
   c. Déterminer le sens de variation de chacune des suites ~(a_n)~ et ~(b_n)~.
3. La convergence.
   a. Montrer que, pour tout entier naturel ~n~, $1\leqslant b_n\leqslant a_n\leqslant2$.
   b. Justifier que les suites ~(a_n)~ et ~(b_n)~ convergent. On note $\ell$ la limite de ~(a_n)~ et ~m~ celle de ~(b_n)~.
   c. À l'aide de la relation qui définit ~a_{n+1}~, montrer que $\ell=m$. Cette limite commune s'appelle la **moyenne arithmético-géométrique** de ~2~ et ~1~.
4. La vitesse. Pour tout entier naturel ~n~, on note ~e_n=a_n-b_n~.
   a. Développer $\left(\sqrt{a_n}-\sqrt{b_n}\right)\left(\sqrt{a_n}+\sqrt{b_n}\right)$, puis justifier que $\sqrt{a_n}+\sqrt{b_n}\geqslant2$.
   b. En déduire que, pour tout entier naturel ~n~, $e_{n+1}\leqslant\dfrac{e_n^2}{8}$.
   c. Majorer successivement ~e_1~, ~e_2~, ~e_3~ et ~e_4~. Vérifier que $e_4<3\times10^{-14}$.
5. Une valeur approchée.
   a. Justifier que, pour tout entier naturel ~n~, $b_n\leqslant\ell\leqslant a_n$.
   b. Écrire un programme Python qui affiche ~a_n~ et ~b_n~ pour ~n~ allant de ~1~ à ~4~. Donner une valeur approchée de $\ell$ à $10^{-10}$ près.

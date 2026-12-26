On part de deux nombres et on les remplace, encore et encore, par leur moyenne et par la racine carrée de leur produit. Carl Friedrich Gauss a étudié ce procédé. On note ~a_0=2~, ~b_0=1~ et, pour tout entier naturel ~n~ :

$$\begin{align*} a_{n+1} &= \dfrac{a_n+b_n}{2} \\ b_{n+1} &= \sqrt{a_n\times b_n} \end{align*}$$

On admet que tous ces nombres existent et sont strictement positifs.

1. Démontrer que, pour tout entier naturel ~n~, $a_n\geqslant b_n$. En déduire le sens de variation de chacune des suites ~(a_n)~ et ~(b_n)~.
2. Démontrer que les deux suites convergent et qu'elles ont la même limite. On note $\ell$ cette limite, appelée **moyenne arithmético-géométrique** de ~2~ et ~1~.
3. Démontrer que, pour tout entier naturel ~n~ :

   $$a_{n+1}-b_{n+1}\leqslant\dfrac{\left(a_n-b_n\right)^2}{8}$$

4. Trouver un entier ~n~ pour lequel on est certain que ~a_n~ est une valeur approchée de $\ell$ à $10^{-12}$ près. Calculer cette valeur approchée avec un programme Python.

Pour tout entier ~n>=1~, on note :

$$S_n=1+\dfrac{1}{2^2}+\dfrac{1}{3^2}+\ldots+\dfrac{1}{n^2}$$

1. Montrer que, pour tout entier ~k>=2~, $\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$. En déduire que, pour tout entier ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}$, puis que la suite ~(S_n)~ converge. On note $\ell$ sa limite.
2. En majorant et en minorant ~S_p-S_n~ pour ~p>n~, démontrer que, pour tout entier ~n>=1~ :

   $$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$$

3. Calculer ~S_{10}~, ~S_{100}~ et ~S_{1000}~ avec un programme Python. Donner l'encadrement de $\ell$ obtenu pour ~n=10~.
4. Leonhard Euler a démontré que $\ell=\dfrac{\pi^2}{6}$ ; on l'admet. Quel nombre est le plus proche de $\ell$ : ~S_{1000}~, ou le milieu de l'encadrement obtenu pour ~n=10~ ? Commenter.

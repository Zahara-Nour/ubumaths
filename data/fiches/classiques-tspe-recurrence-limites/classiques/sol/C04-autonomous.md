On compare chaque terme $\dfrac{1}{k^2}$ à une différence de deux inverses : lorsqu'on additionne de telles différences, presque tout se simplifie.

1. Soit ~k>=2~ un entier. On a :

   $$\dfrac{1}{k-1}-\dfrac{1}{k}=\dfrac{k-(k-1)}{k(k-1)}=\dfrac{1}{k(k-1)}$$

   Or ~0<k(k-1)<=k^2~, donc $\dfrac{1}{k^2}\leqslant\dfrac{1}{k(k-1)}$. Ainsi $\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$.

   Pour ~n>=2~, on additionne ces inégalités pour ~k~ allant de ~2~ à ~n~. À droite, les termes se simplifient de proche en proche, et il reste $1-\dfrac{1}{n}$. À gauche, on obtient ~S_n-1~. Donc :

   $$S_n-1\leqslant1-\dfrac{1}{n}$$

   Ainsi $S_n\leqslant2-\dfrac{1}{n}$. C'est encore vrai pour ~n=1~, car ~S_1=1=2-1~.

   La suite ~(S_n)~ est croissante, car $S_{n+1}-S_n=\dfrac{1}{(n+1)^2}>0$. Elle est majorée par ~2~, car $2-\dfrac{1}{n}\leqslant2$. Or toute suite croissante et majorée converge : **la suite ~(S_n)~ converge**.

2. Soit ~n>=1~ et ~p>n~ deux entiers. La différence ~S_p-S_n~ est la somme des termes $\dfrac{1}{k^2}$ pour ~k~ allant de ~n+1~ à ~p~.

   **Majoration.** Tous ces entiers ~k~ vérifient ~k>=2~. On additionne les inégalités de la question 1). Les termes se simplifient de proche en proche :

   $$S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$$

   **Minoration.** Pour ~k>=1~, ~k(k+1)>=k^2>0~, donc :

   $$\dfrac{1}{k^2}\geqslant\dfrac{1}{k(k+1)}=\dfrac{1}{k}-\dfrac{1}{k+1}$$

   On additionne pour ~k~ allant de ~n+1~ à ~p~ :

   $$S_p-S_n\geqslant\dfrac{1}{n+1}-\dfrac{1}{p+1}$$

   **Passage à la limite.** On fixe ~n~ et on fait tendre ~p~ vers $+\infty$ : ~S_p~ tend vers $\ell$, et $\dfrac{1}{p}$ et $\dfrac{1}{p+1}$ tendent vers ~0~. Les inégalités larges sont conservées à la limite :

   $$\dfrac{1}{n+1}\leqslant\ell-S_n\leqslant\dfrac{1}{n}$$

   Donc **$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$**.

3. On ajoute les termes un par un.

   ```python
   def somme(n):
       s = 0
       for k in range(1, n + 1):
           s = s + 1 / k**2
       return s

   for n in [10, 100, 1000]:
       print(n, somme(n))
   ```

   On lit $S_{10}\approx1.549768$, $S_{100}\approx1.634984$ et $S_{1000}\approx1.643935$. Pour ~n=10~, l'encadrement est :

   $$S_{10}+\dfrac{1}{11}\leqslant\ell\leqslant S_{10}+\dfrac{1}{10}$$

   Or $S_{10}+\dfrac{1}{11}\approx1.64068$ et $S_{10}+\dfrac{1}{10}\approx1.64977$. Donc **$1.640<\ell<1.650$**.

4. Le milieu de l'encadrement est $m=S_{10}+\dfrac{1}{2}\left(\dfrac{1}{11}+\dfrac{1}{10}\right)\approx1.64522$. Or $\dfrac{\pi^2}{6}\approx1.64493$.

   L'écart entre $\ell$ et ~S_{1000}~ est environ ~0.001~ ; l'écart entre $\ell$ et ~m~ est environ ~0.0003~. **Le milieu de l'encadrement est plus proche de $\ell$ avec ~10~ termes que la somme de ~1000~ termes.** La somme seule s'approche lentement de sa limite : il manque toujours au moins $\dfrac{1}{n+1}$ à ~S_n~. L'encadrement tient compte de ce qui manque.

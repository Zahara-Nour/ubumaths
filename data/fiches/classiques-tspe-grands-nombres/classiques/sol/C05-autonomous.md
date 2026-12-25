La roulette n'a pas de mémoire. La loi des grands nombres parle de la fréquence du rouge, pas du nombre de rouges.

1. Les tirages sont indépendants. La probabilité d'obtenir dix rouges de suite est :

   $$p^{10}=\left(\dfrac{18}{37}\right)^{10}\approx 0.00074$$

   Le rouge et le noir ont la même probabilité ~p~. Dix rouges suivis d'un noir, ou onze rouges : ces deux suites ont donc la même probabilité, $p^{10}\times p=p^{11}\approx 0.00036$.

   **Le joueur a tort.** Obtenir onze rouges de suite est très rare, mais obtenir dix rouges puis un noir l'est exactement autant. Une fois les dix rouges sortis, le onzième tirage donne le rouge ou le noir avec la même probabilité, $\dfrac{18}{37}$.

2. On note $R_n$ le nombre de rouges parmi les ~n~ tirages suivants. On répète la même épreuve de façon indépendante et $R_n$ compte les rouges, donc $R_n$ suit la loi $\mathcal{B}(n\,;p)$, d'espérance ~np~. La fréquence est $T_n=\dfrac{10+R_n}{n+10}$. Par linéarité de l'espérance, puis en divisant par ~n~ :

   $$E(T_n)=\dfrac{10+np}{n+10}=\dfrac{\dfrac{10}{n}+p}{1+\dfrac{10}{n}}$$

   Or $\lim\limits_{n \to +\infty} \dfrac{10}{n} = 0$. Par limites de somme et de quotient, **$E(T_n)$ tend vers $p=\dfrac{18}{37}$.**

   Parmi les ~n~ tirages suivants, il y a en moyenne autant de noirs que de rouges, ~np~ de chaque couleur. **En moyenne, l'avance du rouge reste donc de ~10~ sorties, quel que soit ~n~.** Le noir ne rattrape rien. La fréquence se rapproche de ~p~ parce que cette avance est divisée par un nombre de tirages de plus en plus grand : elle est diluée.

3.
   a. $S_n$ suit la loi $\mathcal{B}(n\,;p)$, donc sa variance est $np(1-p)$. Comme $F_n=\dfrac{S_n}{n}$, la variance de $F_n$ est $\dfrac{np(1-p)}{n^2}=\dfrac{p(1-p)}{n}$. **L'écart type de $S_n$ est $\sqrt{n}\times\sqrt{p(1-p)}$ et celui de $F_n$ est $\dfrac{\sqrt{p(1-p)}}{\sqrt{n}}$.**

      Quand ~n~ tend vers $+\infty$, $\sqrt{n}$ tend vers $+\infty$. L'écart type de $S_n$ tend donc vers $+\infty$ : le nombre de rouges est de plus en plus dispersé autour de ~np~, et il est de plus en plus rare qu'il en reste à moins de ~10~. L'écart type de $F_n$ tend vers ~0~ : la fréquence est de plus en plus resserrée autour de ~p~.

      **La loi des grands nombres dit que la probabilité que la fréquence s'écarte de ~p~ d'au moins ~0.01~ tend vers ~0~. Elle ne dit pas que le nombre de rouges se rapproche de ~np~** : c'est même le contraire qui se produit.
   b. On applique l'inégalité de Bienaymé-Tchebychev à $F_n$, d'espérance ~p~ et de variance $\dfrac{p(1-p)}{n}$, avec $\delta=0.01$ :

      $$P(|F_n-p|\geqslant 0.01)\leqslant\dfrac{p(1-p)}{0.0001n}$$

      Il suffit que ce majorant soit inférieur ou égal à ~0.05~. Comme $p(1-p)=\dfrac{18\times19}{37^2}=\dfrac{342}{1\,369}$ :

      $$n\geqslant\dfrac{p(1-p)}{0.0001\times0.05}\approx 49\,963.5$$

      **L'inégalité garantit le résultat à partir de $n=49\,964$.** D'après le tableau, la probabilité est déjà d'environ ~0.045~ pour $n=10\,000$ : l'inégalité donne une condition suffisante, valable pour toutes les lois, mais loin d'être nécessaire.

Au tennis, un match se joue en deux sets gagnants (la première joueuse qui gagne ~2~ sets l'emporte : c'est le format court, ~3~ sets au plus) ou en trois sets gagnants (format long, ~5~ sets au plus). Quel format avantage la meilleure joueuse, et de combien ?

Deux joueuses, A et B, s'affrontent. A gagne chaque set avec la probabilité ~p~, où ~0<p<1~, indépendamment des autres sets. On pose ~q=1-p~ : c'est la probabilité que B gagne un set.

1. Le format court. On imagine que les ~3~ sets sont toujours joués, même si le match est déjà fini après ~2~ sets. On note ~X~ le nombre de sets gagnés par A parmi ces ~3~ sets.
   a. Expliquer pourquoi A gagne le match exactement quand $X\geqslant 2$.
   b. Justifier que ~X~ suit une loi binomiale et donner ses paramètres.
   c. On note ~f(p)~ la probabilité que A gagne le match en format court. Montrer que ~f(p)=3p^2-2p^3~.
2. Le format long. De même, on imagine que les ~5~ sets sont toujours joués, et on note ~Y~ le nombre de sets gagnés par A parmi ces ~5~ sets.
   a. On note ~g(p)~ la probabilité que A gagne le match en format long. Montrer que ~g(p)=10p^3-15p^4+6p^5~.
   b. Calculer ~f(p)~ et ~g(p)~ pour ~p=0.5~, puis pour ~p=0.6~. Commenter.
3. Comparer les deux formats. On pose ~h(p)=g(p)-f(p)~.
   a. Vérifier que $h(p)=3p^2(1-p)^2(2p-1)$.
   b. En déduire, selon les valeurs de ~p~, la joueuse que le format long avantage.
4. L'avantage le plus grand. On étudie la fonction ~h~ sur $\left[\dfrac{1}{2}\,;1\right]$.
   a. Montrer que $h'(p)=6p(1-p)(-5p^2+5p-1)$.
   b. En déduire que ~h~ atteint son maximum en un seul nombre $p_0$, que l'on déterminera.
   c. Montrer que $p_0(1-p_0)=\dfrac{1}{5}$, puis calculer $h(p_0)$. Conclure.
5. La durée du match. On prend ~p=0.6~, et on compte seulement les sets vraiment joués : ~S~ en format court, ~T~ en format long.
   a. Déterminer la loi de ~S~, puis calculer $E(S)$.
   b. Montrer que $P(T=3)=0.28$ et que $P(T=4)=0.3744$. On remarquera que, si le match dure ~4~ sets, la gagnante a gagné le quatrième set et deux des trois premiers.
   c. Calculer $P(T=5)$ et $E(T)$. Commenter.
6. Encore plus de sets. Soit ~m~ un entier, $m\geqslant 1$. Un match en ~m~ sets gagnants se joue en ~2m-1~ sets au plus. Écrire un programme en Python qui donne le plus petit ~m~ pour lequel A gagne le match avec une probabilité d'au moins ~0.95~. L'utiliser pour ~p=0.6~, puis pour ~p=0.55~. Après `from math import comb`, l'instruction `comb(n, k)` donne le coefficient binomial $\binom{n}{k}$.

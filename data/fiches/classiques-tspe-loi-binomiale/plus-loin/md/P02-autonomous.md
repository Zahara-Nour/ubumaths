On tire des boules dans une urne sans les remettre, on pêche dans un lac : combien d'objets d'une certaine sorte obtient-on ? On va trouver la loi de ce nombre, puis s'en servir pour estimer combien de truites vivent dans un lac.

**Le modèle.** Une urne contient ~N~ boules, dont ~R~ sont rouges, avec $1\leqslant R\leqslant N$. On tire ~n~ boules sans remise, avec $1\leqslant n\leqslant N$, et on note ~X~ le nombre de boules rouges obtenues. On peut tirer les ~n~ boules d'un seul coup, ou une à une sans les remettre : cela revient au même. En effet, une à une, chaque ensemble de ~n~ boules peut sortir dans ~n!~ ordres, tous aussi probables. Dans les deux cas, tous les ensembles de ~n~ boules ont donc la même probabilité.

**Une convention.** Pour des entiers naturels ~a~ et ~b~ tels que ~b>a~, on pose $\binom{a}{b}=0$ : on ne peut pas choisir ~b~ objets parmi ~a~.

1. **La loi.** Démontrer que, pour tout entier ~k~ de ~0~ à ~n~ :

   $$P(X=k)=\dfrac{\binom{R}{k}\times\binom{N-R}{n-k}}{\binom{N}{n}}$$

   On dit que ~X~ suit la **loi hypergéométrique** de paramètres ~N~, ~R~ et ~n~. Donner cette loi pour ~N=10~, ~R=4~ et ~n=3~. La comparer avec la loi du nombre ~Y~ de boules rouges quand on tire ~3~ boules **avec** remise dans la même urne, et expliquer pourquoi ~X~ ne suit pas une loi binomiale. Que se passe-t-il pour ~N=1000~, ~R=400~ et ~n=3~ ?
2. **L'espérance.** On suppose $N\geqslant2$. Démontrer que, pour des entiers ~a~ et ~b~ supérieurs ou égaux à ~1~ :

   $$b\times\binom{a}{b}=a\times\binom{a-1}{b-1}$$

   En déduire que $E(X)=\dfrac{nR}{N}$. On pourra transformer $k\times P(X=k)$ pour $k\geqslant1$, et y reconnaître une probabilité dans une seconde urne : celle où l'on a enlevé une boule rouge et où l'on tire ~n-1~ boules sans remise.
3. **Le lac.** Un lac contient ~N~ truites, et ~N~ est inconnu. On en pêche ~50~, on les marque et on les relâche. Quelques jours plus tard, on en pêche ~40~ : ~7~ d'entre elles sont marquées. On suppose que la population n'a pas changé et que tous les ensembles de ~40~ truites avaient la même probabilité d'être pêchés. Pour $N\geqslant83$, on note $L(N)$ la probabilité d'obtenir exactement ~7~ truites marquées parmi ~40~ quand le lac contient ~N~ truites. Pour estimer ~N~, on choisit la valeur qui rend ce résultat le plus probable, c'est-à-dire celle pour laquelle $L(N)$ est maximale. Déterminer cette valeur en comparant à ~1~ le quotient $\dfrac{L(N)}{L(N-1)}$ pour $N\geqslant84$. Est-elle cohérente avec la proportion de truites marquées dans la seconde pêche ? Calculer $L(200)$, $L(285)$ et $L(400)$ avec la calculatrice, et dire si l'estimation est précise.

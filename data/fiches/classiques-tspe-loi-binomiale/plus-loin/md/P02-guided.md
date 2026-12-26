On tire des boules dans une urne sans les remettre, on remplit une grille de Loto, on pêche dans un lac : combien d'objets d'une certaine sorte obtient-on ? On va trouver la loi de ce nombre, puis s'en servir pour estimer combien de truites vivent dans un lac.

**Le modèle.** Une urne contient ~N~ boules, dont ~R~ sont rouges, avec $1\leqslant R\leqslant N$. On tire ~n~ boules sans remise, avec $1\leqslant n\leqslant N$, et on note ~X~ le nombre de boules rouges obtenues. On peut tirer les ~n~ boules d'un seul coup, ou une à une sans les remettre : cela revient au même. En effet, une à une, chaque ensemble de ~n~ boules peut sortir dans ~n!~ ordres, tous aussi probables. Dans les deux cas, tous les ensembles de ~n~ boules ont donc la même probabilité.

**Une convention.** Pour des entiers naturels ~a~ et ~b~ tels que ~b>a~, on pose $\binom{a}{b}=0$ : on ne peut pas choisir ~b~ objets parmi ~a~.

1. **Une petite urne.** Dans cette question, ~N=10~, ~R=4~ et ~n=3~.
   a. On tire les boules une à une. Calculer la probabilité que la deuxième soit rouge, sachant que la première est rouge, puis sachant que la première n'est pas rouge. Est-on dans un schéma de Bernoulli ?
   b. On tire maintenant les ~3~ boules d'un seul coup. Combien y a-t-il d'ensembles de ~3~ boules ? Combien contiennent exactement ~2~ boules rouges ? En déduire $P(X=2)$.
   c. Donner la loi de ~X~.
2. **La formule.** On revient au cas général.
   a. Démontrer que, pour tout entier ~k~ de ~0~ à ~n~ :

      $$P(X=k)=\dfrac{\binom{R}{k}\times\binom{N-R}{n-k}}{\binom{N}{n}}$$

      On dit que ~X~ suit la **loi hypergéométrique** de paramètres ~N~, ~R~ et ~n~.

   b. Dans la petite urne de la question 1), on tire maintenant ~3~ boules **avec** remise. On note ~Y~ le nombre de boules rouges obtenues. Quelle est la loi de ~Y~ ? Calculer $P(Y=k)$ pour ~k~ de ~0~ à ~3~, puis comparer avec la loi de ~X~.
   c. On tire ~3~ boules sans remise dans une grande urne de ~1000~ boules, dont ~400~ rouges. Avec la calculatrice, donner la loi de ~X~ (arrondir à $10^{-4}$ près). Comparer avec la loi de ~Y~ et expliquer.
3. **Le Loto.** Un joueur coche ~5~ numéros différents parmi ~49~. On tire ensuite ~5~ numéros au hasard, sans remise, parmi les ~49~. On ne tient pas compte du numéro chance. On note ~X~ le nombre de bons numéros du joueur.
   a. Quelles sont les « boules rouges » ? Donner ~N~, ~R~ et ~n~.
   b. Combien y a-t-il de tirages possibles ? Quelle est la probabilité d'avoir les ~5~ bons numéros ?
   c. Calculer la probabilité d'avoir exactement ~3~ bons numéros, puis celle de n'en avoir aucun.
4. **L'espérance.** On suppose $N\geqslant2$. On veut calculer $E(X)$ dans le cas général.
   a. Soit ~a~ et ~b~ deux entiers tels que $1\leqslant b\leqslant a$. Montrer que :

      $$b\times\binom{a}{b}=a\times\binom{a-1}{b-1}$$

      Vérifier que cette égalité reste vraie quand ~b>a~, avec $a\geqslant1$.
   b. En déduire que, pour tout entier ~k~ de ~1~ à ~n~ :

      $$k\times P(X=k)=\dfrac{nR}{N}\times\dfrac{\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\binom{N-1}{n-1}}$$

   c. On enlève une boule rouge de l'urne, puis on tire ~n-1~ boules sans remise. On note ~Z~ le nombre de boules rouges obtenues. Montrer que la dernière fraction de la question 4) b) est égale à $P(Z=k-1)$.
   d. En déduire que $E(X)=\dfrac{nR}{N}$.
   e. Vérifier ce résultat avec la loi de la question 1) c). Calculer aussi $E(Y)$ avec la loi de la question 2) b). Que remarque-t-on ?
5. **Combien de truites dans le lac ?** Un lac contient ~N~ truites, et ~N~ est inconnu. On en pêche ~50~, on les marque et on les relâche. Quelques jours plus tard, on en pêche ~40~ : ~7~ d'entre elles sont marquées. On suppose que la population n'a pas changé et que tous les ensembles de ~40~ truites avaient la même probabilité d'être pêchés. On note $L(N)$ la probabilité d'obtenir exactement ~7~ truites marquées parmi ~40~ quand le lac contient ~N~ truites.
   a. Expliquer pourquoi $N\geqslant83$, puis exprimer $L(N)$ à l'aide de combinaisons.
   b. Montrer que $\binom{a}{b}=\dfrac{a}{a-b}\times\binom{a-1}{b}$ pour des entiers ~a~ et ~b~ tels que $0\leqslant b\leqslant a-1$. En déduire que, pour tout entier $N\geqslant84$ :

      $$\dfrac{L(N)}{L(N-1)}=\dfrac{(N-50)(N-40)}{N(N-83)}$$

   c. Pour quels entiers ~N~ ce quotient est-il supérieur à ~1~ ? En déduire la valeur de ~N~ pour laquelle $L(N)$ est maximale.
   d. On choisit cette valeur comme estimation : c'est le nombre de truites qui rend le résultat de la pêche le plus probable. Retrouver ce nombre, à une unité près, en supposant que la proportion de truites marquées est la même dans la pêche et dans le lac.
   e. Avec la calculatrice, calculer $L(200)$, $L(285)$ et $L(400)$. L'estimation est-elle précise ?

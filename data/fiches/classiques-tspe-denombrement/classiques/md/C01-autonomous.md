Combien de personnes faut-il réunir pour avoir plus d'une chance sur deux que deux d'entre elles, au moins, fêtent leur anniversaire le même jour ? Avant tout calcul, noter une réponse au hasard.

On adopte un modèle simple. L'année a ~365~ jours (on écarte le 29 février). Chaque personne a un jour d'anniversaire tiré au hasard, tous les jours étant équiprobables, et les jours des différentes personnes sont indépendants. Pour tout entier $n\geqslant1$, on note $p(n)$ la probabilité qu'au moins deux personnes, dans un groupe de ~n~, aient le même jour d'anniversaire.

1. Exprimer $p(n)$ en fonction de ~n~ pour $2\leqslant n\leqslant365$. Que vaut $p(n)$ pour $n\geqslant366$ ? Montrer que $p(n)$ augmente strictement quand ~n~ va de ~1~ à ~366~.
2. Écrire une fonction Python `seuil(s)` qui renvoie le plus petit entier ~n~ tel que $p(n)>s$, pour $0\leqslant s<1$. Donner les seuils pour ~0.5~, ~0.9~ et ~0.99~, puis comparer avec la réponse notée.
3. Vous êtes dans une salle avec d'autres personnes. Quelle est la probabilité que l'une d'elles, au moins, ait le même jour d'anniversaire que **vous** si elles sont ~22~ ? Combien doivent-elles être, au minimum, pour que cette probabilité dépasse $\dfrac{1}{2}$ ? Comparer avec le nombre de paires que l'on peut former avec ~23~ personnes, et expliquer la surprise.
4. Une entreprise donne à chacun de ses ~n~ clients un code tiré au hasard parmi ~N~ codes équiprobables, avec $2\leqslant n\leqslant N$. Les tirages sont indépendants.
   a. Montrer que $\mathrm{e}^{-x}\geqslant1-x$ pour tout réel ~x~. En déduire que la probabilité que les codes soient tous différents est inférieure ou égale à $\mathrm{e}^{-\frac{n(n-1)}{2N}}$.
   b. Montrer que, si $n(n-1)>2N\ln(2)$, un doublon a plus d'une chance sur deux de se produire. Quel est le plus petit entier ~n~ qui vérifie cette condition pour des codes à ~4~ chiffres ? à ~6~ chiffres ? Conclure.

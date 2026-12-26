« Il passe un bus toutes les dix minutes en moyenne, donc j'attends cinq minutes en moyenne. » Cela semble évident. Est-ce vrai ? Dans tout l'exercice, un voyageur arrive à l'arrêt sans regarder l'heure et prend le premier bus. Les durées sont en minutes.

1. Les bus sont réguliers : il en passe un toutes les ~10~ minutes. L'attente ~A~ du voyageur suit alors la loi uniforme sur $[0\,;10]$.
   a. Quelle est l'attente moyenne ?
   b. Quelle est la probabilité d'attendre plus de ~7~ minutes ?
2. Les bus sont irréguliers : les intervalles entre deux bus durent tour à tour ~5~ et ~15~ minutes, toujours ~10~ minutes en moyenne. Un cycle dure donc ~20~ minutes : un intervalle court, puis un intervalle long. L'instant d'arrivée ~T~ du voyageur, compté depuis le début d'un cycle, suit la loi uniforme sur $[0\,;20]$.
   a. Quelle est la probabilité d'arriver pendant un intervalle long ?
   b. Quelle est l'attente moyenne d'un voyageur qui arrive pendant un intervalle court ? Pendant un intervalle long ? On admet que l'attente moyenne s'obtient en pondérant ces deux moyennes par leurs probabilités : la calculer.
3. On garde les bus de la question 2). On note ~W~ l'attente du voyageur et $F(t)=P(W\leqslant t)$.
   a. Montrer que $F(t)=\dfrac{t}{10}$ si $0\leqslant t\leqslant 5$, et que $F(t)=\dfrac{5+t}{20}$ si $5\leqslant t\leqslant 15$.
   b. En déduire une densité ~f~ de ~W~ sur $[0\,;15]$. Vérifier que l'aire sous sa courbe vaut ~1~.
   c. Retrouver l'attente moyenne par une intégrale. Calculer $P(W>10)$.
4. Plus généralement, les intervalles durent tour à tour ~10-d~ et ~10+d~ minutes, où ~d~ est un nombre de $[0\,;10]$.
   a. Montrer que l'attente moyenne est $5+\dfrac{d^2}{20}$.
   b. Pour quelle valeur de ~d~ est-elle la plus petite ? Que se passe-t-il pour ~d=10~ ?
   c. On prend ~d=5~. Calculer la longueur moyenne de l'intervalle dans lequel tombe le voyageur. Expliquer le paradoxe.
5. Les bus passent maintenant tout à fait au hasard : la durée entre deux bus suit une loi exponentielle de moyenne ~10~. On note ~Z~ l'attente du voyageur.
   a. Expliquer pourquoi ~Z~ suit la même loi, quel que soit le temps écoulé depuis le dernier bus. Quelle est l'attente moyenne ?
   b. Calculer $P(Z>10)$ et $P(Z>15)$, arrondies à $10^{-4}$.
6. Le même piège ailleurs. Une école a deux classes, l'une de ~10~ élèves, l'autre de ~30~ élèves.
   a. Quel est l'effectif moyen d'une classe ?
   b. On demande à chaque élève l'effectif de sa classe. Quelle est la moyenne des réponses ? Quel est le lien avec les bus ?

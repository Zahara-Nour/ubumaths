L'iode 131 est un élément radioactif utilisé en médecine pour soigner la thyroïde. On étudie un modèle : la durée de vie ~T~ d'un noyau, c'est-à-dire le temps qui passe avant sa désintégration, en jours, suit une loi exponentielle de paramètre $\lambda$.

La **demi-vie** est la durée ~h~ telle que $P(T\leqslant h)=\dfrac{1}{2}$. Pour l'iode 131, on prend ~h=8~ jours. Arrondir les probabilités à $10^{-4}$.

1. Déterminer $\lambda$, puis montrer que $P(T>t)=\left(\dfrac{1}{2}\right)^{t/8}$ pour tout $t\geqslant 0$. Comparer la durée de vie moyenne d'un noyau à la demi-vie. Quelle est la probabilité qu'un noyau vive plus longtemps que la moyenne ?
2. Que penser de ces trois phrases ? Justifier chaque réponse par un calcul.
   a. « Un noyau encore intact après ~24~ jours est usé : il a moins d'une chance sur deux de tenir ~8~ jours de plus. »
   b. « Après deux demi-vies, tout a disparu. »
   c. « La désintégration se fait au hasard : on ne peut pas prévoir combien il restera de noyaux dans un échantillon de ~1000000~ de noyaux après ~8~ jours. » On suppose que les noyaux se désintègrent indépendamment les uns des autres.
3. On note $N(t)$ le nombre moyen de noyaux intacts, à l'instant ~t~, dans un échantillon de ~1000000~ de noyaux. Montrer que ~N~ est solution de l'équation différentielle $y'=-\lambda y$. Un hôpital garde ses déchets contenant de l'iode 131 jusqu'à ce qu'il ne reste, en moyenne, qu'un millième des noyaux : combien de jours faut-il ? Justifier la règle « on attend dix demi-vies », valable pour tous les éléments radioactifs.
4. On simule un échantillon jour par jour : un noyau intact le matin se désintègre dans la journée avec une probabilité ~p~, la même chaque jour.
   a. Calculer ~p~. Quelle est la loi du rang ~K~ du jour où un noyau se désintègre ? Calculer $P(K>8)$.
   b. Écrire un programme Python qui part de ~10000~ noyaux et compte les jours jusqu'à ce qu'il en reste au plus la moitié. Commenter les résultats.

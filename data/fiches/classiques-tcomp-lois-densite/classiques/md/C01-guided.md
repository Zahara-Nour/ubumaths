L'iode 131 est un élément radioactif utilisé en médecine pour soigner la thyroïde. On étudie un modèle : la durée de vie ~T~ d'un noyau, c'est-à-dire le temps qui passe avant sa désintégration, en jours, suit une loi exponentielle de paramètre $\lambda$.

La **demi-vie** est la durée ~h~ telle que $P(T\leqslant h)=\dfrac{1}{2}$. Pour l'iode 131, on prend ~h=8~ jours. Arrondir les probabilités à $10^{-4}$.

1. Le paramètre.
   a. Montrer que $h=\dfrac{\ln(2)}{\lambda}$. En déduire la valeur exacte de $\lambda$ pour l'iode 131, puis son arrondi à $10^{-4}$.
   b. Montrer que, pour tout $t\geqslant 0$, $P(T>t)=\left(\dfrac{1}{2}\right)^{t/8}$.
2. La durée de vie moyenne.
   a. Calculer $E(T)$ et l'arrondir au dixième. La comparer à la demi-vie.
   b. Calculer la probabilité qu'un noyau vive plus longtemps que la moyenne. Comment expliquer que ce ne soit pas une chance sur deux ?
3. Un noyau vieillit-il ?
   a. Calculer $P(T>24)$.
   b. Un noyau est encore intact après ~24~ jours. Quelle est la probabilité qu'il le soit encore ~8~ jours plus tard ?
   c. « Après deux demi-vies, tout a disparu. » Que penser de cette phrase ?
4. Un échantillon contient ~1000000~ de noyaux, qui se désintègrent indépendamment les uns des autres.
   a. On note ~R~ le nombre de noyaux intacts après ~8~ jours. Donner la loi de ~R~, son espérance et son écart type. Quel pourcentage de l'espérance l'écart type représente-t-il ?
   b. Que peut-on prévoir pour un seul noyau ? Et pour l'échantillon ?
   c. On note $N(t)$ le nombre moyen de noyaux intacts à l'instant ~t~. Exprimer $N(t)$ en fonction de $\lambda$ et de ~t~, puis montrer que ~N~ est solution de l'équation différentielle $y'=-\lambda y$.
5. Un hôpital garde ses déchets contenant de l'iode 131 jusqu'à ce qu'il ne reste, en moyenne, qu'un millième des noyaux.
   a. Combien de jours faut-il les garder ? Arrondir au dixième.
   b. Une règle dit : « On attend dix demi-vies. » Expliquer pourquoi elle convient à tous les éléments radioactifs.
6. On simule l'échantillon jour par jour. Un noyau intact le matin se désintègre dans la journée avec une probabilité ~p~, la même chaque jour.
   a. Expliquer pourquoi $p=P(T\leqslant 1)$, puis calculer ~p~.
   b. On note ~K~ le rang du jour où un noyau se désintègre. Donner la loi de ~K~ et calculer $P(K>8)$.
   c. Écrire une fonction Python `demi_vie(n)` qui part de ~n~ noyaux intacts et renvoie le nombre de jours écoulés quand il en reste au plus la moitié. Quels résultats obtient-on pour ~n=10000~ ?

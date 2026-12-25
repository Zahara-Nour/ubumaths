Ce problème, inspiré d'une émission de télévision américaine, a été posé en 1975 par le statisticien Steve Selvin. Il est célèbre depuis 1990.

Il y a trois portes. Une voiture est placée au hasard derrière l'une d'elles, et une chèvre derrière chacune des deux autres. On choisit la porte 1. L'animateur sait où est la voiture. Il ouvre une autre porte et montre une chèvre ; s'il a le choix entre deux portes, il en prend une au hasard. Il propose alors de garder la porte 1 ou de changer pour l'autre porte fermée. On gagne si la voiture est derrière la porte finalement choisie.

Pour lire une probabilité sur un arbre, on rappelle que chaque chemin est une issue : la probabilité d'un évènement est la somme des probabilités des chemins qui le réalisent.

1. A-t-on intérêt à changer ? Répondre en raisonnant avant l'ouverture. Puis supposer que l'animateur a ouvert la porte 3 et vérifier avec un arbre pondéré et des probabilités conditionnelles.
2. Écrire en Python une fonction `partie(changer)` qui simule une partie et renvoie ~1~ si on gagne, ~0~ sinon. On change de porte si `changer` vaut `True`. Comment l'utiliser pour comparer les deux stratégies ?
3. L'animateur distrait ne sait plus où est la voiture. Il ouvre au hasard l'une des portes 2 et 3 et, par chance, montre une chèvre. A-t-on encore intérêt à changer ? Expliquer la différence avec la question 1).
4. L'animateur sait de nouveau où est la voiture, mais il y a ~100~ portes. On en choisit une, et il en ouvre ~98~ autres, toutes avec une chèvre. Calculer la probabilité de gagner en gardant, puis en changeant. Généraliser à ~n~ portes, où ~n>=3~.

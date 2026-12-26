Chaque paquet de céréales contient une vignette, choisie au hasard parmi ~6~ modèles. Tous les modèles sont aussi probables, et le contenu d'un paquet ne dépend pas de celui des autres. Un collectionneur ouvre ses paquets un par un. Combien doit-il en ouvrir, en moyenne, pour avoir les ~6~ modèles ?

Arrondir les probabilités à $10^{-4}$.

1. Il a déjà ~4~ modèles différents. On note ~X~ le nombre de paquets à ouvrir jusqu'à obtenir un modèle nouveau.
   a. Justifier que ~X~ suit une loi géométrique et préciser son paramètre.
   b. Calculer $P(X=2)$ et $P(X>5)$.
   c. Calculer $E(X)$ et interpréter le résultat.
2. La collection complète. On admet que l'espérance d'une somme est la somme des espérances.
   a. Il a déjà ~i~ modèles différents, où ~i~ est un entier compris entre ~0~ et ~5~. Exprimer en fonction de ~i~ le nombre moyen de paquets à ouvrir jusqu'à obtenir un modèle nouveau.
   b. Il part maintenant de zéro. On note ~N~ le nombre total de paquets ouverts pour avoir les ~6~ modèles. Calculer $E(N)$.
   c. Comparer le nombre moyen de paquets nécessaires pour les trois premiers modèles et pour les trois derniers.
3. Il ne lui manque plus qu'un modèle. On note ~Y~ le nombre de paquets à ouvrir, à partir de ce moment, jusqu'à le trouver. Il vient d'en ouvrir ~10~, sans succès, et se dit : « Il finira bien par arriver bientôt. »
   a. Calculer la probabilité qu'il lui faille encore plus de ~6~ paquets.
   b. Combien de paquets doit-il encore ouvrir, en moyenne ? Que penser de sa phrase ?
4. Un grand album contient ~n~ vignettes différentes. On les achète une par une, au hasard, toujours avec les mêmes hypothèses.
   a. Exprimer en fonction de ~n~ le nombre moyen d'achats nécessaires pour compléter l'album. Mettre ~n~ en facteur.
   b. Écrire une fonction Python `moyenne(n)` qui renvoie ce nombre. La tester avec ~n=6~, puis l'utiliser pour ~n=50~, ~n=100~ et ~n=660~.
   c. L'album a ~660~ vignettes. Combien d'achats faut-il en moyenne pour les ~50~ dernières ? Pour la première moitié de l'album ? Quel conseil donner au collectionneur ?
5. Une simulation, si l'on dispose de Python.
   a. Écrire une fonction `collection(n)` qui simule une collection complète de ~n~ modèles et renvoie le nombre de paquets ouverts. Après `from random import randint`, l'instruction `randint(1, n)` renvoie un entier au hasard entre ~1~ et ~n~.
   b. Calculer la moyenne obtenue sur ~10000~ collections de ~6~ modèles. La comparer au résultat de la question 2) b).

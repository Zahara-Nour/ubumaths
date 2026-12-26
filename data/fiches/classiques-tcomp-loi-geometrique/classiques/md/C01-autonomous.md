Chaque paquet de céréales contient une vignette, choisie au hasard parmi ~6~ modèles. Tous les modèles sont aussi probables, et le contenu d'un paquet ne dépend pas de celui des autres. Un collectionneur ouvre ses paquets un par un.

On admet que l'espérance d'une somme est la somme des espérances. Arrondir les probabilités à $10^{-4}$.

1. Combien de paquets doit-il ouvrir, en moyenne, pour avoir les ~6~ modèles ? Comparer le nombre moyen de paquets nécessaires pour les trois premiers modèles et pour les trois derniers. On pourra étudier le nombre de paquets à ouvrir quand il a déjà ~i~ modèles différents, jusqu'à en obtenir un nouveau.
2. Il ne lui manque plus qu'un modèle. Depuis ce moment, il a ouvert ~10~ paquets sans le trouver, et se dit : « Il finira bien par arriver bientôt. » Que penser de sa phrase ? Calculer la probabilité qu'il lui faille encore plus de ~6~ paquets, puis le nombre moyen de paquets qu'il doit encore ouvrir.
3. Un album contient ~660~ vignettes différentes, achetées une par une avec les mêmes hypothèses. À l'aide d'un programme en Python, calculer le nombre moyen d'achats nécessaires pour le compléter, puis la part de ces achats qui sert à trouver les ~50~ dernières vignettes. Quel conseil donner au collectionneur ?
4. Vérifier le résultat de la question 1) par une simulation de ~10000~ collections. Après `from random import randint`, l'instruction Python `randint(1, 6)` renvoie un entier au hasard entre ~1~ et ~6~.

En Python, après `from random import random`, l'instruction `random()` renvoie un nombre au hasard, supérieur ou égal à ~0~ et strictement inférieur à ~1~. On admet qu'elle imite une variable aléatoire ~U~ qui suit la loi uniforme sur $[0\,;1[$. Comment fabriquer d'autres hasards à partir d'elle ?

Dans un standard téléphonique, la durée ~X~ entre deux appels, en minutes, suit la loi exponentielle de paramètre ~0.2~. On note $F(t)=P(X\leqslant t)$. Voici la courbe de ~F~.

```courbe
x: 0 ; 20
y: 0 ; 1.1
grille: 2 ; 0.1
axes: x = t (min) ; y = u
F(x) = 1-exp(-0.2*x)   bleu   nom=F
taille: moyenne
description: La courbe de la fonction de répartition F pour t entre 0 et 20 minutes. Elle part de l'origine, monte de moins en moins vite et se rapproche de la hauteur 1.
```

L'idée : on tire au hasard une ordonnée ~u~, avec $0\leqslant u<1$, et on prend l'abscisse ~t~ du point de la courbe qui a cette ordonnée.

1. Exprimer ~t~ en fonction de ~u~. Calculer ~t~ pour ~u=0.5~ et pour ~u=0.9~, arrondis à $10^{-2}$, et les contrôler sur la courbe.
2. On pose $Y=-5\ln(1-U)$. Démontrer que ~Y~ suit la même loi que ~X~. En Python, `log` est le logarithme népérien : peut-on écrire `log(random())` au lieu de `log(1 - random())` ?
3. Écrire un programme Python qui simule ~10000~ durées entre deux appels. Il calcule leur moyenne et la fréquence de celles qui dépassent ~5~ minutes. Simuler ensuite le nombre d'appels reçus pendant une heure et calculer sa moyenne sur ~10000~ heures. Comparer chaque résultat à la valeur attendue.
4. On veut simuler la loi de densité $g(t)=2t$ sur $[0\,;1]$. Deux élèves proposent chacun une recette : la racine carrée d'un `random()`, ou le plus grand de deux `random()` indépendants. Vérifier que ~g~ est une densité, montrer que les deux recettes conviennent, puis calculer l'espérance de cette loi.

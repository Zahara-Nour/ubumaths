En Python, après `from random import random`, l'instruction `random()` renvoie un nombre au hasard, supérieur ou égal à ~0~ et strictement inférieur à ~1~. On admet qu'elle imite une variable aléatoire ~U~ qui suit la loi uniforme sur $[0\,;1[$. Comment fabriquer d'autres hasards à partir d'elle ?

Dans un standard téléphonique, la durée ~X~ entre deux appels, en minutes, suit la loi exponentielle de paramètre ~0.2~. On veut simuler cette durée.

1. Pour s'échauffer.
   a. Calculer $P(U\leqslant 0.3)$. Comment simuler, avec `random()`, une épreuve de Bernoulli de paramètre ~0.3~ ?
   b. L'instruction `int(6 * random()) + 1` imite un dé équilibré. Expliquer pourquoi. (Pour un nombre positif, `int` supprime les chiffres après la virgule.)
2. On note $F(t)=P(X\leqslant t)$. Voici la courbe de ~F~.

   ```courbe
   x: 0 ; 20
   y: 0 ; 1.1
   grille: 2 ; 0.1
   axes: x = t (min) ; y = u
   F(x) = 1-exp(-0.2*x)   bleu   nom=F
   taille: moyenne
   description: La courbe de la fonction de répartition F pour t entre 0 et 20 minutes. Elle part de l'origine, monte de moins en moins vite et se rapproche de la hauteur 1.
   ```

   a. Calculer $E(X)$, puis exprimer $F(t)$ pour $t\geqslant 0$.
   b. L'idée : on tire au hasard une ordonnée ~u~, avec $0\leqslant u<1$, et on prend l'abscisse ~t~ du point de la courbe qui a cette ordonnée. Résoudre l'équation $F(t)=u$.
   c. Calculer ~t~ pour ~u=0.5~, puis pour ~u=0.9~. Donner les valeurs exactes et les arrondis à $10^{-2}$. Les contrôler sur la courbe.
3. La preuve. On pose $Y=-5\ln(1-U)$.
   a. Soit $t\geqslant 0$. Montrer que $Y\leqslant t$ équivaut à $U\leqslant 1-\mathrm{e}^{-0.2t}$.
   b. En déduire la loi de ~Y~.
   c. En Python, `log` est le logarithme népérien. Quelqu'un remplace `log(1 - random())` par `log(random())`. Montrer que ~1-U~ suit aussi une loi uniforme. Quel est pourtant le risque ?
4. En Python.
   a. Écrire une fonction `duree()` qui simule ~X~, puis calculer la moyenne de ~10000~ durées. À quelle valeur la comparer ?
   b. Calculer la fréquence des durées de plus de ~5~ minutes. La comparer à la probabilité, arrondie à $10^{-4}$.
   c. Écrire une fonction `appels()` qui simule le nombre d'appels reçus pendant une heure : on additionne des durées tant que leur somme ne dépasse pas ~60~. Calculer la moyenne sur ~10000~ heures. Ce résultat était-il prévisible ?
5. D'autres lois. On considère la fonction ~g~ définie sur $[0\,;1]$ par $g(t)=2t$.
   a. Montrer que ~g~ est une densité de probabilité. Déterminer sa fonction de répartition ~G~ sur $[0\,;1]$.
   b. Montrer que $Z=\sqrt{U}$ suit la loi de densité ~g~.
   c. Calculer $E(Z)$.
   d. On appelle `random()` deux fois, de façon indépendante, et on note ~M~ le plus grand des deux nombres obtenus. Montrer que ~M~ suit la même loi que ~Z~.

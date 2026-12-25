En 1973, le statisticien Francis Anscombe a publié quatre séries de onze points. On les appelle le **quartet d'Anscombe**. Les séries I, II et III ont les mêmes abscisses ~x~ ; leurs ordonnées sont $y_1$, $y_2$ et $y_3$. La série IV a pour abscisses $x_4$ et pour ordonnées $y_4$.

| $x$ | $y_1$ | $y_2$ | $y_3$ | $x_4$ | $y_4$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | $8.04$ | $9.14$ | $7.46$ | $8$ | $6.58$ |
| $8$ | $6.95$ | $8.14$ | $6.77$ | $8$ | $5.76$ |
| $13$ | $7.58$ | $8.74$ | $12.74$ | $8$ | $7.71$ |
| $9$ | $8.81$ | $8.77$ | $7.11$ | $8$ | $8.84$ |
| $11$ | $8.33$ | $9.26$ | $7.81$ | $8$ | $8.47$ |
| $14$ | $9.96$ | $8.10$ | $8.84$ | $8$ | $7.04$ |
| $6$ | $7.24$ | $6.13$ | $6.08$ | $8$ | $5.25$ |
| $4$ | $4.26$ | $3.10$ | $5.39$ | $19$ | $12.50$ |
| $12$ | $10.84$ | $9.13$ | $8.15$ | $8$ | $5.56$ |
| $7$ | $4.82$ | $7.26$ | $6.42$ | $8$ | $7.91$ |
| $5$ | $5.68$ | $4.74$ | $5.73$ | $8$ | $6.89$ |

Rappel : l'écart type est la racine carrée de la moyenne des carrés des écarts à la moyenne.

1. Les abscisses, à la main.
   a. Calculer la moyenne de la série ~x~.
   b. Calculer la somme des carrés des écarts à la moyenne, puis l'écart type de la série ~x~. Donner la valeur exacte, puis l'arrondi au centième.
   c. Calculer de même la moyenne et l'écart type de la série $x_4$.
   d. Déterminer la médiane de chacune des deux séries. Ces deux séries se ressemblent-elles ?
2. Les ordonnées, avec une machine. Dans la fonction Python ci-dessous, `serie` est une série de nombres, `len(serie)` est son effectif et `sum(serie)` est la somme de ses valeurs. La boucle `for v in serie` prend les valeurs de la série l'une après l'autre.

   ```python
   from math import sqrt

   def ecart_type(serie):
       m = sum(serie) / len(serie)
       s = 0
       for v in serie:
           s = s + (v - m) ** 2
       return sqrt(s / len(serie))
   ```

   a. Que calcule la ligne `m = ...` ? Que contient `s` à la fin de la boucle ? Que calcule la dernière ligne ?
   b. Que renvoie la fonction pour la série ~x~, au centième ?
   c. À la calculatrice, donner la moyenne et l'écart type de $y_1$, $y_2$, $y_3$ et $y_4$, arrondis au centième. Que remarque-t-on ?
   d. Déterminer la médiane de $y_1$, $y_2$, $y_3$ et $y_4$. Peut-on deviner la forme des séries avec ces nombres ?
3. Dessiner. Un **nuage de points** est un graphique où chaque couple $(x\,;y)$ de la série est représenté par un point.
   a. Tracer quatre repères, un par série : ~x~ va de ~0~ à ~20~ et ~y~ de ~0~ à ~14~. Dans chacun, placer les onze points. On pourra utiliser un tableur.
   b. Dans chaque repère, tracer la droite d'équation ~y=0.5x+3~.
   c. Décrire en une phrase la forme de chaque nuage.
4. Le rôle d'un seul point.
   a. Dans la série III, on retire le point $(13\,;12.74)$. Calculer la moyenne et l'écart type des dix ordonnées qui restent, arrondis au centième. Comparer avec la question 2) c).
   b. On considère la droite d'équation ~y=0.345x+4.01~. Calculer ~y~ pour ~x=4~, ~x=9~ et ~x=14~. Comparer avec les points de la série III.
   c. Dans la série IV, on retire le point $(19\,;12.50)$. Quel est l'écart type des dix abscisses qui restent ? Quelle est la moyenne des dix ordonnées, arrondie au centième ?
5. Fabriquer des séries qui se ressemblent. La série P est ~9~ ; ~9~ ; ~9~ ; ~11~ ; ~11~ ; ~11~. La série Q est ~9~ ; ~9~ ; ~10~ ; ~10~ ; ~10~ ; ~12~.
   a. Calculer la moyenne, la médiane, l'écart type et l'étendue de chaque série.
   b. On remplace chaque valeur ~v~ par ~3v-18~. Écrire les deux nouvelles séries. Calculer leur moyenne et leur écart type.
   c. Expliquer ces résultats à partir de la moyenne et de l'écart type de départ.
   d. On remplace maintenant chaque valeur ~v~ de départ par ~av+b~, avec ~a>0~. Trouver ~a~ et ~b~ pour que la moyenne soit ~100~ et l'écart type ~15~.
   e. Que faut-il toujours faire avant de comparer deux séries par leur moyenne et leur écart type ?

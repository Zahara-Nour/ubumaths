La courbe d'une fonction convexe est sous ses cordes : c'est une propriété de **deux** points de la courbe. Que devient-elle avec ~n~ points ? L'inégalité obtenue porte le nom du mathématicien danois Johan Jensen.

**Définition.** On considère des nombres $x_1, x_2, \ldots, x_n$ et des **poids** $p_1, p_2, \ldots, p_n$, positifs ou nuls, dont la somme est égale à ~1~. La **moyenne pondérée** des nombres ~x_i~ par les poids ~p_i~ est :

$$m=p_1x_1+p_2x_2+\ldots+p_nx_n$$

Par exemple, un élève a ~8~ (coefficient ~1~) et ~16~ (coefficient ~3~). Les poids sont $\dfrac{1}{4}$ et $\dfrac{3}{4}$, et sa moyenne est $\dfrac{1}{4}\times8+\dfrac{3}{4}\times16=14$. Si tous les poids sont égaux à $\dfrac{1}{n}$, on retrouve la moyenne habituelle.

1. **L'inégalité de Jensen.** Soit ~f~ une fonction deux fois dérivable sur un intervalle ouvert ~I~, telle que $f''(x)\geqslant0$ pour tout ~x~ de ~I~. Soit $x_1, x_2, \ldots, x_n$ des nombres de ~I~, et ~m~ leur moyenne pondérée par des poids $p_1, p_2, \ldots, p_n$. Justifier que ~m~ appartient à ~I~, puis démontrer que :

   $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

   Autrement dit, l'image de la moyenne est inférieure ou égale à la moyenne des images. On pourra utiliser la tangente à la courbe de ~f~ au point d'abscisse ~m~.
2. **Des vitesses.** Un train parcourt trois étapes de ~60~ km, aux vitesses de ~60~, ~90~ et ~180~ km/h. Comparer sa vitesse moyenne sur tout le trajet et la moyenne des trois vitesses. Démontrer que le résultat de cette comparaison est général : pour ~n~ étapes de même longueur, parcourues aux vitesses strictement positives $v_1, v_2, \ldots, v_n$, la vitesse moyenne sur tout le trajet est toujours inférieure ou égale à la moyenne des vitesses.
3. **Une ficelle.** On coupe une ficelle de longueur ~L~ en ~n~ morceaux. Avec chaque morceau, on forme le contour d'un carré. Quelle est la plus petite valeur possible de la somme des aires des ~n~ carrés ? Pour quels découpages est-elle atteinte ? Pour cette dernière question, on pourra calculer ~x^2-(2qx-q^2)~, où ~q~ est la longueur moyenne d'un morceau.

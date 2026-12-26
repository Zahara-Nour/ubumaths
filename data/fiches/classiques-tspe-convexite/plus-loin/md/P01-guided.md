La courbe d'une fonction convexe est sous ses cordes : c'est une propriété de **deux** points de la courbe. Que devient-elle avec trois points, dix points, ~n~ points ? L'inégalité obtenue porte le nom du mathématicien danois Johan Jensen.

**Définition.** On considère des nombres $x_1, x_2, \ldots, x_n$ et des **poids** $p_1, p_2, \ldots, p_n$, positifs ou nuls, dont la somme est égale à ~1~. La **moyenne pondérée** des nombres ~x_i~ par les poids ~p_i~ est :

$$m=p_1x_1+p_2x_2+\ldots+p_nx_n$$

Par exemple, un élève a ~8~ (coefficient ~1~) et ~16~ (coefficient ~3~). Les poids sont $\dfrac{1}{4}$ et $\dfrac{3}{4}$, et sa moyenne est $\dfrac{1}{4}\times8+\dfrac{3}{4}\times16=14$. Si tous les poids sont égaux à $\dfrac{1}{n}$, on retrouve la moyenne habituelle.

1. **Deux points.** Soit ~f~ une fonction convexe sur un intervalle ~I~. Soit ~a~ et ~b~ deux nombres de ~I~, avec ~a<b~, et ~t~ un nombre de l'intervalle $[0\,;1]$. On pose ~m=(1-t)a+tb~. On note ~A~ et ~B~ les points de la courbe de ~f~ d'abscisses ~a~ et ~b~.
   a. Justifier que ~m~ est une moyenne pondérée de ~a~ et ~b~. Exprimer ~m-a~ et ~b-m~ en fonction de ~t~, ~a~ et ~b~, puis en déduire que $a\leqslant m\leqslant b$.
   b. Démontrer que le point de la corde $[AB]$ d'abscisse ~m~ a pour ordonnée ~(1-t)f(a)+tf(b)~.
   c. En déduire que :

      $$f\left((1-t)a+tb\right)\leqslant(1-t)f(a)+tf(b)$$

2. **Trois points.** Sur la parabole d'équation ~y=x^2~, on place les points $A(-1\,;1)$, $B(1\,;1)$ et $C(2\,;4)$. On leur donne les poids $\dfrac{1}{4}$, $\dfrac{1}{4}$ et $\dfrac{1}{2}$.
   a. Calculer la moyenne pondérée des trois abscisses, puis celle des trois ordonnées.
   b. On note ~G~ le point qui a ces deux moyennes pour coordonnées. Tracer la parabole, le triangle ~ABC~ et le point ~G~. Le point ~G~ est-il au-dessus ou au-dessous de la parabole ?
3. **Le cas général.** Soit ~f~ une fonction deux fois dérivable sur un intervalle ouvert ~I~, telle que $f''(x)\geqslant0$ pour tout ~x~ de ~I~. Soit $x_1, x_2, \ldots, x_n$ des nombres de ~I~, et ~m~ leur moyenne pondérée par des poids $p_1, p_2, \ldots, p_n$.
   a. On note ~c~ le plus petit des nombres ~x_i~ et ~d~ le plus grand. Démontrer que $c\leqslant m\leqslant d$. Pourquoi ~m~ appartient-il à ~I~ ?
   b. Écrire une équation de la tangente à la courbe de ~f~ au point d'abscisse ~m~. En déduire que, pour chaque nombre ~x_i~ :

      $$f(x_i)\geqslant f(m)+f'(m)(x_i-m)$$

   c. Multiplier chacune de ces ~n~ inégalités par son poids ~p_i~, puis les additionner membre à membre. Que devient la partie qui contient ~f'(m)~ ? Conclure que :

      $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

   d. Que devient cette inégalité si $f''(x)\leqslant0$ pour tout ~x~ de ~I~ ? On pourra considérer la fonction ~-f~.

   L'inégalité de la question 3) c) est l'**inégalité de Jensen** : pour une fonction convexe, l'image de la moyenne est inférieure ou égale à la moyenne des images.
4. **Avec une variable aléatoire.** Soit ~X~ une variable aléatoire qui prend les valeurs $x_1, x_2, \ldots, x_n$ avec les probabilités $p_1, p_2, \ldots, p_n$. Ces probabilités sont positives et leur somme est ~1~ : ce sont des poids, et la moyenne pondérée ~m~ est l'espérance ~E(X)~.

   On note ~f(X)~ la variable aléatoire qui vaut ~f(x_i)~ lorsque ~X~ vaut ~x_i~. Son espérance se calcule avec les mêmes probabilités :

   $$E(f(X))=p_1f(x_1)+\ldots+p_nf(x_n)$$

   Par exemple, si ~X~ prend les valeurs ~-1~, ~1~ et ~3~ avec les probabilités $\dfrac{1}{4}$, $\dfrac{1}{4}$ et $\dfrac{1}{2}$, alors :

   $$E(X^2)=\dfrac{1}{4}\times1+\dfrac{1}{4}\times1+\dfrac{1}{2}\times9=5$$

   Les valeurs ~-1~ et ~1~ ont le même carré : ~X^2~ vaut ~1~ avec la probabilité $\dfrac{1}{4}+\dfrac{1}{4}=\dfrac{1}{2}$, et le résultat est le même.
   a. Écrire l'inégalité de Jensen avec ~E(X)~ et ~E(f(X))~.
   b. Que donne-t-elle pour la fonction carré ?
   c. Rappel : la variance de ~X~ est $V(X)=p_1(x_1-m)^2+\ldots+p_n(x_n-m)^2$. En développant chaque carré, démontrer que ~V(X)=E(X^2)-(E(X))^2~. Quel lien y a-t-il avec la question 4) b) ?
5. **Des vitesses.**
   a. Un train parcourt trois étapes de ~60~ km, aux vitesses de ~60~, ~90~ et ~180~ km/h. Calculer la durée totale, puis la vitesse moyenne sur tout le trajet. La comparer à la moyenne des trois vitesses.
   b. On parcourt maintenant ~n~ étapes de même longueur ~D~, aux vitesses strictement positives $v_1, v_2, \ldots, v_n$. On note ~w~ la vitesse moyenne sur tout le trajet. Démontrer que :

      $$\dfrac{1}{w}=\dfrac{1}{n}\left(\dfrac{1}{v_1}+\dfrac{1}{v_2}+\ldots+\dfrac{1}{v_n}\right)$$

   c. Appliquer l'inégalité de Jensen à la fonction inverse sur $]0\,;+\infty[$ pour démontrer que ~w~ est toujours inférieure ou égale à la moyenne des vitesses.
6. **Une ficelle.** On coupe une ficelle de longueur ~L~ en ~n~ morceaux, de longueurs $\ell_1, \ell_2, \ldots, \ell_n$. Avec chaque morceau, on forme le contour d'un carré. On note ~S~ la somme des aires des ~n~ carrés.
   a. Exprimer ~S~ en fonction des longueurs $\ell_i$, puis démontrer que $S\geqslant\dfrac{L^2}{16n}$.
   b. On pose $q=\dfrac{L}{n}$. Développer $(\ell_i-q)^2$, additionner les ~n~ égalités obtenues et en déduire que :

      $$S=\dfrac{L^2}{16n}+\dfrac{(\ell_1-q)^2+\ldots+(\ell_n-q)^2}{16}$$

      Comment faut-il couper la ficelle pour que l'aire totale soit la plus petite possible ?
7. **Des racines carrées.** Démontrer que, pour tous nombres strictement positifs $x_1, x_2, \ldots, x_n$, la moyenne de leurs racines carrées est inférieure ou égale à la racine carrée de leur moyenne. Vérifier avec les deux nombres ~1~ et ~49~.

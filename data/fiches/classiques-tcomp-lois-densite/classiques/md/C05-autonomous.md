On casse au hasard, en trois morceaux, un bâton de ~1~ mètre. Peut-on former un triangle avec les trois morceaux ? La réponse dépend de la façon de casser le bâton.

On rappelle que trois morceaux forment un triangle si et seulement si le plus long est plus court que la somme des deux autres. Quand il y a égalité, le triangle est aplati : on admet que ce cas a une probabilité nulle. Les longueurs sont en mètres.

1. Montrer que les trois morceaux forment un triangle si et seulement si chacun mesure moins de ~0.5~.
2. Première façon de casser : on choisit deux points de cassure au hasard. On note ~X~ et ~Y~ leurs distances à l'extrémité gauche. ~X~ et ~Y~ sont indépendantes et suivent la loi uniforme sur $[0\,;1]$. Le point $M(X\,;Y)$ est alors un point au hasard dans le carré ci-dessous.

   ```figure
   fenetre: -0.17 ; 1.12 ; -0.19 ; 1.12
   taille: moyenne
   description: Un carré vide de côté 1, quadrillé de 0.1 en 0.1. En abscisse, la première cassure X ; en ordonnée, la seconde cassure Y.
   ---
   pour i de 1 a 9:
       segment(point(0.1*i, 0, visible=faux), point(0.1*i, 1, visible=faux), couleur="gris", epaisseur=0.5)
       segment(point(0, 0.1*i, visible=faux), point(1, 0.1*i, visible=faux), couleur="gris", epaisseur=0.5)
   polygone(point(0, 0, visible=faux), point(1, 0, visible=faux), point(1, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=2)
   texte(0, -0.06, "0", couleur="noir")
   texte(0.5, -0.06, "0.5", couleur="noir")
   texte(1, -0.06, "1", couleur="noir")
   texte(-0.08, 0.5, "0.5", couleur="noir")
   texte(-0.08, 1, "1", couleur="noir")
   texte(0.5, -0.14, "X", couleur="noir")
   texte(0, 1.07, "Y", couleur="noir")
   ```

   On admet que la probabilité que ~M~ tombe dans une partie du carré est égale à l'aire de cette partie divisée par l'aire du carré. Reproduire le carré, y colorier la partie qui permet de former un triangle, puis calculer la probabilité de cet évènement. On pourra commencer par le cas ~X<Y~.
3. Seconde façon de casser : on choisit un premier point de cassure ~X~, de loi uniforme sur $[0\,;1]$, puis on casse le plus long des deux morceaux obtenus en un point choisi au hasard, de façon uniforme, sur ce morceau.
   a. On note ~L~ la longueur du plus long morceau, avant de le casser. Déterminer $P(L\leqslant t)$ pour ~t~ dans $\left[\dfrac{1}{2}\,;1\right]$. En déduire la loi de ~L~ et sa densité ~f~.
   b. On suppose que ce morceau mesure ~t~, avec $\dfrac{1}{2}<t<1$. Montrer que la probabilité de former alors un triangle est $q(t)=\dfrac{1-t}{t}$.
   c. On admet que la probabilité cherchée est $\displaystyle\int_{1/2}^1 q(t)\times f(t)\,\mathrm{d}t$ : chaque longueur ~t~ compte selon la densité de ~L~. La calculer.
4. Écrire un programme Python qui simule ~100000~ fois chaque façon de casser le bâton et affiche les deux fréquences des triangles. Après `from random import random`, l'instruction `random()` imite la loi uniforme entre ~0~ et ~1~. Conclure : que manque-t-il à la question « on casse un bâton au hasard, peut-on former un triangle ? »

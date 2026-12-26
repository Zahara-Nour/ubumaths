On casse au hasard, en trois morceaux, un bâton de ~1~ mètre. Peut-on former un triangle avec les trois morceaux ? La réponse dépend de la façon de casser le bâton.

On rappelle que trois morceaux forment un triangle si et seulement si le plus long est plus court que la somme des deux autres. Quand il y a égalité, le triangle est aplati : on admet que ce cas a une probabilité nulle. Les longueurs sont en mètres.

1. La condition.
   a. Le bâton est cassé à ~0.2~ et à ~0.6~ de son extrémité gauche. Quelles sont les longueurs des morceaux ? Forment-ils un triangle ? Même question pour des cassures à ~0.1~ et à ~0.3~.
   b. Montrer que les trois morceaux forment un triangle si et seulement si chacun mesure moins de ~0.5~.
2. Première façon de casser : on choisit deux points de cassure au hasard. On note ~X~ et ~Y~ leurs distances à l'extrémité gauche. ~X~ et ~Y~ sont indépendantes et suivent la loi uniforme sur $[0\,;1]$.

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

   a. On suppose ~X<Y~. Exprimer les longueurs des trois morceaux en fonction de ~X~ et de ~Y~. En déduire trois inégalités qui traduisent la condition de la question 1) b).
   b. Le point $M(X\,;Y)$ est un point au hasard dans le carré. Reproduire ce carré et y colorier les points tels que ~X<Y~ qui conviennent. Compléter avec les points tels que ~Y<X~.
   c. On admet que la probabilité que ~M~ tombe dans une partie du carré est égale à l'aire de cette partie divisée par l'aire du carré. Calculer la probabilité de former un triangle.
3. Seconde façon de casser : on choisit un premier point de cassure ~X~, de loi uniforme sur $[0\,;1]$, puis on casse au hasard le plus long des deux morceaux obtenus. On note ~L~ la longueur de ce plus long morceau, avant de le casser.
   a. Soit ~t~ un nombre de $\left[\dfrac{1}{2}\,;1\right]$. Montrer que $L\leqslant t$ équivaut à $1-t\leqslant X\leqslant t$. En déduire $P(L\leqslant t)$.
   b. Montrer que ~L~ suit une loi uniforme. Donner sa densité ~f~ et son espérance.
4. On suppose que le plus long morceau mesure ~t~, avec $\dfrac{1}{2}<t<1$. On le casse à la distance ~C~ d'une de ses extrémités, où ~C~ suit la loi uniforme sur $[0\,;t]$. On note $q(t)$ la probabilité de former alors un triangle.
   a. Montrer que les trois morceaux forment un triangle si et seulement si $t-\dfrac{1}{2}<C<\dfrac{1}{2}$. En déduire que $q(t)=\dfrac{1-t}{t}$.
   b. Calculer $q(0.6)$ et $q(0.9)$. Commenter.
5. On admet que la probabilité de former un triangle avec la seconde façon de casser est $\displaystyle\int_{1/2}^1 q(t)\times f(t)\,\mathrm{d}t$ : chaque longueur ~t~ compte selon la densité de ~L~.
   a. Calculer cette intégrale. Donner la valeur exacte, puis l'arrondi à $10^{-4}$.
   b. Comparer les deux façons de casser. Pourquoi la seconde est-elle plus favorable ?
6. On vérifie par une simulation. En Python, après `from random import random`, l'instruction `random()` imite la loi uniforme entre ~0~ et ~1~.
   a. Écrire deux fonctions `methode1()` et `methode2()` qui simulent chacune une façon de casser le bâton. Elles renvoient `True` si les morceaux forment un triangle et `False` sinon.
   b. Calculer la fréquence des triangles sur ~100000~ essais, pour chaque méthode. Comparer aux probabilités.

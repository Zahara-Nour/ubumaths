L'idée est de traduire chaque renseignement par une équation de droite : la solution est le point commun aux deux droites.

1. On note ~x~ le nombre de faisans et ~y~ le nombre de lapins. Les têtes donnent ~x+y=35~, donc ~y=-x+35~. Les pattes donnent ~2x+4y=94~, donc ~y=-0.5x+23.5~.

   Les pentes ~-1~ et ~-0.5~ sont différentes : les deux droites sont sécantes. Elles ont un seul point commun.

   On note $d$ la droite des têtes et $m$ celle des pattes.

   ```courbe
   x: 0 ; 50
   y: 0 ; 40
   grille: 5 ; 5
   axes: x = x (faisans) ; y = y (lapins)
   f(x) = -x+35 sur [0 ; 35]   bleu   nom=d
   g(x) = -0.5*x+23.5 sur [0 ; 35]   orange   nom=m
   points: I(23 ; 12)
   taille: moyenne
   description: La droite d des têtes, qui part du point (0 ; 35), et la droite m des pattes, qui part du point (0 ; 23.5). Elles se coupent au point I de coordonnées (23 ; 12).
   ```

   On lit que les droites se coupent à peu près au point $(23\,;12)$. Par le calcul :

   $$\begin{align*} -x+35 &= -0.5x+23.5 \\ 11.5 &= 0.5x \\ x &= 23 \end{align*}$$

   Alors ~y=-23+35=12~. On vérifie : ~23+12=35~ têtes et ~2*23+4*12=46+48=94~ pattes.

   **La cage contient ~23~ faisans et ~12~ lapins.**

2. On imagine que chaque animal lève la moitié de ses pattes. Il reste au sol la moitié des pattes : une par faisan et deux par lapin. On enlève une patte par tête. Il ne reste rien pour les faisans, et une patte pour chaque lapin. **Le résultat est donc toujours le nombre de lapins.** Ici, ~47-35=12~.

   On le voit aussi avec les équations. S'il y a ~t~ têtes et ~p~ pattes, alors ~x+y=t~ et ~2x+4y=p~. La seconde donne $x+2y=\dfrac{p}{2}$, c'est-à-dire $(x+y)+y=\dfrac{p}{2}$. On remplace ~x+y~ par ~t~ : **$y=\dfrac{p}{2}-t$**.

3.
   a. On vient de voir que $y=\dfrac{p}{2}-t$. Ensuite, ~x=t-y~ :

      $$\begin{align*} x &= t-\left(\dfrac{p}{2}-t\right) \\ &= 2t-\dfrac{p}{2} \end{align*}$$

      Ces deux nombres doivent être des entiers positifs ou nuls.

      - Comme ~y~ et ~t~ sont entiers, $\dfrac{p}{2}$ est entier : ~p~ est pair.
      - Comme ~y>=0~, on a $\dfrac{p}{2}\geqslant t$, donc ~p>=2t~.
      - Comme ~x>=0~, on a $\dfrac{p}{2}\leqslant 2t$, donc ~p<=4t~.

      Inversement, si ces conditions sont vraies, les formules donnent deux entiers positifs ou nuls, avec ~x+y=t~ et ~2x+4y=p~. **Le problème a une solution exactement quand ~p~ est pair et ~2t<=p<=4t~.**

      **Avec ~35~ têtes et ~93~ pattes, il n'y a pas de solution**, car ~93~ est impair. **Avec ~35~ têtes et ~150~ pattes, il n'y en a pas non plus** : il y a au plus ~4*35=140~ pattes. La formule donnerait ~x=70-75=-5~.

   b. Maintenant, ~y~ est le nombre de canards. Les têtes donnent toujours ~y=-x+35~.

      - Avec ~94~ pattes : ~2x+2y=94~ donne ~y=-x+47~. Les droites ont la même pente ~-1~ et des ordonnées à l'origine différentes. **Elles sont strictement parallèles : il n'y a aucune solution.**
      - Avec ~70~ pattes : ~2x+2y=70~ donne ~y=-x+35~. **Les droites sont confondues.** Le nombre de faisans peut être n'importe quel entier de ~0~ à ~35~ : **il y a ~36~ répartitions possibles**.

4. Maintenant, ~x~ est le nombre de personnes et ~y~ est le prix de l'objet, en pièces. Avec ~8~ pièces chacune, on récolte ~3~ pièces de plus que le prix : ~y=8x-3~. Avec ~7~ pièces chacune, on récolte ~4~ pièces de moins que le prix : ~y=7x+4~.

   On cherche le point commun aux deux droites : ~8x-3=7x+4~ donne ~x=7~. Alors ~y=8*7-3=53~. On vérifie : ~7*7+4=53~.

   **Il y a ~7~ personnes et l'objet coûte ~53~ pièces.**

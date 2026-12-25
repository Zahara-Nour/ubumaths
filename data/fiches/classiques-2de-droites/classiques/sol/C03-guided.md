L'idée est de traduire chaque renseignement par une équation de droite : la solution est le point commun aux deux droites.

1.
   a. Chaque animal a une tête : **~x+y=35~**. On compte ~2~ pattes par faisan et ~4~ par lapin : **~2x+4y=94~**.
   b. La première équation donne **~y=-x+35~**. Pour la seconde, ~4y=-2x+94~, donc **~y=-0.5x+23.5~**.
   c. Les pentes sont ~-1~ et ~-0.5~. Elles sont différentes : **les droites sont sécantes**. Elles ont un seul point commun, donc **le problème a au plus une solution**. Il faut encore que les coordonnées de ce point soient des entiers positifs ou nuls.

2.
   a. La première droite, notée $d$, passe par $(0\,;35)$ et $(35\,;0)$. La seconde, notée $m$, passe par $(0\,;23.5)$ et $(35\,;6)$.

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

      **On lit que les droites se coupent à peu près au point $(23\,;12)$.**

   b. Au point d'intersection, les deux expressions de ~y~ sont égales :

      $$\begin{align*} -x+35 &= -0.5x+23.5 \\ 11.5 &= 0.5x \\ x &= 23 \end{align*}$$

      Alors ~y=-23+35=12~. **Les droites se coupent au point $(23\,;12)$.**

   c. Il y a bien ~23+12=35~ têtes et ~2*23+4*12=46+48=94~ pattes. **La cage contient ~23~ faisans et ~12~ lapins.**

3.
   a. La moitié de ~94~ est ~47~, et ~47-35=12~. **On trouve le nombre de lapins.**
   b. **Il reste ~47~ pattes au sol : une par faisan et deux par lapin.** On enlève une patte au sol par animal, c'est-à-dire une par tête : on enlève ~35~. Il ne reste rien pour les faisans, et une patte pour chaque lapin. **Le résultat est donc le nombre de lapins.**
   c. L'équation ~2x+4y=94~ devient ~x+2y=47~. On écrit ~x+2y=(x+y)+y~. Or ~x+y=35~, donc ~35+y=47~. **On obtient ~y=47-35=12~ : c'est l'astuce.**

4.
   a. Les équations sont ~x+y=t~ et ~2x+4y=p~. La seconde donne $x+2y=\dfrac{p}{2}$, c'est-à-dire $(x+y)+y=\dfrac{p}{2}$. On remplace ~x+y~ par ~t~ : **$y=\dfrac{p}{2}-t$**.

      Ensuite, ~x=t-y~ :

      $$\begin{align*} x &= t-\left(\dfrac{p}{2}-t\right) \\ &= 2t-\dfrac{p}{2} \end{align*}$$

      **On a bien $x=2t-\dfrac{p}{2}$.**

   b. Les nombres ~x~ et ~y~ doivent être des entiers positifs ou nuls.

      - Comme ~y~ et ~t~ sont entiers, $\dfrac{p}{2}$ est entier : ~p~ est pair.
      - Comme ~y>=0~, on a $\dfrac{p}{2}\geqslant t$, donc ~p>=2t~.
      - Comme ~x>=0~, on a $\dfrac{p}{2}\leqslant 2t$, donc ~p<=4t~.

      **Ces conditions suffisent.** Si elles sont vraies, les formules donnent deux entiers positifs ou nuls, avec ~x+y=t~ et ~2x+4y=p~.

      Elles se comprennent bien : ~2t~ est le nombre de pattes s'il n'y a que des faisans, et ~4t~ s'il n'y a que des lapins.

   c. **Avec ~93~ pattes, il n'y a pas de solution**, car ~93~ est impair.

      Avec ~150~ pattes, la formule donne ~x=70-75=-5~. **C'est impossible** : avec ~35~ têtes, il y a au plus ~4*35=140~ pattes.

5.
   a. Les équations sont ~x+y=35~ et ~2x+2y=94~. Elles s'écrivent ~y=-x+35~ et ~y=-x+47~. Les droites ont la même pente ~-1~ et des ordonnées à l'origine différentes. **Elles sont strictement parallèles : il n'y a aucune solution.** On le voit aussi directement : ~35~ animaux à deux pattes ont ~70~ pattes, pas ~94~.
   b. La seconde équation devient ~2x+2y=70~, soit ~y=-x+35~. **Les deux droites sont confondues.** Le second renseignement n'apprend rien de plus. Le nombre de faisans peut être n'importe quel entier de ~0~ à ~35~ : **il y a ~36~ répartitions possibles**.

6.
   a. Dans le premier cas, on récolte ~8x~ pièces, soit ~3~ de plus que le prix : **~y=8x-3~**. Dans le second cas, on récolte ~7x~ pièces, soit ~4~ de moins que le prix : **~y=7x+4~**.
   b. On cherche le point commun aux deux droites : ~8x-3=7x+4~ donne ~x=7~. Alors ~y=8*7-3=53~. On vérifie : ~7*7+4=53~.

      **Il y a ~7~ personnes et l'objet coûte ~53~ pièces.**

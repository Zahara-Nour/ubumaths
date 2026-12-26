L'idée : une droite résume bien des points presque alignés, mais seulement là où il y a des points. Plus on s'en éloigne, moins on peut la croire.

1.
   a. La somme des ~x~ est ~291~ et celle des ~y~ est ~88.65~ :

      $$\dfrac{291}{9}\approx32.3$$

      $$\dfrac{88.65}{9}=9.85$$

      **Le point moyen a pour coordonnées $(32.3\,;9.85)$ environ.**
   b. La calculatrice donne $a\approx-0.00577$ et $b\approx10.0367$. **La droite a pour équation ~y=-0.0058x+10.037~.**

      ```nuage
      titre: Les records et la droite des moindres carrés
      nom x: années depuis 1960
      nom y: record (s)
      x: 8 ; 23 ; 28 ; 31 ; 34 ; 36 ; 39 ; 45 ; 47
      y: 9.95 ; 9.93 ; 9.92 ; 9.86 ; 9.85 ; 9.84 ; 9.79 ; 9.77 ; 9.74
      ajustement: affine
      arrondi: 4
      description: Les neuf points sont proches de la droite, qui descend.
      ```

   c. Le coefficient directeur est ~-0.0058~. **En moyenne, le record baisse de ~0.0058~ s par an.** En dix ans, cela fait ~0.058~ s, soit **environ ~6~ centièmes de seconde**.

2.
   a. En 1980, ~x=20~ :

      $$-0.0058\times20+10.037=9.921$$

      **La droite donne environ ~9.92~ s.** L'année 1980 est entre 1968 et 2007 : **c'est une interpolation**. Le vrai record était encore ~9.95~ s. L'écart est de ~3~ centièmes. En effet, un record reste en place jusqu'au suivant, alors que la droite descend sans arrêt.
   b. En 2009, ~x=49~ :

      $$-0.0058\times49+10.037=9.7528$$

      **La droite donne environ ~9.75~ s.**
   c. On cherche ~x~ pour que la droite donne ~9.58~ :

      $$\begin{align*} -0.0058x+10.037 &= 9.58 \\ -0.0058x &= -0.457 \\ x &= \dfrac{0.457}{0.0058} \end{align*}$$

      On trouve $x\approx78.8$, et ~1960+78.8=2038.8~. **Ce temps aurait été atteint vers 2039, trente ans plus tard.** La droite n'a pas vu venir Usain Bolt.

      Et depuis ? À la fin de 2025, ~9.58~ s est toujours le record, alors que la droite donne ~9.66~ s pour 2025.

      Source : World Athletics, records du monde homologués.

3.
   a. En 2960, ~x=1000~ :

      $$-0.0058\times1\,000+10.037=4.237$$

      **La droite prévoit ~4.237~ s.** La vitesse est la distance divisée par le temps :

      $$\dfrac{100}{4.237}\approx23.6$$

      $$\dfrac{100}{4.237}\times3.6\approx85$$

      **Cela fait environ ~23.6~ m/s, soit ~85~ km/h** : la vitesse d'une voiture.
   b. On isole ~x~ :

      $$\begin{align*} -0.0058x+10.037 &= 0 \\ 0.0058x &= 10.037 \\ x &= \dfrac{10.037}{0.0058} \end{align*}$$

      On trouve $x\approx1\,731$, et ~1960+1731=3691~. **Vers l'an 3691, on courrait le ~100~ m en ~0~ seconde !** C'est absurde.
   c. **Non.** La droite décrit assez bien quarante ans de records, pas les siècles suivants. Le corps humain a des limites, la droite n'en a pas.

4.
   a. On met les ~t~ d'un côté et les nombres de l'autre :

      $$\begin{align*} -0.01682t+12.385 &= -0.011t+10.916 \\ 12.385-10.916 &= 0.01682t-0.011t \\ 1.469 &= 0.00582t \\ t &= \dfrac{1.469}{0.00582} \end{align*}$$

      **On trouve $t\approx252.4$.** Les droites se coupent au cours de 2152. Aux Jeux de 2152, ~t=252~ : c'est juste avant, le champion est encore un peu plus rapide. Aux Jeux suivants, ~t=256~ :

      $$h(256)=8.1$$

      $$f(256)\approx8.079$$

      **Selon ces droites, les premiers Jeux où la championne serait plus rapide sont ceux de 2156.**

      ```courbe
      x: 0 ; 330
      y: 6 ; 13
      grille: 50 ; 1
      axes: x = t ; y = Temps (s)
      h(x) = -0.011*x+10.916   bleu   nom=h
      f(x) = -0.01682*x+12.385   orange   nom=f
      points: I(252.4 ; 8.14)
      description: Deux droites qui descendent. La droite f des championnes part de plus haut, descend plus vite et coupe la droite h des champions au point I, d'abscisse 252.4 environ.
      ```

   b. On remplace ~t~ par ~124~ :

      $$h(124)=-0.011\times124+10.916\approx9.55$$

      $$f(124)=-0.01682\times124+12.385\approx10.30$$

      Les vrais temps sont plus longs : ~9.79~ s au lieu de ~9.55~ s, et ~10.72~ s au lieu de ~10.30~ s. **Après vingt ans seulement, les deux droites sont déjà trop optimistes.**
   c. On résout ~f(t)=0~ :

      $$\begin{align*} -0.01682t+12.385 &= 0 \\ t &= \dfrac{12.385}{0.01682} \end{align*}$$

      On trouve $t\approx736$, et ~1900+736=2636~. **La championne courrait le ~100~ m en ~0~ seconde vers 2636** : c'est impossible, donc la droite cesse d'être valable bien avant.

      La prévision pour 2156 est une extrapolation de ~152~ ans, à partir d'environ un siècle de données. **On ne peut pas s'y fier, même si elle est publiée dans une grande revue.** D'autres chercheurs ont d'ailleurs aussitôt critiqué cette méthode dans la même revue.

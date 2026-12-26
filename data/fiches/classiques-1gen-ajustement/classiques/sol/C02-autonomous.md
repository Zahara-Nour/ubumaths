L'idée : une droite résume bien des points presque alignés, mais seulement là où il y a des points. On compare donc ses prévisions avec la réalité, puis on regarde ce qu'elle dit très loin.

1. La calculatrice donne $a\approx-0.00577$ et $b\approx10.0367$. **La droite a pour équation ~y=-0.0058x+10.037~.**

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

   Le nombre ~a~ est le coefficient directeur. **En moyenne, le record baisse de ~0.0058~ s par an**, soit environ ~6~ centièmes de seconde en dix ans.

2.
   a. En 2009, ~x=49~ :

      $$-0.0058\times49+10.037=9.7528$$

      **La droite prévoyait environ ~9.75~ s.** Usain Bolt a couru bien plus vite.
   b. On cherche ~x~ pour que la droite donne ~9.58~ :

      $$\begin{align*} -0.0058x+10.037 &= 9.58 \\ -0.0058x &= -0.457 \\ x &= \dfrac{0.457}{0.0058} \end{align*}$$

      On trouve $x\approx78.8$, et ~1960+78.8=2038.8~. **Ce temps aurait été atteint vers 2039, trente ans plus tard.** Même deux ans après la dernière donnée, la droite peut se tromper nettement.

      Et depuis ? À la fin de 2025, ~9.58~ s est toujours le record, alors que la droite donne ~9.66~ s pour 2025.

      Source : World Athletics, records du monde homologués.

3. On cherche ~x~ pour que la droite donne ~0~ :

   $$\begin{align*} -0.0058x+10.037 &= 0 \\ 0.0058x &= 10.037 \\ x &= \dfrac{10.037}{0.0058} \end{align*}$$

   On trouve $x\approx1\,731$, et ~1960+1731=3691~. **Vers l'an 3691, on courrait le ~100~ m en ~0~ seconde !** C'est absurde.

   **La droite peut décrire quarante ans de records, pas les siècles suivants.** Le corps humain a des limites, la droite n'en a pas.

4.
   a. On cherche d'abord quand les deux temps sont égaux :

      $$\begin{align*} -0.01682t+12.385 &= -0.011t+10.916 \\ 12.385-10.916 &= 0.01682t-0.011t \\ 1.469 &= 0.00582t \\ t &= \dfrac{1.469}{0.00582} \end{align*}$$

      On trouve $t\approx252.4$ : les droites se coupent au cours de 2152. On calcule les temps aux Jeux de 2152 (~t=252~), puis à ceux de 2156 (~t=256~) :

      | Jeux | $h(t)$ (s) | $f(t)$ (s) |
      | --- | --- | --- |
      | 2152 | $8.144$ | $8.146$ |
      | 2156 | $8.100$ | $8.079$ |

      En 2152, le champion est encore un peu plus rapide. **Selon ces droites, les premiers Jeux où la championne serait plus rapide sont ceux de 2156.**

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

   b. En 2024, ~t=124~ :

      $$h(124)=-0.011\times124+10.916\approx9.55$$

      $$f(124)=-0.01682\times124+12.385\approx10.30$$

      Les vrais temps sont plus longs : ~9.79~ s au lieu de ~9.55~ s, et ~10.72~ s au lieu de ~10.30~ s. Après vingt ans seulement, les deux droites sont déjà trop optimistes.

      Or la prévision pour 2156 est une extrapolation de ~152~ ans, à partir d'environ un siècle de données. **On ne peut pas s'y fier, même si elle est publiée dans une grande revue.** D'autres chercheurs ont d'ailleurs aussitôt critiqué cette méthode dans la même revue.

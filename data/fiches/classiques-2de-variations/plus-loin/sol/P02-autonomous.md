L'idée est de comparer d'abord quelques formes simples, puis de montrer que tout terrain autre que le demi-disque peut être amélioré.

1.
   a. On note ~x~ la longueur, en mètres, des côtés perpendiculaires au rivage, avec ~x~ dans $[0\,;50]$. Le troisième côté mesure ~100-2x~ mètres. L'aire, en m², est donc $f(x)=x(100-2x)=100x-2x^2$.

      | $x$ | $0$ | $10$ | $20$ | $30$ | $40$ | $50$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $800$ | $1200$ | $1200$ | $800$ | $0$ |

      Les valeurs sont les mêmes de part et d'autre de ~25~, et ~f(25)=1250~. On conjecture que le maximum est ~1250~. On compare :

      $$\begin{align*} 1250-f(x) &= 2x^2-100x+1250 \\ &= 2(x^2-50x+625) \\ &= 2(x-25)^2 \end{align*}$$

      Un carré est positif ou nul, donc $1250-f(x)\geqslant0$, c'est-à-dire $f(x)\leqslant1250$. **L'aire maximale est ~1250~ m², pour un rectangle de ~25~ m sur ~50~ m** dont le grand côté est parallèle au rivage.

   b. L'aire du triangle est $\dfrac{MA\times BK}{2}$.

      ```figure
      fenetre: -5.2 ; 5.2 ; -0.9 ; 4.7
      taille: moyenne
      description: Le triangle AMB, avec A et B sur le rivage. La droite AM est prolongée en tirets jusqu'au point K, et BK est perpendiculaire à AM.
      ---
      A = point(-4, 0, couleur="noir", etiquette="bas")
      B = point(4, 0, couleur="noir", etiquette="bas")
      M = point(0, 3, couleur="noir", etiquette="haut-gauche")
      K = point(1.12, 3.84, couleur="noir", etiquette="haut-droite")
      segment(point(-5, 0, visible=faux), point(5, 0, visible=faux), couleur="gris", epaisseur=3)
      segment(A, M, couleur="noir", epaisseur=3)
      segment(M, B, couleur="noir", epaisseur=3)
      segment(M, K, couleur="noir", trait="tirets")
      segment(B, K, couleur="orange", epaisseur=2)
      angle(M, K, B, marque="carre", couleur="noir")
      ```

      Si ~K~ n'est pas en ~M~, le triangle ~BKM~ est rectangle en ~K~. D'après le théorème de Pythagore, ~MB^2=BK^2+MK^2~, donc **~BK^2=MB^2-MK^2~**. Si ~K~ est en ~M~, cette égalité est encore vraie, car ~MK=0~ et ~BK=MB~.

      Comme $MK^2\geqslant0$, on a $BK^2\leqslant MB^2$. Les longueurs sont positives, donc **$BK\leqslant MB$**.

      L'aire est donc au plus $\dfrac{MA\times MB}{2}$. Cette valeur est atteinte quand ~BK=MB~. Alors ~MK^2=0~ : le point ~K~ est en ~M~, et $(BM)$ est perpendiculaire à $(AM)$. **L'aire est la plus grande quand l'angle ~AMB~ est droit, et elle vaut alors $\dfrac{MA\times MB}{2}$.**

      Pour ~MA=MB=50~, l'aire maximale est $\dfrac{50\times50}{2}=1250$, soit **~1250~ m²**.

   c. On note ~r~ le rayon du demi-disque. La longueur du demi-cercle est $\pi r=100$, donc $r=\dfrac{100}{\pi}\approx31.8$ m. L'aire est :

      $$\dfrac{\pi r^2}{2}=\dfrac{\pi r\times r}{2}=\dfrac{100\times r}{2}$$

      Elle est donc égale à $50r=\dfrac{5000}{\pi}\approx1592$.

      **Le demi-disque a une aire d'environ ~1592~ m².** Le rectangle et le triangle ont la même aire, ~1250~ m² : c'est moins. **On conjecture que le demi-disque est le meilleur terrain.** Trois exemples ne suffisent pas à le démontrer.

2.
   a. On fait glisser ~A~ et ~B~ sur le rivage pour rapprocher l'angle ~AMB~ de l'angle droit. La longueur de la corde ne change pas, ni l'aire des deux morceaux. Les longueurs ~MA~ et ~MB~ ne changent pas non plus.

      L'aire du triangle, elle, augmente : elle est la plus grande quand l'angle est droit. **Avec la même corde, on obtient un terrain plus grand. Le terrain de départ n'était donc pas le meilleur.**

      *Remarque.* Pour certains terrains, un morceau touche la mer avant que l'angle soit droit. Un petit mouvement suffit alors. En effet, ~BK^2=MB^2-MK^2~ : plus l'angle est proche d'un angle droit, plus ~K~ est proche de ~M~, et plus la hauteur ~BK~ est grande. L'aire augmente donc dès le début du mouvement.

   b. Dans le meilleur terrain, **l'angle ~AMB~ est droit pour chaque point ~M~ de la corde**, autre que ~A~ et ~B~. Sinon, on pourrait l'améliorer.

      Or, si un triangle ~AMB~ est rectangle en ~M~, alors ~M~ est sur le cercle de diamètre $[AB]$. Tous les points de la corde sont donc sur ce cercle, du même côté du rivage. La corde va de ~A~ à ~B~ : elle forme tout le demi-cercle. **Le meilleur terrain, s'il existe, est donc le demi-disque**, de rayon $\dfrac{100}{\pi}$ m et d'aire $\dfrac{5000}{\pi}$ m².

      ```figure
      fenetre: -4.2 ; 4.2 ; -0.8 ; 3.8
      taille: petite
      description: Un demi-cercle de diamètre AB posé sur le rivage. Le point M est sur le demi-cercle et l'angle AMB est droit.
      ---
      segment(point(-4, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", epaisseur=3)
      arc(point(3, 0, visible=faux), point(0, 0, visible=faux), point(-3, 0, visible=faux), couleur="noir", epaisseur=3)
      A = point(-3, 0, couleur="noir", etiquette="bas")
      B = point(3, 0, couleur="noir", etiquette="bas")
      M = point(-1.2679, 2.7189, couleur="noir", etiquette="haut")
      segment(A, M, couleur="bleu", epaisseur=2)
      segment(M, B, couleur="bleu", epaisseur=2)
      angle(A, M, B, marque="carre", couleur="bleu")
      ```

3.
   a. Chaque partie est entourée par ~100~ m de corde et par un morceau de la droite $(PQ)$. Cette droite joue le rôle du rivage. L'aire de chaque partie ne dépasse donc pas celle du demi-disque, $\dfrac{5000}{\pi}$ m². On additionne les deux parties : **l'aire du terrain ne peut pas dépasser $\dfrac{10000}{\pi}$ m²**, soit environ ~3183~ m².

      ```figure
      fenetre: -4.8 ; 4.8 ; -2.5 ; 2.5
      taille: petite
      description: Un terrain sans creux entouré par une corde. La droite qui passe par P et Q le coupe en deux parties, l'une bleue, l'autre orange.
      ---
      pour i de 0 a 60:
          R[i] = point(3*cos(6*i) + 0.8*sin(6*i), 2*sin(6*i), visible=faux)
      polygone(R[4], R[5], R[6], R[7], R[8], R[9], R[10], R[11], R[12], R[13], R[14], R[15], R[16], R[17], R[18], R[19], R[20], R[21], R[22], R[23], R[24], R[25], R[26], R[27], R[28], R[29], R[30], R[31], R[32], R[33], R[34], couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
      polygone(R[34], R[35], R[36], R[37], R[38], R[39], R[40], R[41], R[42], R[43], R[44], R[45], R[46], R[47], R[48], R[49], R[50], R[51], R[52], R[53], R[54], R[55], R[56], R[57], R[58], R[59], R[60], R[1], R[2], R[3], R[4], couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=1)
      pour i de 0 a 59:
          segment(R[i], R[i+1], couleur="noir", epaisseur=3)
      segment(point(-4.1391, -1.0982, visible=faux), point(4.1391, 1.0982, visible=faux), couleur="gris", epaisseur=2)
      P = point(-3.0660, -0.8135, couleur="noir", etiquette="bas-gauche")
      Q = point(3.0660, 0.8135, couleur="noir", etiquette="haut-droite")
      ```

   b. On pense à un disque.

      On note ~r~ le rayon d'un disque de périmètre ~200~ m. On a $2\pi r=200$, donc $r=\dfrac{100}{\pi}$. Son aire est :

      $$\pi r^2=\pi\times\dfrac{100^2}{\pi^2}=\dfrac{10000}{\pi}$$

      **Le disque de périmètre ~200~ m a exactement cette aire.** Aucun terrain entouré par cette corde ne fait mieux.

      Le carré de périmètre ~200~ m a pour côté ~50~ m et pour aire $50^2=2500$, soit **~2500~ m²** : c'est moins que le disque.

4.
   a. Le raisonnement montre seulement qu'aucun entier autre que ~1~ n'est le plus grand. Pour conclure que ~1~ est le plus grand, il faudrait savoir qu'un plus grand entier existe. Or **il n'y a pas de plus grand entier** : après ~n~, il y a toujours ~n+1~. **L'erreur est d'avoir supposé, sans le dire, qu'un plus grand entier existe.**

   b. On a démontré que tout terrain autre que le demi-disque peut être amélioré. Autrement dit : **si un meilleur terrain existe, c'est le demi-disque**. Mais on n'a pas démontré qu'il existe : on pourrait imaginer des terrains toujours meilleurs, sans jamais arriver au meilleur, comme pour les entiers.

      **Il faudrait donc savoir qu'un meilleur terrain existe.** C'est vrai : des mathématiciens l'ont démontré à la fin du XIXᵉ siècle, avec des outils bien plus difficiles. **Ici, on l'admet.** Le demi-disque est alors le meilleur terrain au bord de la mer, et le disque est le meilleur au milieu de la plaine.

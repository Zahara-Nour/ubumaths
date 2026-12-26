La légende raconte que Didon, arrivée au bord de la mer, obtint autant de terre qu'elle pourrait en entourer avec une peau de bœuf. Elle découpa la peau en fines lanières et les mit bout à bout.

Ici, la peau est remplacée par une corde de ~100~ m, et le rivage est une ligne droite. La corde part du rivage et y revient. Avec le rivage, elle entoure un terrain. Le rivage ne demande pas de corde. Quel contour donne la plus grande aire ?

1. Trois terrains.
   a. Le terrain est un rectangle dont un côté est sur le rivage. Trouver le rectangle d'aire maximale et le démontrer. *Aide.* Noter ~x~ la longueur des côtés perpendiculaires au rivage, puis chercher le maximum à l'aide d'un tableau de valeurs avant de le démontrer.
   b. Le terrain est un triangle ~AMB~, avec ~A~ et ~B~ sur le rivage. Les longueurs ~MA~ et ~MB~ sont fixées, mais l'angle ~AMB~ peut changer. Démontrer que l'aire est la plus grande quand cet angle est droit. *Aide.* Soit ~K~ le pied de la hauteur issue de ~B~, sur la droite $(AM)$. Comparer ~BK~ et ~MB~. Calculer cette aire maximale pour ~MA=MB=50~.
   c. Le terrain est un demi-disque. Calculer son aire au mètre carré près. Comparer les trois terrains. Quelle conjecture peut-on faire ?
2. L'argument de Steiner.

   **Un outil nouveau : améliorer un terrain qui n'est pas parfait.** L'idée est due à Jakob Steiner, un mathématicien suisse du XIXᵉ siècle.

   *Sans creux.* Un terrain est **sans creux** si le segment qui joint deux de ses points reste toujours dans le terrain. Un disque et un rectangle sont sans creux ; une étoile a des creux. Un terrain qui a un creux n'est jamais le meilleur : on tend la corde tout droit par-dessus le creux, on gagne du terrain et il reste de la corde. On étudie donc seulement des terrains sans creux.

   *Découper.* La corde quitte le rivage en ~A~ et y revient en ~B~. On choisit un point ~M~ de la corde. Le terrain est formé du triangle ~AMB~ et de deux morceaux, en bleu et en orange, situés entre la corde et les segments $[AM]$ et $[MB]$.

   ```figure
   fenetre: -5.6 ; 5.6 ; -1 ; 3.1
   taille: grande
   description: Un terrain au bord d'un rivage droit, limité par une corde courbe qui va de A à B. Un point M est sur la corde. Les segments AM et MB séparent le triangle AMB de deux morceaux, l'un bleu, l'autre orange.
   ---
   pour i de 0 a 30:
       P[i] = point(4*cos(180-6*i) + 0.7*sin(6*i), 2.4*sin(6*i), visible=faux)
   polygone(P[0], P[1], P[2], P[3], P[4], P[5], P[6], P[7], P[8], P[9], P[10], P[11], P[12], couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   polygone(P[12], P[13], P[14], P[15], P[16], P[17], P[18], P[19], P[20], P[21], P[22], P[23], P[24], P[25], P[26], P[27], P[28], P[29], P[30], couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=1)
   pour i de 0 a 29:
       segment(P[i], P[i+1], couleur="noir", epaisseur=3)
   segment(point(-5.4, 0, visible=faux), point(5.4, 0, visible=faux), couleur="gris", epaisseur=3)
   A = point(-4, 0, couleur="noir", etiquette="bas")
   B = point(4, 0, couleur="noir", etiquette="bas")
   M = point(-0.5703, 2.2825, couleur="noir", etiquette="haut")
   segment(A, M, couleur="noir")
   segment(M, B, couleur="noir")
   texte(0, -0.6, "mer", couleur="gris")
   ```

   *Articuler.* On imagine les deux morceaux en carton, attachés l'un à l'autre en ~M~ comme les branches d'un compas. On fait glisser ~A~ et ~B~ sur le rivage : le compas s'ouvre ou se ferme, mais les morceaux ne se déforment pas. La longueur de la corde, les longueurs ~MA~ et ~MB~ et l'aire des deux morceaux ne changent donc pas. **Seule l'aire du triangle ~AMB~ change.**

   *Exemple.* Avec ~100~ m de corde, on entoure un rectangle de ~20~ m sur ~60~ m, d'aire ~1200~ m². On choisit pour ~M~ un coin, comme sur la figure du haut. L'angle ~AMB~ n'est pas droit. La corde est droite entre ~A~ et ~M~ : il n'y a qu'un morceau, en bleu, d'aire ~600~ m². Le triangle ~AMB~ a aussi une aire de ~600~ m², avec ~MA=20~ et $MB=\sqrt{20^2+60^2}\approx63.2$.

   ```figure
   fenetre: -8 ; 76 ; -7 ; 66
   taille: grande
   description: En haut, un rectangle de 20 sur 60 posé sur le rivage. M est le coin en haut à gauche, A est au-dessous de M, B est l'autre coin sur le rivage. Le morceau au-dessus de MB est bleu. En bas, le même morceau bleu a tourné et le triangle AMB est rectangle en M.
   ---
   polygone(point(0, 58, visible=faux), point(60, 58, visible=faux), point(60, 38, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   segment(point(-6, 38, visible=faux), point(74, 38, visible=faux), couleur="gris", epaisseur=3)
   segment(point(0, 38, visible=faux), point(0, 58, visible=faux), couleur="noir", epaisseur=3)
   segment(point(0, 58, visible=faux), point(60, 58, visible=faux), couleur="noir", epaisseur=3)
   segment(point(60, 58, visible=faux), point(60, 38, visible=faux), couleur="noir", epaisseur=3)
   segment(point(0, 58, visible=faux), point(60, 38, visible=faux), couleur="noir", epaisseur=1)
   point(0.0000, 38.0000, couleur="noir", etiquette="aucune")
   texte(0.0000, 34.0000, "A", couleur="noir")
   point(60.0000, 38.0000, couleur="noir", etiquette="aucune")
   texte(60.0000, 34.0000, "B", couleur="noir")
   point(0.0000, 58.0000, couleur="noir", etiquette="aucune")
   texte(0.0000, 62.0000, "M", couleur="noir")
   texte(-4, 48, "20", couleur="noir")
   texte(30, 61, "60", couleur="noir")
   texte(63.5, 48, "20", couleur="noir")
   polygone(point(6.0302, 19.0693, visible=faux), point(66.023, 19.9976, visible=faux), point(66.3325, 0, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   segment(point(-6, 0, visible=faux), point(74, 0, visible=faux), couleur="gris", epaisseur=3)
   segment(point(0, 0, visible=faux), point(6.0302, 19.0693, visible=faux), couleur="noir", epaisseur=3)
   segment(point(6.0302, 19.0693, visible=faux), point(66.023, 19.9976, visible=faux), couleur="noir", epaisseur=3)
   segment(point(66.023, 19.9976, visible=faux), point(66.3325, 0, visible=faux), couleur="noir", epaisseur=3)
   segment(point(6.0302, 19.0693, visible=faux), point(66.3325, 0, visible=faux), couleur="noir", epaisseur=1)
   angle(point(0, 0, visible=faux), point(6.0302, 19.0693, visible=faux), point(66.3325, 0, visible=faux), marque="carre", couleur="noir")
   point(0.0000, 0.0000, couleur="noir", etiquette="aucune")
   texte(0.0000, -4.0000, "A", couleur="noir")
   point(66.3325, 0.0000, couleur="noir", etiquette="aucune")
   texte(66.3325, -4.0000, "B", couleur="noir")
   point(6.0302, 19.0693, couleur="noir", etiquette="aucune")
   texte(6.0302, 23.0693, "M", couleur="noir")
   ```

   On fait glisser ~B~ jusqu'à ce que l'angle ~AMB~ soit droit, comme sur la figure du bas. L'aire du triangle devient $\dfrac{MA\times MB}{2}$, soit environ ~632~ m². Le morceau bleu a toujours une aire de ~600~ m². Avec la même corde, le nouveau terrain a une aire d'environ ~1232~ m² : c'est mieux que ~1200~ m².

   a. On considère un terrain quelconque sans creux. Pour un point ~M~ de la corde, l'angle ~AMB~ n'est pas droit. Expliquer pourquoi ce terrain n'est pas le meilleur.
   b. On suppose qu'un meilleur terrain existe. Démontrer que c'est un demi-disque.
3. Au milieu d'une plaine. Il n'y a plus de rivage. On ferme sur elle-même une corde de ~200~ m, qui entoure un terrain sans creux. On admet qu'avec ~100~ m de corde le long d'une ligne droite, l'aire ne dépasse jamais celle du demi-disque.
   a. Soit ~P~ et ~Q~ deux points qui partagent la corde en deux moitiés de ~100~ m. En coupant le terrain le long de la droite $(PQ)$, trouver une aire que le terrain ne peut pas dépasser.
   b. Quel terrain a exactement cette aire ? Comparer avec un carré de même périmètre.
4. Le trou du raisonnement. Voici un raisonnement qui ressemble à celui de la question 2), avec les nombres entiers strictement positifs. « Tout entier ~n>1~ peut être amélioré, car ~n^2~ est un entier plus grand que ~n~. Seul ~1~ ne peut pas être amélioré ainsi. Donc ~1~ est le plus grand des entiers. »
   a. La conclusion est fausse. Où est l'erreur ?
   b. Qu'a-t-on vraiment démontré à la question 2) ? Que faudrait-il savoir de plus pour être sûr que le demi-disque est le meilleur terrain ?

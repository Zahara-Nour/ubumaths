Un robinet dont le débit est constant remplit un vase vide. On note ~h(t)~ la hauteur d'eau dans le vase, en centimètres, au bout de ~t~ secondes. La courbe de la fonction ~h~ change avec la forme du vase.

1. Un vase cylindrique. Sa hauteur est ~20~ cm et l'aire de sa base est ~50~ cm². Le débit est ~20~ cm³ par seconde.
   a. Calculer le volume du vase. Au bout de combien de temps est-il plein ?
   b. Exprimer ~h(t)~ en fonction de ~t~. Donner l'ensemble de définition de ~h~ et la nature de sa courbe.
   c. On garde le même débit, mais on prend une base deux fois plus grande. Comment change la vitesse à laquelle l'eau monte ? Justifier.
2. Deux cylindres superposés. L'aire de la base est ~100~ cm² pour le cylindre du bas et ~25~ cm² pour celui du haut. Le débit est ~50~ cm³ par seconde. Voici la coupe du vase :

   ```figure
   fenetre: -10 ; 15 ; -1 ; 21
   taille: petite
   description: Coupe d'un vase ouvert en haut, formé de deux cylindres superposés de 10 cm de haut chacun. Celui du bas est plus large que celui du haut.
   ---
   segment(point(-5.64, 0, visible=faux), point(5.64, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-5.64, 0, visible=faux), point(-5.64, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.64, 0, visible=faux), point(5.64, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-5.64, 10, visible=faux), point(-2.82, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.64, 10, visible=faux), point(2.82, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.82, 10, visible=faux), point(-2.82, 20, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.82, 10, visible=faux), point(2.82, 20, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(7.2, 0, visible=faux), point(7.2, 10, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.8, 0, visible=faux), point(7.6, 0, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.8, 10, visible=faux), point(7.6, 10, visible=faux), couleur="gris", epaisseur=1)
   segment(point(7.2, 10, visible=faux), point(7.2, 20, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.8, 20, visible=faux), point(7.6, 20, visible=faux), couleur="gris", epaisseur=1)
   texte(10.8, 5, "10 cm")
   texte(10.8, 15, "10 cm")
   ```

   a. Au bout de combien de temps le cylindre du bas est-il plein ? Au bout de combien de temps le vase est-il plein ?
   b. Exprimer ~h(t)~ en fonction de ~t~ sur $[0\,;20]$. Montrer ensuite que ~h(t)=2t-30~ sur $[20\,;25]$. Vérifier que les deux expressions donnent la même hauteur pour ~t=20~.
   c. Tracer la courbe de ~h~.
   d. Déterminer l'antécédent de ~14~ par ~h~. Que signifie-t-il pour le vase ?
   e. À quel instant l'eau est-elle à mi-hauteur du vase ? Quel pourcentage de la durée totale du remplissage cela représente-t-il ?
3. Quatre vases, quatre courbes. Les vases A, B, C et D ont la même hauteur, ~12~ cm. Pour chaque vase, on règle le débit, qui reste ensuite constant, pour que le vase soit plein en ~12~ secondes. Voici les coupes des vases, puis les courbes des quatre fonctions, numérotées de ~1~ à ~4~ dans le désordre.

   ```figure
   fenetre: 0 ; 35 ; -2.8 ; 12.4
   taille: grande
   description: Coupes de quatre vases de même hauteur, ouverts en haut. A : étroit en bas, large en haut. B : large en bas, étroit en haut. C : large en bas et en haut, étroit au milieu. D : étroit en bas et en haut, large au milieu.
   ---
   segment(point(2.25, 0, visible=faux), point(5.75, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.25, 0, visible=faux), point(0.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.75, 0, visible=faux), point(7.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(4, -1.7, "A")
   segment(point(9.5, 0, visible=faux), point(16.5, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(9.5, 0, visible=faux), point(11.25, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(16.5, 0, visible=faux), point(14.75, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(13, -1.7, "B")
   segment(point(18.5, 0, visible=faux), point(25.5, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(18.5, 0, visible=faux), point(20.25, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(25.5, 0, visible=faux), point(23.75, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(20.25, 6, visible=faux), point(18.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(23.75, 6, visible=faux), point(25.5, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(22, -1.7, "C")
   segment(point(29.25, 0, visible=faux), point(32.75, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(29.25, 0, visible=faux), point(27.5, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(32.75, 0, visible=faux), point(34.5, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(27.5, 6, visible=faux), point(29.25, 12, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(34.5, 6, visible=faux), point(32.75, 12, visible=faux), couleur="bleu", epaisseur=2)
   texte(31, -1.7, "D")
   ```

   ```figure
   fenetre: -1.6 ; 13.6 ; -1.6 ; 13.8
   axes: oui
   grille: 2
   graduations: 2
   taille: moyenne
   description: Deux courbes qui montent du point (0 ; 0) au point (12 ; 12). Courbe 1 : peu pentue au début, puis de plus en plus pentue. Courbe 2 : pentue au début et à la fin, moins pentue au milieu.
   ---
   pour i de 0 a 24:
       P[i] = point(96/7*(1 - (1 - i/48)^3), i/2, visible=faux)
   pour i de 0 a 23:
       segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
   pour i de 0 a 24:
       Q[i] = point(6 + 48/7*(3*((i-12)/24) - 3*((i-12)/24)*abs(((i-12)/24)) + ((i-12)/24)^3), i/2, visible=faux)
   pour i de 0 a 23:
       segment(Q[i], Q[i+1], couleur="orange", epaisseur=2)
   texte(8.9, 4.2, "courbe 1", couleur="bleu")
   texte(2.6, 6.0, "courbe 2", couleur="orange")
   texte(12.4, 1, "t (s)")
   texte(1.7, 13.2, "h(t) (cm)")
   ```

   ```figure
   fenetre: -1.6 ; 13.6 ; -1.6 ; 13.8
   axes: oui
   grille: 2
   graduations: 2
   taille: moyenne
   description: Deux courbes qui montent du point (0 ; 0) au point (12 ; 12). Courbe 3 : très pentue au début, puis de moins en moins pentue. Courbe 4 : peu pentue au début et à la fin, très pentue au milieu.
   ---
   pour i de 0 a 24:
       P[i] = point(96/7*((1/2 + i/48)^3 - 1/8), i/2, visible=faux)
   pour i de 0 a 23:
       segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
   pour i de 0 a 24:
       Q[i] = point(6 + 48/7*(0.75*((i-12)/24) + 1.5*((i-12)/24)*abs(((i-12)/24)) + ((i-12)/24)^3), i/2, visible=faux)
   pour i de 0 a 23:
       segment(Q[i], Q[i+1], couleur="orange", epaisseur=2)
   texte(2.6, 7.0, "courbe 3", couleur="bleu")
   texte(6.8, 3.0, "courbe 4", couleur="orange")
   texte(12.4, 1, "t (s)")
   texte(1.7, 13.2, "h(t) (cm)")
   ```

   a. Pendant chaque seconde, il entre le même volume d'eau. L'eau monte-t-elle plus vite là où le vase est large, ou là où il est étroit ? Comment cela se voit-il sur la courbe ?
   b. Associer chaque courbe à un vase. Justifier.
   c. Lire sur les courbes quels vases sont remplis jusqu'à mi-hauteur au bout de ~6~ secondes. Expliquer ce résultat par la forme de ces vases.
4. Un verre en forme de cône, la pointe en bas. Sa hauteur est ~10~ cm et le rayon de son bord est ~5~ cm. On note ~V(x)~ le volume d'eau dans le verre, en cm³, quand la hauteur d'eau est ~x~ cm.
   a. Dessiner la coupe du verre. À l'aide du théorème de Thalès, montrer que la surface de l'eau est un disque de rayon $\dfrac{x}{2}$.
   b. En déduire que $V(x)=\dfrac{\pi x^3}{12}$ sur $[0\,;10]$. Recopier et compléter le tableau, en arrondissant au dixième.

      | $x$ | $2$ | $4$ | $6$ | $8$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | $V(x)$ | | | | | |

   c. Comparer ~V(5)~ et ~V(10)~. Un verre rempli jusqu'à mi-hauteur est-il à moitié plein ?
   d. On veut que l'eau occupe la moitié du volume du verre. Montrer que ~x^3=500~. À la calculatrice, donner un encadrement de ~x~ au centième. Quel pourcentage de la hauteur du verre cela représente-t-il environ ?
5. À l'envers. Un autre vase est formé de trois cylindres superposés. Il est rempli avec un débit de ~30~ cm³ par seconde. Voici la courbe de ~h~ :

   ```courbe
   x: 0 ; 11
   y: 0 ; 11
   grille: 1 ; 1
   axes: x = t (s) ; y = h(t) (cm)
   données: (0 ; 0) ; (2 ; 4) ; (8 ; 6) ; (10 ; 10)
   taille: moyenne
   description: Courbe formée de trois segments, qui joignent les points (0 ; 0), (2 ; 4), (8 ; 6) et (10 ; 10).
   ```

   a. Lire la hauteur de chaque cylindre et la durée de son remplissage.
   b. Calculer le volume de chaque cylindre, puis l'aire de sa base. Dessiner à main levée une coupe possible du vase.
   c. La courbe du remplissage d'un vase peut-elle redescendre ? Peut-elle contenir un segment vertical ?

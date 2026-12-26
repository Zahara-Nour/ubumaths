Imagine that the Earth is a perfect ball of radius $6\,371$ km. A rope goes all the way round it along the equator, stretched tight on the ground. We add **one metre** of rope, and we lift the rope by the same height ~h~ everywhere.

```figure
fenetre: -2.6 ; 2.6 ; -2.6 ; 2.6
taille: petite
description: Two circles with the same centre. The inner circle, blue, has radius R. The outer circle, orange, is everywhere at distance h from the first one. The figure is not to scale.
---
O = point(0, 0, etiquette="aucune")
cercle(O, rayon=1.7, couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
cercle(O, rayon=2.3, couleur="orange", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.7, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.7, 0, visible=faux), point(2.3, 0, visible=faux), couleur="noir", epaisseur=2)
texte(0.85, 0.22, "R")
texte(2, 0.22, "h")
```

1. The Earth and the ball.
   a. Can a mouse ~4~ cm tall go under it? What about a cat ~15~ cm tall? First make a guess and write it down, then work out ~h~.
   b. We do the same thing with a ball of radius ~11~ cm. How high is the rope? Explain why the result for the Earth is surprising.
2. We now add ~L~ metres of rope around the Earth. Write ~h~ in terms of ~L~. How many metres must be added to get $h=1.8$ m?
3. A rope goes round a square of side ~c~, staying at distance ~h~ from its edge everywhere. It is one metre longer than the perimeter of the square. Work out ~h~.

   ```figure
   fenetre: -1.2 ; 3.8 ; -1.2 ; 3.8
   taille: petite
   description: A blue square of side c. The orange rope goes round it at distance h: it follows each side, then turns around each vertex while staying at distance h.
   ---
   polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
   segment(point(0, -0.8, visible=faux), point(2.6, -0.8, visible=faux), couleur="orange", epaisseur=2)
   segment(point(3.4, 0, visible=faux), point(3.4, 2.6, visible=faux), couleur="orange", epaisseur=2)
   segment(point(2.6, 3.4, visible=faux), point(0, 3.4, visible=faux), couleur="orange", epaisseur=2)
   segment(point(-0.8, 2.6, visible=faux), point(-0.8, 0, visible=faux), couleur="orange", epaisseur=2)
   Q0 = point(2.6, 0, visible=faux)
   arc(Q0, rayon=0.8, debut=270, fin=360, couleur="orange", epaisseur=2)
   Q1 = point(2.6, 2.6, visible=faux)
   arc(Q1, rayon=0.8, debut=0, fin=90, couleur="orange", epaisseur=2)
   Q2 = point(0, 2.6, visible=faux)
   arc(Q2, rayon=0.8, debut=90, fin=180, couleur="orange", epaisseur=2)
   Q3 = point(0, 0, visible=faux)
   arc(Q3, rayon=0.8, debut=180, fin=270, couleur="orange", epaisseur=2)
   segment(point(2.6, 0, visible=faux), point(3.4, 0, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(2.6, 0, visible=faux), point(2.6, -0.8, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(2.6, 2.6, visible=faux), point(3.4, 2.6, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(2.6, 2.6, visible=faux), point(2.6, 3.4, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 2.6, visible=faux), point(0, 3.4, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 2.6, visible=faux), point(-0.8, 2.6, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 0, visible=faux), point(-0.8, 0, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 0, visible=faux), point(0, -0.8, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   texte(1.3, 0.34, "c")
   texte(2.3, 1.3, "c")
   texte(3, 2.36, "h")
   texte(-0.24, -0.4, "h")
   ```

4. We go back to the round rope, one metre longer than the circumference. Let ~R~ be the radius of the ball, in metres.
   a. Write the area of the ring between the two circles in terms of ~R~.
   b. Work out this area for the ball, then for the Earth. Comment.

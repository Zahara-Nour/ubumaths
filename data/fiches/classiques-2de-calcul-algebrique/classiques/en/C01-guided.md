Imagine that the Earth is a perfect ball of radius $6\,371$ km. A rope goes all the way round it along the equator, stretched tight on the ground. We add **one metre** of rope, and we lift the rope by the same height everywhere.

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

Can a mouse ~4~ cm tall go under it? What about a cat ~15~ cm tall?

1. Before calculating.
   a. Make a guess for the mouse and for the cat, and write it down.
   b. Work out the length of the equator, rounded to the nearest ten kilometres.
2. The Earth. Let ~R~ be the radius of the Earth and ~h~ the height of the rope above the ground, in **metres**.
   a. Write the length of the new rope in two ways. Deduce that $2\pi\times(R+h)=2\pi R+1$.
   b. Expand, then show that $h=\dfrac{1}{2\pi}$. Give the value of ~h~ rounded to the nearest centimetre.
   c. Who guessed right?
3. A ball. We do the same thing with a ball of radius ~11~ cm: a rope goes round it, and we add one metre.
   a. How high is the rope? Why?
   b. Work out the quotient $\dfrac{h}{R}$ for the ball, then for the Earth. Why is the result of question 2) surprising?
4. Other lengths. We now add ~L~ metres of rope.
   a. Write ~h~ in terms of ~L~, then ~L~ in terms of ~h~.
   b. What length must be added so that a person can walk under the rope standing up, with $h=1.8$ m?
   c. A running track is made of two straights and two semicircles. Two runners go once round it. Each one follows a line, and the two lines are ~1.2~ m apart everywhere. How many more metres does the outer runner cover? Do we need to know the track?
5. A square. A rope goes round a square of side ~c~, staying at distance ~h~ from its edge everywhere.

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

   a. This rope is made of four line segments and four quarter circles. Show that its length is $4c+2\pi h$.
   b. The rope is one metre longer than the perimeter of the square. Work out ~h~.
   c. This extra metre is now used in another way: the rope forms a large square of side ~c+2h~, with the small square in the middle. Work out ~h~, in centimetres.
6. The area between the rope and the ground. We go back to the round rope, with ~h~ and ~R~ in metres.
   a. Show that the area of the ring between the two circles is $2\pi Rh+\pi h^2$.
   b. With $h=\dfrac{1}{2\pi}$, show that this area is $R+\dfrac{1}{4\pi}$, in m².
   c. Work it out for the ball, then for the Earth. Does it depend on ~R~?

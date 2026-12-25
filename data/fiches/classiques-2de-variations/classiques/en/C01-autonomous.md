A wooden board has the shape of a triangle $ABC$, with ~BC=12~ dm. Its height $[AH]$ is ~8~ dm. The point $H$ is on $[BC]$, with ~BH=5~ dm.

A rectangle $MNPQ$ is cut out of the board: $Q$ and $P$ are on $[BC]$, $M$ is on $[AB]$ and $N$ is on $[AC]$. Let ~x~ be the height $MQ$ of the rectangle, in dm, and ~f(x)~ its area, in dm².

```figure
fenetre: -1 ; 13 ; -2.2 ; 9
taille: moyenne
description: A triangle ABC with base BC = 12 dm. Its height AH, dashed, is 8 dm. The point H is on BC, closer to B than to C. A rectangle MNPQ, in orange, sits on BC: Q and P on BC, M on AB, N on AC. Its height MQ is marked x.
---
polygone(point(1.625, 2.6, visible=faux), point(9.725, 2.6, visible=faux), point(9.725, 0, visible=faux), point(1.625, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
polygone(point(5, 8, visible=faux), point(0, 0, visible=faux), point(12, 0, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.08, epaisseur=2)
segment(point(5, 8, visible=faux), point(5, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
angle(point(5, 8, visible=faux), point(5, 0, visible=faux), point(12, 0, visible=faux), marque="carre", couleur="gris")
A = point(5, 8, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(12, 0, etiquette="bas-droite")
H = point(5, 0, etiquette="bas")
M = point(1.625, 2.6, etiquette="haut-gauche")
N = point(9.725, 2.6, etiquette="haut-droite")
P = point(9.725, 0, etiquette="bas")
Q = point(1.625, 0, etiquette="bas")
texte(2.05, 1.3, "x")
texte(5.3, 5.2, "8 dm", ancre="gauche")
vecteur(point(6, -1.25, visible=faux), point(0, -1.25, visible=faux), couleur="gris")
vecteur(point(6, -1.25, visible=faux), point(12, -1.25, visible=faux), couleur="gris")
texte(6, -1.75, "12 dm")
```

1. Express ~f(x)~ in terms of ~x~ and state which values ~x~ can take. Using a table of values and a graph, make a conjecture about where ~f~ is increasing or decreasing, and about its maximum.
2. Prove this conjecture: for two numbers ~a~ and ~b~ with ~a<b~, you may factorise ~f(b)-f(a)~. Give the dimensions of the largest rectangle. Which heights ~x~ give an area of at least ~18~ dm²?
3. Any triangle. Now let ~BC=L~ and ~AH=h~, with $H$ on $[BC]$, endpoints included. Let ~S~ be the area of the triangle.
   a. What fraction of ~S~ does the largest rectangle take up? State the result, then prove it. You may work out the difference between the expected maximum area and ~f(x)~, then recognise a square in it.
   b. Another board is a right-angled triangle with sides ~6~, ~8~ and ~10~ dm. Is it better to place the rectangle on the hypotenuse or on the side of ~8~ dm?
4. The proof by folding. The first board is drawn on paper, with the rectangle of height ~x=4~. The three corners are folded inwards: $AMN$ along $[MN]$, $BMQ$ along $[MQ]$ and $CNP$ along $[NP]$. Where do the points $A$, $B$ and $C$ land? Explain why this folding gives, without working out any area, the fraction found in question 3) a).

A closed box is a cuboid $ABCDEFGH$, with ~AB=6~ dm, ~BC=4~ dm and ~AE=3~ dm. An ant is at the vertex $A$. It wants to go to the opposite vertex $G$ by walking on the faces, even the bottom one. What is the shortest path?

```figure
fenetre: -1.4 ; 8.4 ; -0.9 ; 5.1
taille: moyenne
description: A cuboid ABCDEFGH in perspective. The front face is ABFE, the bottom face ABCD, the top face EFGH. AB = 6 dm, BC = 4 dm, AE = 3 dm. The edges DA, DC and DH are hidden. An orange path goes from A to a point M on the edge EF, then from M to G. The length EM is marked x.
---
segment(point(1.2, 1.4, visible=faux), point(0, 0, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, 1.4, visible=faux), point(7.2, 1.4, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, 1.4, visible=faux), point(1.2, 4.4, visible=faux), couleur="bleu", trait="tirets")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 0, visible=faux), point(6, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 3, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 0, visible=faux), point(7.2, 1.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 1.4, visible=faux), point(7.2, 4.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 4.4, visible=faux), point(6, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 4.4, visible=faux), point(1.2, 4.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.2, 4.4, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 0, visible=faux), point(4.4, 3, visible=faux), couleur="orange", epaisseur=2)
segment(point(4.4, 3, visible=faux), point(7.2, 4.4, visible=faux), couleur="orange", epaisseur=2)
B = point(6, 0, etiquette="bas-droite")
C = point(7.2, 1.4, etiquette="droite")
D = point(1.2, 1.4, etiquette="haut-gauche")
E = point(0, 3, etiquette="gauche")
F = point(6, 3, etiquette="bas-droite")
H = point(1.2, 4.4, etiquette="haut-gauche")
M = point(4.4, 3, etiquette="haut-gauche")
A = point(0, 0, etiquette="bas-gauche", couleur="rouge")
G = point(7.2, 4.4, etiquette="haut-droite", couleur="rouge")
texte(3, -0.45, "6 dm")
texte(6.85, 0.55, "4 dm", ancre="gauche")
texte(-0.2, 1.5, "3 dm", ancre="droite")
texte(2.1, 2.68, "x")
```

1. The ant crosses the front face, then the top face. It goes in a straight line from $A$ to a point $M$ on the edge $[EF]$, then in a straight line from $M$ to $G$. Let ~x=EM~, in dm, and let ~f(x)~ be the length of the path, in dm. Express ~f(x)~ in terms of ~x~. Using a calculator or a Python program, make a conjecture about the minimum of ~f~ and the value of ~x~ where it is reached, to two decimal places.
2. Prove this conjecture: draw the faces $ABFE$ and $EFGH$ laid flat, attached along the edge $[EF]$, and look for the shortest path from $A$ to $G$ on this drawing. Give the exact values of the minimum and of ~x~.
3. We accept without proof that the shortest path between two opposite vertices crosses only two faces. What are the other possible ways across two faces? Work out the length of the shortest path for each one, then conclude.
4. The lengths of the edges of any box are ~a~, ~b~ and ~c~. Give a rule for finding the shortest path between two opposite vertices straight away, and prove it. Apply it to a cube with edges of ~10~ cm.

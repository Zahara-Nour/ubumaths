Discs of different sizes are stacked on rod ~A~, from the largest (at the bottom) to the smallest. The aim is to move the whole stack to rod ~C~ while obeying two rules: only one disc is moved at a time, and a disc is never placed on a smaller one.

```figure
fenetre: -2 ; 10 ; -1 ; 2.8
taille: moyenne
description: Three rods A, B and C; three discs are stacked on rod A, from the largest at the bottom to the smallest at the top.
---
P0 = point(0, 0, visible=faux)
P1 = point(0, 2.6, visible=faux)
segment(P0, P1, couleur="gris", epaisseur=3)
texte(0, -0.5, "A")
P2 = point(4, 0, visible=faux)
P3 = point(4, 2.6, visible=faux)
segment(P2, P3, couleur="gris", epaisseur=3)
texte(4, -0.5, "B")
P4 = point(8, 0, visible=faux)
P5 = point(8, 2.6, visible=faux)
segment(P4, P5, couleur="gris", epaisseur=3)
texte(8, -0.5, "C")
P6 = point(-1.8, 0, visible=faux)
P7 = point(9.8, 0, visible=faux)
segment(P6, P7, couleur="gris", epaisseur=3)
P8 = point(-1.5, 0, visible=faux)
P9 = point(1.5, 0, visible=faux)
P10 = point(1.5, 0.5, visible=faux)
P11 = point(-1.5, 0.5, visible=faux)
polygone(P8, P9, P10, P11, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P12 = point(-1.1, 0.6, visible=faux)
P13 = point(1.1, 0.6, visible=faux)
P14 = point(1.1, 1.1, visible=faux)
P15 = point(-1.1, 1.1, visible=faux)
polygone(P12, P13, P14, P15, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P16 = point(-0.7, 1.2, visible=faux)
P17 = point(0.7, 1.2, visible=faux)
P18 = point(0.7, 1.7, visible=faux)
P19 = point(-0.7, 1.7, visible=faux)
polygone(P16, P17, P18, P19, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
```

For every integer ~n>=1~, let ~h_n~ be the **minimum** number of moves needed to transfer a stack of ~n~ discs from one rod to another.

1. Determine ~h_1~, ~h_2~ and ~h_3~.
2. Justify that, for every integer ~n>=1~, ~h_{n+1}=2h_n+1~. Explain why it is impossible to do better.
3. Using the sequence with general term ~h_n+1~, express ~h_n~ in terms of ~n~.
4. One disc is moved per second. How many years are needed for a stack of ~64~ discs? What is the largest stack that can be transferred in one hour at most?

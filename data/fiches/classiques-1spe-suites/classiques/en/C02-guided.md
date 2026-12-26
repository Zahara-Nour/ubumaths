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

1. Small stacks.
   a. Write down ~h_1~. Describe the moves for ~2~ discs and check that ~h_2=3~.
   b. Find a sequence of ~7~ moves for ~3~ discs.
2. There are ~n+1~ discs on rod ~A~.
   a. First, the ~n~ smallest discs are transferred to rod ~B~. Describe how to finish and show that ~2h_n+1~ moves are needed in all with this method.
   b. At the moment when the largest disc is moved, where are the other ~n~ discs? Deduce that it cannot be done in fewer than ~2h_n+1~ moves.
   c. Deduce a relation between ~h_{n+1}~ and ~h_n~, then work out ~h_3~, ~h_4~ and ~h_5~.
3. For every integer ~n>=1~, let ~v_n=h_n+1~.
   a. Show that the sequence ~(v_n)~ is geometric. Give its common ratio and ~v_1~.
   b. Express ~v_n~ in terms of ~n~, then show that ~h_n=2^n-1~.
4. A legend goes with this game: monks are moving a stack of ~64~ discs, one disc per second, and the world will end when they have finished. How many years do they need? Take ~365~ days in a year.

   Source: Journal des Débats, 27 December 1883, when the game invented by Édouard Lucas came out.

5. One disc is moved per second, for one hour at most. What is the largest number of discs in a stack that can be completely transferred?

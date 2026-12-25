Draw a square of side ~10~ cm. Join the midpoints of its sides: this gives a second square. Do the same with this second square, and so on. The first four squares are shown below.

```figure
fenetre: -0.6 ; 10.6 ; -1.7 ; 10.4
taille: petite
description: Four nested squares: the vertices of each square are the midpoints of the sides of the previous one. The largest has side 10 cm.
---
P0 = point(0, 0, visible=faux)
P1 = point(10, 0, visible=faux)
P2 = point(10, 10, visible=faux)
P3 = point(0, 10, visible=faux)
polygone(P0, P1, P2, P3, couleur="bleu", epaisseur=2)
P4 = point(5, 0, visible=faux)
P5 = point(10, 5, visible=faux)
P6 = point(5, 10, visible=faux)
P7 = point(0, 5, visible=faux)
polygone(P4, P5, P6, P7, couleur="orange", epaisseur=2)
P8 = point(7.5, 2.5, visible=faux)
P9 = point(7.5, 7.5, visible=faux)
P10 = point(2.5, 7.5, visible=faux)
P11 = point(2.5, 2.5, visible=faux)
polygone(P8, P9, P10, P11, couleur="bleu", epaisseur=2)
P12 = point(7.5, 5, visible=faux)
P13 = point(5, 7.5, visible=faux)
P14 = point(2.5, 5, visible=faux)
P15 = point(5, 2.5, visible=faux)
polygone(P12, P13, P14, P15, couleur="orange", epaisseur=2)
texte(5, -0.9, "10 cm")
```

The squares are numbered from ~0~. For every natural number ~n~, let ~c_n~ be the side length of square number ~n~, in centimetres. So ~c_0=10~.

1. The side length.
   a. Using Pythagoras' theorem, show that ~c_1=5sqrt(2)~.
   b. Show that, for every natural number ~n~, $c_{n+1}=\dfrac{c_n}{\sqrt{2}}$.
   c. What type of sequence is ~(c_n)~? Express ~c_n~ in terms of ~n~.
2. The area. Let ~a_n~ be the area of square number ~n~, in $\text{cm}^2$.
   a. Show that $a_n=\dfrac{100}{2^n}$.
   b. What is the first square whose area is less than ~0.1~ $\text{cm}^2$? How many squares have then been drawn?
3. The perimeters. Let $q=\dfrac{1}{\sqrt{2}}$ and let ~L_n~ be the sum of the perimeters of the first ~n~ squares, with ~n>=1~.
   a. Show that $L_n=40\times\dfrac{1-q^n}{1-q}$.
   b. Show that $\dfrac{1}{1-q}=2+\sqrt{2}$.
   c. Deduce that, for every integer ~n>=1~:

      $$L_n<40(2+\sqrt{2})$$

4. You have a piece of string ~1.40~ m long. Is it long enough to cover the outline of all the squares drawn, however many there are?

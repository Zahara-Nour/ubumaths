We take a prime number ~p~ and an integer $a\geqslant1$. We will prove that ~p~ always divides $a^p-a$ by counting bead necklaces: this is **Fermat's little theorem**.

**Rows and families.** We have beads of ~a~ colours, in unlimited supply. A **row** of ~p~ beads is a ~p~-tuple of colours. Each colour is written as a letter: BBO means two blue beads followed by one orange bead. To **shift** a row by ~1~ is to move its first bead to the end; to shift by ~k~ is to do this ~k~ times. Shifting by ~p~ gives the original row again. The **family** of a row is the set of rows obtained by shifting it. For example, the family of BBO is made up of BBO, BOB and OBB.

**Necklaces.** We close a row to make a necklace. Two rows give the same necklace, up to a rotation, when they are in the same family. On the figure, we read BBOBO clockwise starting from the top bead, and BOBOB starting from the next one.

```figure
fenetre: -2.2 ; 2.2 ; -1.9 ; 2.2
description: A circular necklace of 5 beads. Clockwise from the top: blue, blue, orange, blue, orange, marked with the letters B, B, O, B, O.
---
segment(point(0.291, 1.288, visible=faux), point(1.135, 0.675, visible=faux), couleur="gris", epaisseur=2)
segment(point(1.315, 0.121, visible=faux), point(0.993, -0.871, visible=faux), couleur="gris", epaisseur=2)
segment(point(0.522, -1.214, visible=faux), point(-0.522, -1.214, visible=faux), couleur="gris", epaisseur=2)
segment(point(-0.993, -0.871, visible=faux), point(-1.315, 0.121, visible=faux), couleur="gris", epaisseur=2)
segment(point(-1.135, 0.675, visible=faux), point(-0.291, 1.288, visible=faux), couleur="gris", epaisseur=2)
cercle(point(0, 1.5, visible=faux), rayon=0.36, couleur="bleu", epaisseur=3)
texte(0, 1.5, "B", couleur="bleu")
cercle(point(1.427, 0.464, visible=faux), rayon=0.36, couleur="bleu", epaisseur=3)
texte(1.427, 0.464, "B", couleur="bleu")
cercle(point(0.882, -1.214, visible=faux), rayon=0.36, couleur="orange", epaisseur=3)
texte(0.882, -1.214, "O", couleur="orange")
cercle(point(-0.882, -1.214, visible=faux), rayon=0.36, couleur="bleu", epaisseur=3)
texte(-0.882, -1.214, "B", couleur="bleu")
cercle(point(-1.427, 0.464, visible=faux), rayon=0.36, couleur="orange", epaisseur=3)
texte(-1.427, 0.464, "O", couleur="orange")
```

1. **The size of the families.** For rows of ~4~ beads, compare the family of BBOO and that of BOBO. Now suppose that ~p~ is prime. Prove that a row whose beads are not all of the same colour has a family of exactly ~p~ rows. You may let ~s~ be the smallest integer, between ~1~ and ~p~, such that shifting by ~s~ gives the row again, and write the Euclidean division of ~p~ by ~s~.
2. **The theorem and the necklaces.** Deduce that, if ~p~ is prime, then ~p~ divides $a^p-a$. Express in terms of ~a~ and ~p~ the number of different necklaces, up to a rotation. How many necklaces of ~5~ beads can be made with ~3~ colours?
3. **A test for prime numbers.** Show that ~9~ is not prime by calculating only the remainder of the division of $2^9-2$ by ~9~. A student suggests: "If ~n~ divides $2^n-2$, then ~n~ is prime." In Python, `pow(2, n, n)` returns the remainder of the Euclidean division of $2^n$ by ~n~. Test this suggestion with $n=341=11\times31$, then conclude.

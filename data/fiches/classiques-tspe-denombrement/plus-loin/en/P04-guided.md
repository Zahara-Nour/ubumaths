We take a prime number ~p~ and an integer $a\geqslant1$. We owe to Pierre de Fermat, in the 17th century, a result which amounts to saying that ~p~ always divides $a^p-a$. We will prove it without any calculation on powers: all we have to do is thread beads.

**Rows.** We have beads of ~a~ different colours, in unlimited supply. A **row** of ~p~ beads is a ~p~-tuple of colours. Each colour is written as a letter: BBO means two blue beads followed by one orange bead.

**Shifting.** To shift a row by ~1~ is to move its first bead to the end. For example, BBO becomes BOB, then OBB, then BBO again. To shift by ~k~ is to do this ~k~ times; shifting a row of ~p~ beads by ~p~ gives the original row again. The **family** of a row is the set of rows obtained by shifting it.

**The necklace.** We close a row to make a necklace. Two rows give the same necklace, up to a rotation, when they are in the same family. On the figure, we read clockwise. Starting from the top bead, we read BBOBO; starting from the next one, we read BOBOB, which is in the same family.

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

1. **Examples.**
   a. Take ~p=3~ and ~a=2~ colours, B and O. Write the ~8~ rows and group them by families. How many necklaces are there?
   b. Now take rows of ~4~ beads. Write the family of BBOO, then that of BOBO. What do you notice?
2. **The size of a family.** Let ~p~ be a prime number. Take a row of ~p~ beads. Let ~s~ be the smallest integer, between ~1~ and ~p~, such that shifting by ~s~ gives the original row again.
   a. Why does such an integer ~s~ exist?
   b. Write the Euclidean division of ~p~ by ~s~: $p=s\times q+r$, with $0\leqslant r<s$. Explain why shifting by ~r~ gives the original row again. Deduce that ~r=0~, then that ~s=1~ or ~s=p~.
   c. Show that ~s=1~ if, and only if, all the beads have the same colour. The row is then called **one-coloured**. How many rows are there in its family?
   d. Suppose that ~s=p~. Show that the rows obtained by shifting by ~0~, ~1~, ~2~, …, ~p-1~ are all different. How many rows are there in the family?
3. **Fermat's little theorem.** Each row belongs to only one family, because we can go back: shifting by ~k~, then by ~p-k~, gives the original row again.
   a. How many rows are there altogether? How many rows are not one-coloured? Deduce that, if ~p~ is prime, then **~p~ divides $a^p-a$**.
   b. Show that the number of different necklaces, up to a rotation, is $\dfrac{a^p-a}{p}+a$. Calculate this number for ~5~ beads and ~3~ colours.
   c. We accept the following result: if a prime number divides a product of two integers, then it divides at least one of them. Show that, if ~p~ does not divide ~a~, then ~p~ divides $a^{p-1}-1$.
4. **A test for prime numbers.** Let ~n~ be an integer, $n\geqslant2$. We check whether ~n~ divides $2^n-2$.
   a. What can we say if ~n~ does not divide $2^n-2$? Apply this test to ~n=9~.
   b. In Python, `pow(2, n, n)` returns the remainder of the Euclidean division of $2^n$ by ~n~. The instruction `pow(2, 341, 341)` returns ~2~. What can we deduce about $2^{341}-2$?
   c. Calculate $11\times31$. When a number passes the test, must it be prime?
5. **Counting the necklaces with a program.** In the following program, the colours are the numbers from ~0~ to ~a-1~. The instruction `product(range(a), repeat=p)` runs through all the rows, and `x[k:] + x[:k]` is the row `x` shifted by `k`. The set `vues` contains the rows of the families already met.
   a. Fill in the dots. Run `colliers(5, 3)` and compare with question 3) b).

      ```python
      from itertools import product

      def colliers(p, a):
          vues = set()
          total = 0
          for x in product(range(a), repeat=p):
              if x not in vues:
                  total = ............
                  for k in range(p):
                      vues.add(x[k:] + x[:k])
          return total

      print(colliers(5, 3))
      ```

   b. Run `colliers(4, 2)`. Why does the formula of question 3) b) not give this number?

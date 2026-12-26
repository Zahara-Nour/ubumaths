More than two thousand years ago, Euclid described a very fast method for finding the greatest number that divides two given numbers. We can picture it as cutting a rectangle into squares.

**A new tool: the HCF.** The **highest common factor (HCF)** of two non-zero natural numbers is their greatest common divisor. *Example.* The divisors of ~12~ are ~1~, ~2~, ~3~, ~4~, ~6~ and ~12~; those of ~18~ are ~1~, ~2~, ~3~, ~6~, ~9~ and ~18~. The common divisors are ~1~, ~2~, ~3~ and ~6~, so the HCF of ~12~ and ~18~ is ~6~. Also, ~0~ is a multiple of every integer. So the common divisors of ~a~ and ~0~ are the divisors of ~a~: the HCF of ~a~ and ~0~ is ~a~.

1. Tiling without cutting. We want to cover a rectangle measuring ~84~ cm by ~60~ cm with identical square tiles, without cutting any of them. The side of a tile is a whole number of centimetres.
   a. List the divisors of ~84~, then the divisors of ~60~.
   b. Explain why the side of a tile is a common divisor of ~84~ and ~60~. What are the largest possible tiles? How many are needed?
2. Euclid's idea. In the rectangle measuring ~84~ cm by ~60~ cm, we draw the largest possible square. We start again in the rectangle that is left, until nothing is left.

   ```figure
   fenetre: -1 ; 9 ; -0.9 ; 6.4
   description: A rectangle measuring 84 cm by 60 cm cut into squares: one large square on the left, then two medium squares one above the other at the bottom right, then two small squares side by side at the top right.
   ---
   polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 6, visible=faux), point(0, 6, visible=faux), couleur="bleu", remplissage="bleu")
   polygone(point(6, 0, visible=faux), point(8.4, 0, visible=faux), point(8.4, 2.4, visible=faux), point(6, 2.4, visible=faux), couleur="orange", remplissage="orange")
   polygone(point(6, 2.4, visible=faux), point(8.4, 2.4, visible=faux), point(8.4, 4.8, visible=faux), point(6, 4.8, visible=faux), couleur="orange", remplissage="orange")
   polygone(point(6, 4.8, visible=faux), point(7.2, 4.8, visible=faux), point(7.2, 6, visible=faux), point(6, 6, visible=faux), couleur="vert", remplissage="vert")
   polygone(point(7.2, 4.8, visible=faux), point(8.4, 4.8, visible=faux), point(8.4, 6, visible=faux), point(7.2, 6, visible=faux), couleur="vert", remplissage="vert")
   texte(4.2, -0.45, "84", couleur="noir")
   texte(-0.5, 3, "60", couleur="noir")
   ```

   a. Work out the side of the large square, of the medium squares and of the small squares.
   b. Divide ~84~ by ~60~, giving the quotient and the remainder. Do the same with ~60~ and the remainder you found, then once more. Where can you see the quotients in the figure? Where can you see the HCF of ~84~ and ~60~?
3. Why it works. Let ~a~ and ~b~ be two non-zero natural numbers. We write the division of ~a~ by ~b~ with remainder: ~a=bq+r~, where $0\leqslant r<b$.
   a. *Example.* Check that ~84~ and ~60~ have the same common divisors as ~60~ and ~24~.
   b. Let ~d~ be a common divisor of ~b~ and ~r~. Prove that ~d~ divides ~a~.
   c. Let ~d~ be a common divisor of ~a~ and ~b~. Prove that ~d~ divides ~r~.
   d. Deduce that the HCF of ~a~ and ~b~ is equal to the HCF of ~b~ and ~r~.
4. Euclid's algorithm. We replace ~a~ and ~b~ by ~b~ and ~r~, and start again until the remainder is zero. The HCF is the last non-zero remainder (or ~b~ if the first remainder is already zero). *Example.* For ~50~ and ~15~: $50=3\times15+5$, then $15=3\times5+0$, so the HCF of ~50~ and ~15~ is ~5~.
   a. Work out the HCF of ~1071~ and ~462~ with this algorithm.
   b. Explain why we always end up with a remainder of zero.
   c. In Python, `a % b` gives the remainder when `a` is divided by `b`. The function `pgcd(a, b)` must return the HCF of `a` and `b` (PGCD is the French name for the HCF). Fill in the dots, then run `pgcd(87654321, 12345678)`.

      ```python
      def pgcd(a, b):
          while b != ......:
              r = ............
              a = ......
              b = ......
          return a
      ```

   d. Apply the algorithm to ~34~ and ~21~. How many divisions are needed? What do you notice about the quotients? We assume that this is the worst case: for two integers such that $0<b<a\leqslant34$, we never need more divisions.
5. Simplifying a fraction in one go.
   a. Simplify $\dfrac{462}{1071}$ using the HCF found in question 4) a).
   b. Let ~g~ be the HCF of ~a~ and ~b~. We write ~a=gm~ and ~b=gn~, where ~m~ and ~n~ are integers. Let ~d~ be a common divisor of ~m~ and ~n~. Show that $g\times d$ is a common divisor of ~a~ and ~b~.
   c. Deduce that ~d=1~. What can you say about the fraction $\dfrac{m}{n}$?
6. From divisions to buckets. We have two buckets without markings, and a tap. We can fill a bucket, empty it, or pour one bucket into the other until the first is empty or the second is full.
   a. Go back to the divisions in question 4) a). Express the first remainder using ~1071~ and ~462~, then the second remainder using ~462~ and the first one. Deduce a way of writing the HCF as the difference between a multiple of ~462~ and a multiple of ~1071~.
   b. The buckets hold ~5~ L and ~3~ L. Work out $2\times3-5$. Deduce a sequence of moves that gives exactly ~1~ L.
   c. The buckets hold ~9~ L and ~6~ L. Is it possible to get exactly ~4~ L in one bucket? Justify your answer.

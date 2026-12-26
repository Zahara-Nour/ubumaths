More than two thousand years ago, Euclid described a very fast method for finding the greatest number that divides two given numbers.

**A new tool: the HCF.** The **highest common factor (HCF)** of two non-zero natural numbers is their greatest common divisor. *Example.* The divisors of ~12~ are ~1~, ~2~, ~3~, ~4~, ~6~ and ~12~; those of ~18~ are ~1~, ~2~, ~3~, ~6~, ~9~ and ~18~. The common divisors are ~1~, ~2~, ~3~ and ~6~, so the HCF of ~12~ and ~18~ is ~6~. Also, ~0~ is a multiple of every integer. So the common divisors of ~a~ and ~0~ are the divisors of ~a~: the HCF of ~a~ and ~0~ is ~a~.

**Euclid's algorithm.** We divide ~a~ by ~b~, then replace ~a~ and ~b~ by ~b~ and the remainder ~r~. We start again until the remainder is zero. The HCF is the last non-zero remainder (or ~b~ if the first remainder is already zero). *Example.* For ~84~ and ~60~:

$$\begin{align*} 84 &= 1\times60+24 \\ 60 &= 2\times24+12 \\ 24 &= 2\times12+0 \end{align*}$$

The HCF of ~84~ and ~60~ is ~12~. In the figure, a rectangle measuring ~84~ by ~60~ is cut up by drawing the largest possible square each time: one square of side ~60~, two of side ~24~, then two of side ~12~.

```figure
fenetre: -1 ; 9 ; -0.9 ; 6.4
description: A rectangle measuring 84 by 60 cut into squares: one large square on the left, then two medium squares one above the other at the bottom right, then two small squares side by side at the top right.
---
polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 6, visible=faux), point(0, 6, visible=faux), couleur="bleu", remplissage="bleu")
polygone(point(6, 0, visible=faux), point(8.4, 0, visible=faux), point(8.4, 2.4, visible=faux), point(6, 2.4, visible=faux), couleur="orange", remplissage="orange")
polygone(point(6, 2.4, visible=faux), point(8.4, 2.4, visible=faux), point(8.4, 4.8, visible=faux), point(6, 4.8, visible=faux), couleur="orange", remplissage="orange")
polygone(point(6, 4.8, visible=faux), point(7.2, 4.8, visible=faux), point(7.2, 6, visible=faux), point(6, 6, visible=faux), couleur="vert", remplissage="vert")
polygone(point(7.2, 4.8, visible=faux), point(8.4, 4.8, visible=faux), point(8.4, 6, visible=faux), point(7.2, 6, visible=faux), couleur="vert", remplissage="vert")
texte(4.2, -0.45, "84", couleur="noir")
texte(-0.5, 3, "60", couleur="noir")
```

1. Let ~a~ and ~b~ be two non-zero natural numbers, and let ~a=bq+r~ be the division of ~a~ by ~b~ with remainder ~r~. Prove that the common divisors of ~a~ and ~b~ are exactly those of ~b~ and ~r~. What can you deduce about the HCFs?
2. Work out the HCF of ~1071~ and ~462~ with Euclid's algorithm. Explain why the algorithm always stops, whatever the two starting numbers, and why the number obtained is indeed the HCF.
3. Simplify $\dfrac{462}{1071}$ in one go. Prove that, if we divide the numerator and the denominator of a fraction by their HCF, the fraction obtained is always in its simplest form.
4. We have two buckets without markings, and a tap. We can fill a bucket, empty it, or pour one bucket into the other until the first is empty or the second is full. With a ~5~ L bucket and a ~3~ L bucket, how can we get exactly ~1~ L? With a ~9~ L bucket and a ~6~ L bucket, is it possible to get exactly ~4~ L in one bucket? Justify your answer.

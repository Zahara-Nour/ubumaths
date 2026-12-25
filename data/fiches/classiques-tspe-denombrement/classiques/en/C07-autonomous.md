We place ~n~ points on a circle, with $n\geqslant1$, and draw all the chords that join them two by two. We assume that three chords never pass through the same point inside the disc: if this happens, we move one of the points slightly. Let $R(n)$ be the number of regions into which the disc is then divided. With a single point, there is no chord: $R(1)=1$.

```figure
fenetre: -2.4 ; 7.4 ; -3 ; 2.4
taille: grande
description: Two circles side by side. On the first, 3 points and the 3 chords that join them. On the second, 4 points and the 6 chords that join them.
---
cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
segment(point(0.347, 1.97, visible=faux), point(-1.879, -0.684, visible=faux), couleur="bleu")
segment(point(0.347, 1.97, visible=faux), point(1.532, -1.286, visible=faux), couleur="bleu")
segment(point(-1.879, -0.684, visible=faux), point(1.532, -1.286, visible=faux), couleur="bleu")
A1 = point(0.347, 1.97, etiquette="aucune", couleur="noir")
A2 = point(-1.879, -0.684, etiquette="aucune", couleur="noir")
A3 = point(1.532, -1.286, etiquette="aucune", couleur="noir")
cercle(point(5, 0, visible=faux), rayon=2, couleur="noir")
segment(point(6.286, 1.532, visible=faux), point(3.468, 1.286, visible=faux), couleur="bleu")
segment(point(6.286, 1.532, visible=faux), point(3.362, -1.147, visible=faux), couleur="bleu")
segment(point(6.286, 1.532, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
segment(point(3.468, 1.286, visible=faux), point(3.362, -1.147, visible=faux), couleur="bleu")
segment(point(3.468, 1.286, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
segment(point(3.362, -1.147, visible=faux), point(6.532, -1.286, visible=faux), couleur="bleu")
B1 = point(6.286, 1.532, etiquette="aucune", couleur="noir")
B2 = point(3.468, 1.286, etiquette="aucune", couleur="noir")
B3 = point(3.362, -1.147, etiquette="aucune", couleur="noir")
B4 = point(6.532, -1.286, etiquette="aucune", couleur="noir")
texte(0, -2.5, "n = 3", couleur="noir")
texte(5, -2.5, "n = 4", couleur="noir")
```

1. Draw figures and find $R(2)$, $R(3)$, $R(4)$ and $R(5)$. What simple formula can be conjectured? Put it to the test with ~6~ points, placed in a rather irregular way.
2. We agree that $\dbinom{n}{k}=0$ if ~k>n~. Prove that, for every integer $n\geqslant1$:

   $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

   *Hint.* Draw the chords one by one, and count how many regions each new chord adds. To count the crossings, notice that ~4~ points on the circle give only one.
3. Where do the powers of ~2~ come from?
   a. Using Pascal's rule, write $R(n)$ as a sum of terms of row ~n-1~ of Pascal's triangle, for $n\geqslant2$. Deduce why the conjecture is true up to ~n=5~ and false for ~n=6~.
   b. Calculate $R(10)$ and explain the result with the symmetry of the triangle. What can be learnt from this exercise?

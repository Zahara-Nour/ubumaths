Plato tells us that the mathematician Theodorus of Cyrene studied the square roots of whole numbers and stopped at $\sqrt{17}$. We can construct these lengths with right-angled triangles which wind into a spiral.

We start from a segment $[OA_1]$ of length ~1~. We draw the triangle $OA_1A_2$ right-angled at $A_1$, with $A_1A_2=1$. Then we draw the triangle $OA_2A_3$ right-angled at $A_2$, with $A_2A_3=1$. We carry on in this way, always turning in the same direction.

```figure
fenetre: -2.2 ; 1.6 ; -0.45 ; 2.2
taille: moyenne
description: The first four triangles of the spiral: they all have the vertex O, and the sides which form the outer edge have length 1.
---
O = point(0, 0, etiquette="bas")
A1 = point(1, 0, etiquette="aucune")
A2 = point(1, 1, etiquette="aucune")
A3 = point(0.293, 1.707, etiquette="aucune")
A4 = point(-0.693, 1.876, etiquette="aucune")
A5 = point(-1.631, 1.53, etiquette="aucune")
segment(O, A1, couleur="bleu", epaisseur=2)
segment(O, A2, couleur="bleu", epaisseur=2)
segment(O, A3, couleur="bleu", epaisseur=2)
segment(O, A4, couleur="bleu", epaisseur=2)
segment(O, A5, couleur="bleu", epaisseur=2)
segment(A1, A2, couleur="orange", epaisseur=2)
angle(O, A1, A2, marque="carre", couleur="orange")
segment(A2, A3, couleur="orange", epaisseur=2)
angle(O, A2, A3, marque="carre", couleur="orange")
segment(A3, A4, couleur="orange", epaisseur=2)
angle(O, A3, A4, marque="carre", couleur="orange")
segment(A4, A5, couleur="orange", epaisseur=2)
angle(O, A4, A5, marque="carre", couleur="orange")
texte(1.23, 0, "A₁")
texte(1.163, 1.163, "A₂")
texte(0.332, 1.934, "A₃")
texte(-0.772, 2.092, "A₄")
texte(-1.799, 1.687, "A₅")
texte(0.5, -0.17, "1")
texte(1.161, 0.58, "1")
texte(0.724, 1.516, "1")
texte(-0.22, 1.971, "1")
texte(-1.263, 1.852, "1")
```

1. The lengths.
   a. Calculate the exact values of $OA_2$, $OA_3$ and $OA_4$.
   b. Let ~n~ be a strictly positive integer. Show that if $OA_n=\sqrt{n}$, then $OA_{n+1}=\sqrt{n+1}$. Explain why we therefore have $OA_n=\sqrt{n}$ for every integer $n\geqslant1$.
   c. Among the lengths $OA_1$, $OA_2$, …, $OA_{17}$, which ones are whole numbers?
2. Write $OA_8$, $OA_{12}$ and $OA_{18}$ in the form $a\sqrt{b}$, where ~a~ and ~b~ are integers and ~b~ is as small as possible. Which of these lengths are whole-number multiples of $OA_2$? Of $OA_3$?
3. The angles. Let ~t_n~ be the measure in degrees of the angle with vertex ~O~ of the triangle $OA_nA_{n+1}$.
   a. Show that $\tan(t_n)=\dfrac{1}{\sqrt{n}}$.
   b. Calculate ~t_1~, ~t_2~ and ~t_3~. Round to one decimal place if necessary.
4. How many triangles can we draw before the spiral overlaps itself? In Python, `degrees(atan(x))` gives, in degrees, the acute angle whose tangent is `x`. The function `angle(n)` must return ~t_n~.

   ```python
   from math import atan, degrees
   from math import sqrt

   def angle(n):
       return degrees(atan(.....))

   n = 0
   total = 0
   while total + angle(n + 1) <= 360:
       n = n + 1
       total = .....
   print(n, total)
   ```

   a. Fill in the dotted parts. What do `n` and `total` represent at the end of the program?
   b. Run the program and answer the question. What is the length of the last segment drawn from ~O~?
5. Tighter and tighter turns. Let ~n~ be a strictly positive integer.
   a. Expand $(\sqrt{n+1}-\sqrt{n})(\sqrt{n+1}+\sqrt{n})$. Deduce that:

      $$\sqrt{n+1}-\sqrt{n}=\dfrac{1}{\sqrt{n+1}+\sqrt{n}}$$

   b. Show that if $n\geqslant2500$, then $OA_{n+1}-OA_n<0.01$.
6. A short cut. We can construct $\sqrt{7}$ with a single right-angled triangle in which the hypotenuse has length ~4~ and one side of the right angle has length $\sqrt{7}$. What is the length of the third side? In the same way, construct $\sqrt{13}$ with a single right-angled triangle in which the sides of the right angle are whole numbers.

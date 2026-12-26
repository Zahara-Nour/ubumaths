Plato tells us that the mathematician Theodorus of Cyrene studied the square roots of whole numbers and stopped at $\sqrt{17}$. We can construct these lengths with right-angled triangles which wind into a spiral.

We start from a segment $[OA_1]$ of length ~1~. We draw the triangle $OA_1A_2$ right-angled at $A_1$, with $A_1A_2=1$, then the triangle $OA_2A_3$ right-angled at $A_2$, with $A_2A_3=1$. We carry on in this way, always turning in the same direction.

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

1. Prove that $OA_n=\sqrt{n}$ for every integer $n\geqslant1$.
2. Write a Python program which calculates how many triangles we can draw before the spiral overlaps itself. What is the length of the last segment drawn from ~O~?

   For the angles, we start the program with the following line. Then `degrees(atan(x))` gives, in degrees, the acute angle whose tangent is `x`.

   ```python
   from math import atan, degrees
   ```

3. The turns are tighter and tighter. By calculating $(\sqrt{n+1}-\sqrt{n})(\sqrt{n+1}+\sqrt{n})$, find all the integers $n\geqslant1$ such that $OA_{n+1}-OA_n<0.01$.
4. Construct a segment of length $\sqrt{7}$, then a segment of length $\sqrt{13}$, with a single right-angled triangle each time. Two sides of this triangle must be whole numbers.

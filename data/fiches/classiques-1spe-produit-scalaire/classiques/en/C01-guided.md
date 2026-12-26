In the 1st century, Heron of Alexandria proved a formula that gives the area of a triangle from its three sides, without measuring any height or angle. In a triangle ~ABC~, let ~a=BC~, ~b=CA~, ~c=AB~ and let ~S~ be the area.

Source: Heron of Alexandria, Metrica, Book I.

**Reminder**: $S=\dfrac{1}{2}ab\sin\gamma$, where $\gamma$ is the angle at the vertex ~C~.

1. An example: ~a=13~, ~b=14~ and ~c=15~.
   a. Use the cosine rule to calculate $\cos\gamma$.
   b. Deduce the exact value of $\sin\gamma$, then the exact value of ~S~.
2. The general case: ~a~, ~b~ and ~c~ are the sides of any triangle.
   a. Express $\cos\gamma$ in terms of ~a~, ~b~ and ~c~.
   b. Show that $4S^2=a^2b^2-a^2b^2\cos^2\gamma$.
   c. Deduce that $16S^2=4a^2b^2-(a^2+b^2-c^2)^2$.
   d. The right-hand side is a difference of two squares. Show that $16S^2=\left((a+b)^2-c^2\right)\left(c^2-(a-b)^2\right)$.
   e. By factorising again, show that ~16S^2~ is equal to $(a+b+c)(a+b-c)(c+a-b)(c-a+b)$.
3. Heron's formula. Let ~p~ be the semi-perimeter of the triangle: $p=\dfrac{a+b+c}{2}$.
   a. Show that ~a+b-c=2(p-c)~. Write ~c+a-b~ and ~c-a+b~ in the same way.
   b. Deduce that $S=\sqrt{p(p-a)(p-b)(p-c)}$.
   c. Use this formula to find again the area of the triangle in question 1), then calculate the exact area of a triangle with sides ~7~, ~8~ and ~9~, and its value to 2 decimal places.
4. The function `aire(a, b, c)` must return the area of the triangle with sides ~a~, ~b~ and ~c~. Complete the dotted parts.

   ```python
   from math import sqrt

   def aire(a, b, c):
       p = .........
       return sqrt(.........)
   ```

5. A surveyor has measured with a chain the sides of a field ~ABCD~ and its diagonal $[AC]$.

   ```figure
   fenetre: -1.5 ; 18 ; -5 ; 12.8
   taille: moyenne
   description: A four-sided field ABCD and its diagonal AC. AB is 130 m, BC is 140 m, CD is 40 m, DA is 130 m and AC is 150 m.
   ---
   A = point(0, 0, etiquette="gauche")
   B = point(6.6, 11.2, etiquette="haut")
   C = point(15, 0, etiquette="droite")
   D = point(12.6, -3.2, etiquette="bas")
   polygone(A, B, C, D, couleur="vert", remplissage="vert", opacite_fond=0.15, epaisseur=2)
   segment(A, C, couleur="noir", trait="tirets")
   texte(2.8, 6.1, "130 m", ancre="droite")
   texte(11.3, 6.1, "140 m", ancre="gauche")
   texte(14.4, -1.9, "40 m", ancre="gauche")
   texte(5.8, -2.1, "130 m", ancre="haut")
   texte(7, 0.5, "150 m", ancre="bas")
   ```

   a. Calculate the area of each of the triangles ~ABC~ and ~ACD~.
   b. Deduce the area of the field, in square metres and then in hectares (~1~ ha = ~10000~ m²).
6. A maximum problem. Consider the triangles with one side of length ~a=6~ and with perimeter ~16~.
   a. Show that ~b+c=10~, then that ~S^2=16(bc-16)~.
   b. Express ~bc~ in terms of ~b~ only. For which value of ~b~ is this product greatest?
   c. Which triangle has the greatest area, and what is this area?

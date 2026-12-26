In the 1st century, Heron of Alexandria proved a formula that gives the area of a triangle from its three sides, without measuring any height or angle. In a triangle ~ABC~, let ~a=BC~, ~b=CA~, ~c=AB~, let ~S~ be the area and let $p=\dfrac{a+b+c}{2}$ be the semi-perimeter.

Source: Heron of Alexandria, Metrica, Book I.

**Reminder**: $S=\dfrac{1}{2}ab\sin\gamma$, where $\gamma$ is the angle at the vertex ~C~.

1. In this question, ~a=13~, ~b=14~ and ~c=15~. Calculate $\cos\gamma$, then the exact value of ~S~.
2. Prove **Heron's formula**, which is true in any triangle: $S=\sqrt{p(p-a)(p-b)(p-c)}$. You may express ~16S^2~ in terms of ~a~, ~b~ and ~c~, then factorise differences of two squares.
3. A surveyor has measured with a chain the sides of a field ~ABCD~ and its diagonal $[AC]$. Calculate the area of this field in hectares (~1~ ha = ~10000~ m²).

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

4. Among all the triangles with one side of length ~6~ and with perimeter ~16~, which one has the greatest area? What is this area?

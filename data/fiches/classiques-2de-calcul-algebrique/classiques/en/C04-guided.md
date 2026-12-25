Hippocrates of Chios was a Greek mathematician of the 5th century BC (not the physician, who had the same name). He studied regions shaped like a crescent moon, called **lunes**.

The triangle $ABC$ has a right angle at $A$. We draw a semicircle with diameter $[BC]$ on the same side as $A$, and semicircles with diameters $[AB]$ and $[AC]$ outside the triangle. The two lunes are shown in orange.

```figure
fenetre: -2 ; 11.6 ; -1.2 ; 7.2
taille: moyenne
description: A triangle ABC with a right angle at A, in blue. The semicircle with diameter BC is drawn on the same side as A. The semicircles with diameters AB and AC are drawn outside the triangle. Between each small semicircle and the large one, a crescent-shaped region is coloured orange.
---
A = point(3.6, 4.8, etiquette="aucune")
B = point(0, 0, etiquette="aucune")
C = point(10, 0, etiquette="aucune")
texte(3.35, 5.8, "A")
texte(-0.55, -0.55, "B")
texte(10.55, -0.55, "C")
I = point(1.8, 2.4, visible=faux)
J = point(6.8, 2.4, visible=faux)
K = point(5, 0, visible=faux)
petit = arc(A, I, B, couleur="orange", epaisseur=2)
moyen = arc(C, J, A, couleur="orange", epaisseur=2)
grand = arc(C, K, B, couleur="noir", epaisseur=2)
zone(A, petit, B, grand, remplissage="orange", opacite_fond=0.4)
zone(C, moyen, A, grand, remplissage="orange", opacite_fond=0.4)
polygone(A, B, C, couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
angle(B, A, C, marque="carre", couleur="bleu")
```

1. An example. We take $AB=6$ cm and $AC=8$ cm.
   a. Why does the large semicircle go through the point $A$?
   b. Work out $BC$.
2. The areas, in this example. Give exact values, in cm².
   a. Work out the area of the triangle $ABC$, then the area of each of the three half-discs.
   b. The whole figure is made of the triangle and the two small half-discs. What is left when the large half-disc is removed from it?
   c. Deduce the total area of the two lunes. What do you notice?
3. The general case. The lengths $AB$ and $AC$ can now be anything.
   a. Show that the area of a half-disc built on a side of length ~d~ is $\dfrac{\pi d^2}{8}$.
   b. Show that the total area of the two lunes is equal to the area of $ABC$ plus $\dfrac{\pi}{8}(AB^2+AC^2-BC^2)$.
   c. Conclude.
4. The lunes of the square. We draw the circle through the vertices of a square of side ~s~, then a semicircle outside the square on each side.

   ```figure
   fenetre: -2.15 ; 2.15 ; -2.15 ; 2.15
   taille: petite
   description: A blue square of side s and the circle through its four vertices. Outside the square, a semicircle is drawn on each side. Between each semicircle and the circle, a crescent-shaped region is coloured orange.
   ---
   N1 = point(1, 1, visible=faux)
   N2 = point(-1, 1, visible=faux)
   N3 = point(-1, -1, visible=faux)
   N4 = point(1, -1, visible=faux)
   O = point(0, 0, visible=faux)
   T1 = point(0, 1, visible=faux)
   T2 = point(-1, 0, visible=faux)
   T3 = point(0, -1, visible=faux)
   T4 = point(1, 0, visible=faux)
   rond = cercle(O, passant=N1, couleur="noir", epaisseur=2)
   arc1 = arc(N1, T1, N2, couleur="orange", epaisseur=2)
   zone(N1, arc1, N2, rond, remplissage="orange", opacite_fond=0.4)
   arc2 = arc(N2, T2, N3, couleur="orange", epaisseur=2)
   zone(N2, arc2, N3, rond, remplissage="orange", opacite_fond=0.4)
   arc3 = arc(N3, T3, N4, couleur="orange", epaisseur=2)
   zone(N3, arc3, N4, rond, remplissage="orange", opacite_fond=0.4)
   arc4 = arc(N4, T4, N1, couleur="orange", epaisseur=2)
   zone(N4, arc4, N1, rond, remplissage="orange", opacite_fond=0.4)
   polygone(N1, N2, N3, N4, couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   texte(0, -0.78, "s")
   texte(0.83, 0, "s")
   ```

   a. Write the diagonal of the square in terms of ~s~. Show that the area of the disc is $\dfrac{\pi s^2}{2}$.
   b. Work out the total area of the four half-discs.
   c. Deduce the total area of the four lunes, then the area of just one.
5. Other shapes on the sides. We now build an equilateral triangle on each side of $ABC$, on the outside.
   a. Show that an equilateral triangle of side ~d~ has height $\dfrac{d\sqrt{3}}{2}$ and area $\dfrac{\sqrt{3}}{4}d^2$.
   b. Show that the area of the equilateral triangle built on $[BC]$ is the sum of the areas of the other two.
   c. The equilateral triangles are replaced by another shape. Its area is $k\times d^2$, where ~d~ is the length of the side and ~k~ is a number which does not depend on the side. Is the result still true?

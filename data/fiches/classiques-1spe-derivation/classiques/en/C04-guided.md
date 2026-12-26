In 1615, in a book about wine barrels, Kepler looks for the largest cylinder that can be placed inside a sphere. We first study a sphere with centre ~O~ and radius ~6~ cm. The edges of the two bases of the cylinder are on the sphere. Let ~x~ be its height and ~r~ the radius of its bases, in centimetres. The figure is a cross-section by a plane containing the axis of the cylinder.

Source: J. Kepler, Nova stereometria doliorum vinariorum, 1615.

```figure
fenetre: -8.8 ; 6.6 ; -6.4 ; 6.4
taille: moyenne
description: Cross-section of the sphere and the cylinder by a plane containing the axis of the cylinder: a circle with centre O and a rectangle whose four vertices are on the circle. H is the centre of one base, A is a vertex of the rectangle; the triangle OHA is shaded.
---
O = point(0, 0, etiquette="bas")
H = point(0, 4.5, etiquette="haut")
A = point(3.968, 4.5, etiquette="haut-droite")
B = point(-3.968, 4.5, visible=faux)
C = point(-3.968, -4.5, visible=faux)
D = point(3.968, -4.5, visible=faux)
cercle(O, 6, couleur="noir")
polygone(O, H, A, couleur="orange", remplissage="orange", opacite_fond=0.3)
polygone(A, B, C, D, couleur="bleu", epaisseur=2)
angle(O, H, A, marque="carre", couleur="orange")
B1 = point(-7.2, 4.5, visible=faux)
C1 = point(-7.2, -4.5, visible=faux)
segment(B, B1, couleur="gris", trait="pointilles")
segment(C, C1, couleur="gris", trait="pointilles")
segment(B1, C1, couleur="noir")
segment(B1, point(-7.45, 3.9, visible=faux), couleur="noir")
segment(B1, point(-6.95, 3.9, visible=faux), couleur="noir")
segment(C1, point(-7.45, -3.9, visible=faux), couleur="noir")
segment(C1, point(-6.95, -3.9, visible=faux), couleur="noir")
texte(-7.9, 0, "x")
texte(1.9, 3.8, "r")
texte(2.6, 1.8, "6")
```

1. The radius of the bases.
   a. Between which values can the height ~x~ vary?
   b. Express ~OH~ in terms of ~x~, then show that $r^2=36-\dfrac{x^2}{4}$.
2. Deduce that the volume of the cylinder, in cubic centimetres, is:

   $$V(x)=\pi\left(36x-\dfrac{x^3}{4}\right)$$

3. The maximum volume.
   a. Calculate $V'(x)$.
   b. Show that $V'(x)=\dfrac{3\pi}{4}(48-x^2)$ and study its sign on $]0\,;12[$.
   c. Draw up the variation table of ~V~. For which height is the volume greatest?
4. The dimensions of the largest cylinder.
   a. Calculate the exact value of its radius and of its volume. Give its dimensions correct to two decimal places and its volume correct to one decimal place.
   b. What proportion of the volume of the sphere does it fill? Give the exact value, then the value rounded to the nearest ~0.1~%.
   c. Show that its diameter is equal to $\sqrt{2}$ times its height.
5. Let ~R~ be a strictly positive number. The sphere now has radius ~R~.
   a. Show that the volume of the cylinder of height ~x~ is $V(x)=\pi\left(R^2x-\dfrac{x^3}{4}\right)$, where ~0<x<2R~.
   b. For which height is this volume greatest?
   c. Do the results of questions 4) b) and 4) c) change?

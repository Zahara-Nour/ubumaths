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

1. Express the volume ~V(x)~ of the cylinder in terms of its height ~x~ only, and state the possible values of ~x~.
2. Find the height, the radius and the volume of the largest cylinder.
3. What proportion of the volume of the sphere does this cylinder fill? What is the ratio of its diameter to its height?
4. Do the answers to question 3) change if the sphere has any radius ~R~?

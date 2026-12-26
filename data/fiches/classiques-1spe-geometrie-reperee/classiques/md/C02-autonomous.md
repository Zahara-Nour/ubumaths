Une échelle de ~5~ m est appuyée contre un mur vertical et glisse sur le sol, de la position verticale à la position horizontale. Un chat est assis sur un barreau et ne bouge pas de ce barreau.

On choisit un repère orthonormé d'origine ~O~, au pied du mur ; l'unité est le mètre. Le pied de l'échelle est $A(a\,;0)$ et son sommet est $B(0\,;b)$, avec ~a>=0~ et ~b>=0~.

```figure
fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
taille: moyenne
description: Un mur vertical, le sol horizontal et une échelle dans trois positions. Sur la position du milieu, le pied est A, le sommet est B et le milieu est M.
---
O = point(0, 0, etiquette="bas-gauche")
segment(O, point(0, 5.3, visible=faux), couleur="noir", epaisseur=2)
segment(O, point(5.5, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.4, 0, visible=faux), point(0, 4.8, visible=faux), couleur="gris", trait="tirets")
segment(point(4.4, 0, visible=faux), point(0, 2.375, visible=faux), couleur="gris", trait="tirets")
A = point(3.2, 0, etiquette="bas")
B = point(0, 3.842, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
M = point(1.6, 1.921, etiquette="haut-droite")
texte(-0.5, 5, "mur")
texte(5.1, -0.35, "sol")
```

1. Le chat est au milieu ~M~ de l'échelle. Calculer ~OM~, puis déterminer exactement l'ensemble des points par lesquels il passe. Ne pas oublier la réciproque.
2. Le chat est maintenant au point ~P~ de l'échelle situé à ~1~ m du pied ~A~. Exprimer les coordonnées de ~P~ en fonction de ~a~ et ~b~. Montrer que ~P~ parcourt l'ensemble des points $(x\,;y)$ tels que ~x>=0~, ~y>=0~ et $\dfrac{x^2}{16}+y^2=1$. Est-ce une partie d'un cercle de centre ~O~ ?
3. Où se trouve le point $\left(\dfrac{x}{4}\,;y\right)$ lorsque $(x\,;y)$ sont les coordonnées de ~P~ ? En déduire comment tracer le chemin de ~P~ à partir d'un quart de cercle.

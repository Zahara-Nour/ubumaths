A gutter is made from a long strip of sheet metal, ~30~ cm wide. It is folded into three strips of ~10~ cm: a horizontal base and two raised sides. Each side makes the same angle ~\theta~, in radians, with the horizontal, and $0\leqslant\theta\leqslant\dfrac{\pi}{2}$. The larger the area of the cross-section, the more water the gutter carries. The figure shows this cross-section.

```figure
fenetre: -3.1 ; 3.1 ; -0.6 ; 1.7
taille: moyenne
description: Cross-section of the gutter: a horizontal base of 10 cm and two raised sides of 10 cm. Each side makes the angle θ with the horizontal, drawn dashed. The dotted line at the top is the opening.
---
S0 = point(-2.532, 1.286, visible=faux)
S1 = point(-1, 0, visible=faux)
S2 = point(1, 0, visible=faux)
S3 = point(2.532, 1.286, visible=faux)
polygone(S0, S1, S2, S3, couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
segment(S0, S3, couleur="bleu", trait="pointilles", epaisseur=2)
segment(S0, S1, couleur="noir", epaisseur=3)
segment(S1, S2, couleur="noir", epaisseur=3)
segment(S2, S3, couleur="noir", epaisseur=3)
H1 = point(2.7, 0, visible=faux)
H2 = point(-2.7, 0, visible=faux)
segment(S2, H1, couleur="gris", trait="tirets")
segment(S1, H2, couleur="gris", trait="tirets")
angle(H1, S2, S3, couleur="rouge")
angle(S0, S1, H2, couleur="rouge")
texte(1.752, 0.274, "θ", couleur="rouge")
texte(-1.752, 0.274, "θ", couleur="rouge")
texte(0, -0.25, "10 cm")
texte(1.223, 0.84, "10 cm")
texte(-1.223, 0.84, "10 cm")
```

1. Determine the angle ~\theta~ for which the area of the cross-section is greatest. Give this area in cm²: exact value and rounded to one decimal place.
2. Do the three strips really have to be equal? Now fold two sides of the same width ~x~, in cm, with ~0<x<15~. The angle ~\theta~ is in $\left]0\,;\dfrac{\pi}{2}\right]$.
   a. Express the area of the cross-section in terms of ~x~ and ~\theta~. Keep ~\theta~ fixed: for which width ~x~ is this area greatest? Express this maximum in terms of ~\theta~.
   b. Which of all these folds is the best?
3. Can we do better by bending the same strip into a semicircle? Give the gain as a percentage, to the nearest whole number.

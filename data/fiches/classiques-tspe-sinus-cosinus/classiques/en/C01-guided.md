A gutter is made from a long strip of sheet metal, ~30~ cm wide. It is folded into three strips of ~10~ cm: a horizontal base and two raised sides. Each side makes the same angle ~\theta~, in radians, with the horizontal, and $0\leqslant\theta\leqslant\dfrac{\pi}{2}$. Which fold lets the most water through? The figure shows the cross-section of the gutter.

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

1. The area of the cross-section.
   a. Express, in terms of ~\theta~, the height of the cross-section and the width of the opening, in cm.
   b. Let $A(\theta)$ be the area of the cross-section, in cm². Show that $A(\theta)=100\sin\theta\,(1+\cos\theta)$.
   c. Calculate $A(0)$, $A\left(\dfrac{\pi}{4}\right)$ and $A\left(\dfrac{\pi}{2}\right)$. Are vertical sides the best choice?
2. The best angle.
   a. Show that $A'(\theta)=100(2\cos^2\theta+\cos\theta-1)$.
   b. Check that $A'(\theta)=100(2\cos\theta-1)(\cos\theta+1)$.
   c. Draw up the table of variations of ~A~ on $\left[0\,;\dfrac{\pi}{2}\right]$. Give the best angle, then the maximum area: exact value and rounded to one decimal place.
   d. Calculate the width of the opening for this angle. The cross-section is half of which regular polygon?
3. The gutter is folded at this best angle. It is full, and the water flows at ~0.5~ m/s. Calculate the volume of water that passes in one second, in litres, to one decimal place.
4. Do the three strips really have to be equal? Now fold two sides of width ~x~, in cm, with ~0<x<15~. The angle ~\theta~ is in $\left]0\,;\dfrac{\pi}{2}\right]$.
   a. What is the width of the base? Show that the area of the cross-section, in cm², is:

      $$B(x)=30x\sin\theta-x^2\sin\theta\,(2-\cos\theta)$$

   b. Keep ~\theta~ fixed. Show that $B(x)$ is greatest for $x=\dfrac{15}{2-\cos\theta}$, and that this maximum is $225\,g(\theta)$, with $g(\theta)=\dfrac{\sin\theta}{2-\cos\theta}$.
   c. Show that $g'(\theta)=\dfrac{2\cos\theta-1}{(2-\cos\theta)^2}$. Deduce the angle for which $g(\theta)$ is greatest.
   d. Which of all these folds is the best?
5. Now the same strip is bent into a semicircle, without folding it. Calculate the radius, then the area of the cross-section, to one decimal place. Compare with the best fold.

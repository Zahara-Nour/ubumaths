To calculate the volume of a solid, let us cut it into thin slices, perpendicular to a vertical axis. At height ~z~, a slice of very small thickness $\Delta z$ has a volume of about $S(z)\times\Delta z$, where $S(z)$ is the area of the cross-section of the solid. As with the rectangles under a curve, we accept that the volume of the solid between heights ~a~ and ~b~ is:

$$\displaystyle\int_a^b S(z)\,\mathrm{d}z$$

The figure shows a ball with centre ~O~ and radius ~R~, with ~R>0~, cut by a vertical plane through ~O~. The height ~z~ is measured from ~O~: it goes from $-R$ to ~R~.

```figure
fenetre: -3.6 ; 3.6 ; -2.6 ; 2.6
taille: moyenne
description: The ball cut by a vertical plane through its centre O: a circle of radius R. At height z, the cross-section is seen from the side, as a horizontal chord. A right-angled triangle has as sides the height z, half of this chord, and a radius R as hypotenuse.
---
O = point(0, 0, etiquette="bas-gauche")
K = point(0, 1.2, visible=faux)
M = point(1.6, 1.2, visible=faux)
N = point(-1.6, 1.2, visible=faux)
cercle(O, rayon=2, couleur="bleu", epaisseur=2)
segment(point(0, -2.5, visible=faux), point(0, 2.5, visible=faux), couleur="gris", trait="tirets")
segment(point(-2, 0, visible=faux), point(2, 0, visible=faux), couleur="gris", trait="tirets")
segment(N, M, couleur="orange", epaisseur=3)
segment(O, K, couleur="noir", epaisseur=2)
segment(O, M, couleur="noir", epaisseur=2)
angle(O, K, M, marque="carre", couleur="noir", arcRadiusPx=10)
texte(-0.2, 0.6, "z")
texte(1, 0.48, "R")
texte(-1.85, 1.55, "cross-section", couleur="orange", ancre="droite")
```

1. Express the area of the cross-section of the ball at height ~z~. Recover the volume of the ball.
2. A bowl has the shape of a half-ball of radius ~15~ cm. Water is poured into it up to height ~h~, in cm, measured from the bottom, with $0\leqslant h\leqslant15$.
   a. Show that the volume of water, in cm³, is $\dfrac{\pi h^2(45-h)}{3}$.
   b. Prove that exactly one height fills the bowl to half its capacity. Give it to the nearest hundredth.
3. A cylindrical hole is drilled right through the ball of radius ~R~, along the vertical axis through ~O~. What remains is a ring, between heights $-\dfrac{H}{2}$ and $\dfrac{H}{2}$, with $0<H<2R$. Calculate its volume. An orange and the Earth, assumed to be spherical, are drilled so that both rings have the same height: which one has the greater volume?

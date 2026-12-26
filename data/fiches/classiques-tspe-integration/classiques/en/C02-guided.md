To calculate the volume of a solid, let us cut it into thin slices, perpendicular to a vertical axis. At height ~z~, a slice of very small thickness $\Delta z$ has a volume of about $S(z)\times\Delta z$, where $S(z)$ is the area of the cross-section of the solid. As with the rectangles under a curve, we accept that the volume of the solid between heights ~a~ and ~b~ is:

$$\displaystyle\int_a^b S(z)\,\mathrm{d}z$$

We study a ball with centre ~O~ and radius ~R~, with ~R>0~. The height ~z~ is measured from ~O~: it goes from $-R$ to ~R~. The figure shows the ball cut by a vertical plane through ~O~.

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

1. The volume of the ball.
   a. At height ~z~, the cross-section is a disc. Express its radius, then show that $S(z)=\pi(R^2-z^2)$.
   b. Deduce that the volume of the ball is $\dfrac{4}{3}\pi R^3$.
2. Archimedes' cylinder. A cylinder of radius ~R~ and height ~R~ stands on the plane at height ~0~; the centre of its base is ~O~. We remove from it the cone with vertex ~O~ whose base is the top face of the cylinder.
   a. Let ~z~ be a real number in $[0\,;R]$. Show that the cross-section of the cone at height ~z~ is a disc of radius ~z~. Deduce that the remaining solid and the upper half-ball have cross-sections of the same area.
   b. Deduce, without calculating another integral, the volume of the remaining solid, then that of the cone.
   c. The ball fits exactly in a cylinder of radius ~R~ and height $2R$. What fraction of this cylinder does it fill?
3. A cap. We keep the part of the ball between heights $R-h$ and ~R~, with $0\leqslant h\leqslant2R$: this is a cap of height ~h~.
   a. Show that its volume is $V(h)=\dfrac{\pi h^2(3R-h)}{3}$.
   b. Check this formula for ~h=R~ and for $h=2R$.
4. A bowl has the shape of a half-ball of radius ~15~ cm. The water in it forms a cap.
   a. Calculate the capacity of the bowl in cm³ (exact value), then in litres, to the nearest hundredth.
   b. The bowl is filled to half its capacity. Show that the height ~h~ of the water, in cm, satisfies $45h^2-h^3=3\,375$. Prove that this equation has exactly one solution in $[0\,;15]$. Give it to the nearest hundredth.
   c. If the water rises to half the height, ~7.5~ cm, what fraction of the capacity has been poured in?
5. The drilled ball. A cylindrical hole is drilled right through the ball, along the vertical axis through ~O~. What remains is a ring, between heights $-\dfrac{H}{2}$ and $\dfrac{H}{2}$, with $0<H<2R$: its height is ~H~.
   a. Show that the radius of the hole is $\sqrt{R^2-\dfrac{H^2}{4}}$, then that the area of the cross-section of the ring at height ~z~ is $\pi\left(\dfrac{H^2}{4}-z^2\right)$.
   b. Calculate the volume of the ring. An orange and the Earth, assumed to be spherical, are drilled so that both rings are ~6~ cm high. Which one has the greater volume?

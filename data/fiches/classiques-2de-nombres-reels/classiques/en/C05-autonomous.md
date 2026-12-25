With a straightedge and compasses, we can construct the square root of any length. Let ~a~ be a strictly positive number.

We draw a segment $[BC]$ of length ~1+a~ and place on this segment the point ~H~ such that ~BH=1~ and ~HC=a~. We draw a semicircle with diameter $[BC]$, whose centre ~I~ is the midpoint of $[BC]$. The perpendicular to the line $(BC)$ through ~H~ meets this semicircle at ~A~.

```figure
fenetre: -0.5 ; 3.9 ; -0.8 ; 2.1
taille: moyenne
description: A semicircle with diameter BC and centre I. The point H of BC is at distance 1 from B and at distance a from C. The perpendicular to BC at H meets the semicircle at A.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(3.4, 0, etiquette="bas-droite")
H = point(1, 0, etiquette="bas")
I = point(1.7, 0, etiquette="bas")
A = point(1, 1.549, etiquette="haut")
segment(B, C, couleur="noir", epaisseur=2)
arc(I, rayon=1.7, debut=0, fin=180, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
angle(C, H, A, marque="carre", couleur="orange")

segment(point(0, -0.45, visible=faux), point(1, -0.45, visible=faux), couleur="gris")
segment(point(1, -0.45, visible=faux), point(3.4, -0.45, visible=faux), couleur="gris")
segment(point(0, -0.51, visible=faux), point(0, -0.39, visible=faux), couleur="gris")
segment(point(1, -0.51, visible=faux), point(1, -0.39, visible=faux), couleur="gris")
segment(point(3.4, -0.51, visible=faux), point(3.4, -0.39, visible=faux), couleur="gris")
texte(0.5, -0.63, "1")
texte(2.2, -0.63, "a")
```

**Reminders.** To place the midpoint of a segment, we draw its perpendicular bisector: two arcs with the same radius, centred at the endpoints, meet at two points of this line. To draw the perpendicular at ~H~, we use the compasses to place two points of the line at the same distance from ~H~, then we draw the perpendicular bisector of the segment they form.

1. Carry out the construction for ~a=3~, taking ~2~ cm as the unit. Then prove that, for every strictly positive number ~a~, $AH=\sqrt{a}$.
2. Construct a square which has the same area as a rectangle measuring ~2~ cm by ~6~ cm. Justify the construction and give the exact value of the side of this square.
3. Starting from a segment of length ~1~, explain how to construct a segment of length $\dfrac{1+\sqrt{5}}{2}$, then a segment of length $\sqrt{\sqrt{2}}$.
4. Starting from a segment of length ~1~, which of the lengths $\sqrt{2}$, $\dfrac{1}{3}$ and $\sqrt{1+\sqrt{3}}$ can we construct with a straightedge and compasses? Explain.

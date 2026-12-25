With a straightedge and compasses, we can construct the square root of any length. Let ~a~ be a strictly positive number.

We draw a segment $[BC]$ of length ~1+a~ and place on this segment the point ~H~ such that ~BH=1~ and ~HC=a~. Let ~I~ be the midpoint of $[BC]$. We draw a semicircle with diameter $[BC]$. The perpendicular to the line $(BC)$ through ~H~ meets this semicircle at ~A~.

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

**Reminders.** To place the midpoint of $[BC]$, we draw two arcs with the same radius, one with centre ~B~, the other with centre ~C~, which meet on both sides of the segment. The line joining these two points is the perpendicular bisector of $[BC]$. To draw the perpendicular at ~H~, we use the compasses to place two points of the line at the same distance from ~H~, then we draw the perpendicular bisector of the segment they form.

1. Carry out the construction for ~a=3~, taking ~2~ cm as the unit. Measure $[AH]$ and give its length in the chosen unit. Which exact value can be conjectured?
2. A proof. Let ~h=AH~.
   a. Why is the triangle ~ABC~ right-angled at ~A~?
   b. Express ~AB^2~ and ~AC^2~ in terms of ~a~ and ~h~.
   c. Deduce that ~h^2=a~, then that $AH=\sqrt{a}$.
3. Another proof, without using the right angle at ~A~.
   a. Express ~IA~ in terms of ~a~. Show that $IH=\dfrac{|a-1|}{2}$.
   b. Suppose that $a\neq1$. Obtain the equality ~h^2=a~ again in the triangle ~IAH~. What happens when ~a=1~?
4. Numbers between ~0~ and ~1~.
   a. What length ~AH~ do we obtain for $a=\dfrac{1}{4}$? Compare it with ~a~.
   b. Prove that if ~0<a<1~, then $\sqrt{a}>a$.
5. From the rectangle to the square. We carry out the same construction with ~BH=p~ and ~HC=q~, where ~p~ and ~q~ are strictly positive.
   a. Show that ~AH^2=pq~. What can we say about the square with side $[AH]$ and the rectangle with sides ~p~ and ~q~?
   b. Give the side of the square which has the same area as a rectangle measuring ~2~ by ~8~, then ~3~ by ~5~.
6. Linking constructions together, starting from a segment of length ~1~.
   a. Explain how to construct a segment whose length ~x~ satisfies ~x^4=2~. Give an approximate value of ~x~ to two decimal places.
   b. Explain how to construct a segment of length $\dfrac{1+\sqrt{5}}{2}$.

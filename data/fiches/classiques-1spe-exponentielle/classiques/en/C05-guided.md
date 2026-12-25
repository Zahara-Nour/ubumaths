A cable hangs between two poles of the same height, ~20~ m apart. The curve that it forms under its own weight is called a **catenary**. We choose axes on which one unit represents ~10~ m in both directions: the ground is the line with equation ~y=0~ and the poles are at ~x=-1~ and ~x=1~.

```figure
fenetre: -1.5 ; 1.5 ; -0.3 ; 1.7
taille: moyenne
description: Two vertical poles of the same height stand on the ground at x = -1 and x = 1; a cable hangs between their tops and sags in the middle without touching the ground.
---
S1 = point(-1.4, 0, visible=faux)
S2 = point(1.4, 0, visible=faux)
segment(S1, S2, couleur="gris", epaisseur=2)
C0 = point(-1, 1.5431, visible=faux)
C1 = point(-0.9, 1.4331, visible=faux)
C2 = point(-0.8, 1.3374, visible=faux)
C3 = point(-0.7, 1.2552, visible=faux)
C4 = point(-0.6, 1.1855, visible=faux)
C5 = point(-0.5, 1.1276, visible=faux)
C6 = point(-0.4, 1.0811, visible=faux)
C7 = point(-0.3, 1.0453, visible=faux)
C8 = point(-0.2, 1.0201, visible=faux)
C9 = point(-0.1, 1.005, visible=faux)
C10 = point(0, 1, visible=faux)
C11 = point(0.1, 1.005, visible=faux)
C12 = point(0.2, 1.0201, visible=faux)
C13 = point(0.3, 1.0453, visible=faux)
C14 = point(0.4, 1.0811, visible=faux)
C15 = point(0.5, 1.1276, visible=faux)
C16 = point(0.6, 1.1855, visible=faux)
C17 = point(0.7, 1.2552, visible=faux)
C18 = point(0.8, 1.3374, visible=faux)
C19 = point(0.9, 1.4331, visible=faux)
C20 = point(1, 1.5431, visible=faux)
A = point(-1, 0, visible=faux)
B = point(1, 0, visible=faux)
segment(A, C0, couleur="noir", epaisseur=4)
segment(B, C20, couleur="noir", epaisseur=4)
segment(C0, C1, couleur="bleu", epaisseur=2)
segment(C1, C2, couleur="bleu", epaisseur=2)
segment(C2, C3, couleur="bleu", epaisseur=2)
segment(C3, C4, couleur="bleu", epaisseur=2)
segment(C4, C5, couleur="bleu", epaisseur=2)
segment(C5, C6, couleur="bleu", epaisseur=2)
segment(C6, C7, couleur="bleu", epaisseur=2)
segment(C7, C8, couleur="bleu", epaisseur=2)
segment(C8, C9, couleur="bleu", epaisseur=2)
segment(C9, C10, couleur="bleu", epaisseur=2)
segment(C10, C11, couleur="bleu", epaisseur=2)
segment(C11, C12, couleur="bleu", epaisseur=2)
segment(C12, C13, couleur="bleu", epaisseur=2)
segment(C13, C14, couleur="bleu", epaisseur=2)
segment(C14, C15, couleur="bleu", epaisseur=2)
segment(C15, C16, couleur="bleu", epaisseur=2)
segment(C16, C17, couleur="bleu", epaisseur=2)
segment(C17, C18, couleur="bleu", epaisseur=2)
segment(C18, C19, couleur="bleu", epaisseur=2)
segment(C19, C20, couleur="bleu", epaisseur=2)
texte(-1, -0.15, "-1")
texte(0, -0.15, "0")
texte(1, -0.15, "1")
```

We accept that, for every real number ~x~ in the interval $[-1\,;1]$, the height of the cable is given by $f(x)=\dfrac{e^x+e^{-x}}{2}$.

1. Compare ~f(-x)~ and ~f(x)~. What can you deduce about the curve?
2. The shape of the cable.
   a. Show that $f'(x)=\dfrac{e^x-e^{-x}}{2}$.
   b. Study the sign of ~f'(x)~, then draw up the table of variations of ~f~ on $[-1\,;1]$.
   c. How high above the ground, in metres, are the lowest point of the cable and its attachment points? Deduce the **sag** of the cable, that is, the difference between these two heights. Round to the nearest centimetre.
3. Does the cable have the shape of a parabola?
   a. Let $p(x)=1+ax^2$. Determine the real number ~a~ such that the parabola with equation $y=p(x)$ passes through the attachment points. Check that it has the same vertex as the cable.
   b. Compare ~f(0.5)~ and $p(0.5)$. What is the difference, in centimetres? Conclude.
4. Show that, for every real number ~x~ in $[-1\,;1]$, $(f(x))^2-(f'(x))^2=1$.
5. We accept that, for every real number ~x~ in $[0\,;1]$, the length of the cable between the points with ~x~-coordinates ~0~ and ~x~ is equal to ~f'(x)~, in units of the axes. Show that the total length of the cable is $e-\dfrac{1}{e}$ units, then give it in metres, to the nearest centimetre.
6. What is the gradient of the tangent to the cable at the attachment point ~x=1~? Deduce the angle, to the nearest degree, between this tangent and the horizontal.

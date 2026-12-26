A parabolic dish reflects all the rays that arrive parallel to its axis towards a single point, called the **focus**. We prove this property here.

In a coordinate system with perpendicular axes, equal units and origin ~O~, consider the parabola with equation $y=\dfrac{x^2}{4}$ and the point $F(0\,;1)$. Let ~M~ be a point of the parabola with non-zero ~x~-coordinate ~a~. The tangent at ~M~ crosses the ~y~-axis at ~T~.

```figure
fenetre: -3.4 ; 4 ; -2.3 ; 3.9
axes: oui
graduations: non
taille: grande
description: A parabola, a point M on it and the tangent at M, which crosses the y-axis at T. The point F is on the y-axis. A vertical ray comes down to M. The angles to compare are marked.
---
pour i de 0 a 30:
    P[i] = point(-3.75 + i/4, (-3.75 + i/4)^2/4, visible=faux)
pour i de 0 a 29:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
F = point(0, 1, etiquette="gauche")
T = point(0, -1.69, etiquette="gauche")
M = point(2.6, 1.69, etiquette="bas-droite")
D = point(3.6, 2.99, visible=faux)
S = point(2.6, 3.8, visible=faux)
R = point(2.6, 3.2, visible=faux)
droite(T, M, couleur="orange", epaisseur=2)
segment(S, M, couleur="rouge", epaisseur=2)
segment(R, point(2.5, 3.4, visible=faux), couleur="rouge", epaisseur=2)
segment(R, point(2.7, 3.4, visible=faux), couleur="rouge", epaisseur=2)
segment(F, M, couleur="noir", trait="tirets")
angle(D, M, S, couleur="rouge")
angle(M, T, F, couleur="noir", marque="arcs2")
angle(F, M, T, couleur="noir")
texte(2.95, 2.82, "α")
texte(0.3, -0.8, "β")
texte(1.55, 1.03, "γ")
texte(2.05, 3.5, "ray")
```

1. An example: ~a=4~.
   a. Calculate the ~y~-coordinate of ~M~ and find an equation of the tangent at ~M~.
   b. Deduce the coordinates of ~T~.
   c. Calculate the lengths ~FM~ and ~FT~. What do you notice?
2. The general case: ~a~ is any non-zero number.
   a. Show that the tangent at ~M~ has equation $y=\dfrac{a}{2}x-\dfrac{a^2}{4}$.
   b. Deduce the coordinates of ~T~, then show that $FT=1+\dfrac{a^2}{4}$.
   c. Show that $FM^2=\left(\dfrac{a^2}{4}+1\right)^2$. What type of triangle is ~FMT~?
3. The path of the ray. A ray arrives at ~M~ parallel to the ~y~-axis. **Law of reflection**: the incoming ray and the reflected ray are on the same side of the tangent and make the same angle with it, on either side of ~M~. In the figure, $\alpha$ is the angle between the incoming ray and the tangent.
   a. Why are the angles $\alpha$ and $\beta$ equal?
   b. Why are the angles $\beta$ and $\gamma$ equal?
   c. Deduce that the reflected ray passes through ~F~. Does this result depend on the position of ~M~?
   d. What happens to a ray that arrives at ~O~?
4. All parabolas. Let ~k>0~. Now consider the parabola with equation ~y=kx^2~ and the point $F\left(0\,;\dfrac{1}{4k}\right)$.
   a. Show that the tangent at the point ~M~ with non-zero ~x~-coordinate ~a~ crosses the ~y~-axis at the point $T(0\,;-ka^2)$, then calculate ~FT~.
   b. Show that ~FM=FT~. What can we conclude?
5. A parabolic dish has a diameter of ~80~ cm and a depth of ~10~ cm. The origin is placed at the bottom of the dish and the unit is the centimetre. Find ~k~, then the distance between the bottom of the dish and the receiver, which is placed at the focus.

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
angle(F, M, T, couleur="noir")
texte(2.95, 2.82, "α")
texte(1.55, 1.03, "γ")
texte(2.05, 3.5, "ray")
```

**Law of reflection**: the incoming ray and the reflected ray are on the same side of the tangent and make the same angle with it, on either side of ~M~. In the figure, $\alpha$ is the angle between the incoming ray and the tangent, and $\gamma$ is the angle $\widehat{FMT}$.

1. Find the coordinates of ~T~ in terms of ~a~, then prove that the triangle ~FMT~ is isosceles with ~FM=FT~.
2. A ray arrives at ~M~ parallel to the ~y~-axis. Prove that the reflected ray passes through ~F~, whatever the position of ~M~. What happens to a ray that arrives at ~O~?
3. Let ~k>0~. Prove that the same property holds for the parabola with equation ~y=kx^2~ and the point $F\left(0\,;\dfrac{1}{4k}\right)$.
4. A parabolic dish has a diameter of ~80~ cm and a depth of ~10~ cm. How far from the bottom should the receiver be placed?

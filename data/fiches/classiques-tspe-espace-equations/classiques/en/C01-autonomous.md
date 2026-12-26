We establish the formula for the distance from a point to a plane, then we use it to fit a ball inside a tetrahedron. The coordinate system is orthonormal.

```figure
fenetre: -3.7 ; 3.7 ; -1.5 ; 3.2
taille: moyenne
description: A plane P, a point A outside the plane and its orthogonal projection H. Another point M of the plane is joined to A and to H. The angle AHM is a right angle.
---
polygone(point(-3.4, -1.127, visible=faux), point(2.2, -1.127, visible=faux), point(3.4, 1.127, visible=faux), point(-2.2, 1.127, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.18, epaisseur=1)
A = point(0.6, 2.649, etiquette="haut")
H = point(0.6, 0, etiquette="bas-droite")
M = point(-1.9, -0.282, etiquette="bas-gauche")
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="bleu", epaisseur=2)
segment(H, M, couleur="noir", trait="tirets")
segment(point(0.289, -0.035, visible=faux), point(0.289, 0.247, visible=faux), couleur="orange")
segment(point(0.289, 0.247, visible=faux), point(0.6, 0.283, visible=faux), couleur="orange")
texte(2.85, 0.807, "P")
```

1. The plane ~P~ has equation $ax+by+cz+d=0$, where the real numbers ~a~, ~b~ and ~c~ are not all zero. Let ~H~ be the orthogonal projection of the point $A(x_0\,;y_0\,;z_0)$ onto ~P~. Prove that ~AH~ is the shortest distance from ~A~ to the points of ~P~, then that:

   $$AH=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$

2. Consider the planes $P_1$ and $P_2$ with equations $2x-y+2z-3=0$ and $2x+2y-z-3=0$. Find the set of points at equal distances from $P_1$ and $P_2$. Show that it is made up of two planes whose normal vectors are orthogonal.
3. Consider $O(0\,;0\,;0)$, $U(12\,;0\,;0)$, $V(0\,;6\,;0)$ and $W(0\,;0\,;6)$. A ball, inside the tetrahedron ~OUVW~, touches its four faces: the distance from its centre to each of the four planes is equal to the radius ~r~. Find an equation of the plane $(UVW)$, then the centre and the radius of the ball.
4. Check the value of ~r~ by calculating the volume of the tetrahedron in two ways.

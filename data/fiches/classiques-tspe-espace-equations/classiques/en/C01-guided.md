What is the distance from a point to a plane? We calculate it in an example, then we establish a formula. It will let us fit a ball inside a tetrahedron. The coordinate system is orthonormal.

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

1. Consider the plane ~P~ with equation $2x-y+2z-3=0$ and the point $A(4\,;-1\,;6)$.
   a. Give parametric equations of the line that passes through ~A~ and is orthogonal to ~P~. Deduce the coordinates of the orthogonal projection ~H~ of ~A~ onto ~P~, then the distance ~AH~.
   b. Let ~M~ be a point of ~P~. Show that $AM^2=AH^2+HM^2$. Why is ~AH~ called the distance from ~A~ to ~P~?
2. General case. The plane ~R~ has equation $ax+by+cz+d=0$, where $\vec{n}\begin{pmatrix}a\\b\\c\end{pmatrix}$ is not zero. Let ~G~ be the orthogonal projection of a point $E(x_0\,;y_0\,;z_0)$ onto ~R~.
   a. Show that $\overrightarrow{EG}=t\,\vec{n}$, with:

      $$t=-\dfrac{ax_0+by_0+cz_0+d}{a^2+b^2+c^2}$$

   b. Deduce the distance from ~E~ to ~R~:

      $$EG=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$

      Use it to find the result of question 1) a) again.
3. Which side of the plane? Let $k(M)=2x-y+2z-3$ for every point $M(x\,;y\,;z)$. Consider $B(1\,;3\,;-1)$.
   a. Calculate $k(A)$, $k(B)$ and the distance from ~B~ to ~P~.
   b. For every real number ~s~ in $[0\,;1]$, let $M_s$ be the point such that $\overrightarrow{AM_s}=s\,\overrightarrow{AB}$. Express $k(M_s)$ in terms of ~s~. At which point does the segment $[AB]$ cross ~P~?
   c. What does the sign of $k(M)$ tell us?
4. Planes parallel to ~P~.
   a. The plane $P'$ has equation $2x-y+2z+9=0$. Show that it is parallel to ~P~. Calculate the distance from any point of $P'$ to ~P~.
   b. Find the set of points at distance ~2~ from ~P~.
5. The plane ~Q~ has equation $2x+2y-z-3=0$.
   a. Show that a point $M(x\,;y\,;z)$ is at equal distances from ~P~ and ~Q~ if and only if ~y=z~ or $4x+y+z-6=0$.
   b. Show that the two planes obtained have orthogonal normal vectors. We say that they are **perpendicular**.
6. A ball in a tetrahedron. Consider $O(0\,;0\,;0)$, $U(12\,;0\,;0)$, $V(0\,;6\,;0)$ and $W(0\,;0\,;6)$. A ball of radius ~r~, inside the tetrahedron ~OUVW~, touches its four faces: its centre $\Omega$ is at distance ~r~ from each of the four planes.
   a. Check that the plane $(UVW)$ has equation $x+2y+2z-12=0$.
   b. Explain why $\Omega$ has coordinates $(r\,;r\,;r)$. Calculate ~r~.
   c. Check this result. Calculate the volume of the tetrahedron, then the area of the triangle ~UVW~ using the distance from ~O~ to $(UVW)$. Finally, cut ~OUVW~ into four tetrahedra with vertex $\Omega$.

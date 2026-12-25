What shape is the shadow of a cube in the sun? The unit is the metre and the coordinate system, with origin ~A~, is orthonormal. The ground is the plane with equation ~z=0~. On it stands a cube ~ABCDEFGH~ with edge ~2~, where $B(2\,;0\,;0)$, $C(2\,;2\,;0)$ and $D(0\,;2\,;0)$. The vertices ~E~, ~F~, ~G~ and ~H~ are above ~A~, ~B~, ~C~ and ~D~.

The Sun is so far away that its rays are parallel, with direction vector $\vec{u}\begin{pmatrix}1\\2\\-2\end{pmatrix}$. The **shadow** of a point ~M~ is the point $M'$ where the line through ~M~ with direction vector $\vec{u}$ meets the ground.

```figure
fenetre: -2.8 ; 4.2 ; -2.1 ; 3.6
taille: moyenne
description: The cube ABCDEFGH on the ground, with hidden edges dashed. A ray of sunlight, in orange, passes through E and hits the ground at E'.
---
polygone(point(-0.665, 0.575, visible=faux), point(-2.609, -1.121, visible=faux), point(2.104, -2.015, visible=faux), point(4.048, -0.319, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.15, epaisseur=1)
A = point(0, 0, etiquette="haut-droite")
B = point(-0.845, -0.737, etiquette="gauche")
C = point(0.967, -1.081, etiquette="bas")
D = point(1.813, -0.344, etiquette="droite")
E = point(0, 1.827, etiquette="haut-droite")
F = point(-0.845, 1.09, etiquette="gauche")
G = point(0.967, 0.746, etiquette="bas-droite")
H = point(1.813, 1.483, etiquette="droite")
E' = point(1.39, -0.712, etiquette="bas-droite")
segment(A, B, couleur="bleu", trait="tirets")
segment(B, C, couleur="bleu", epaisseur=2)
segment(C, D, couleur="bleu", epaisseur=2)
segment(D, A, couleur="bleu", trait="tirets")
segment(E, F, couleur="bleu", epaisseur=2)
segment(F, G, couleur="bleu", epaisseur=2)
segment(G, H, couleur="bleu", epaisseur=2)
segment(H, E, couleur="bleu", epaisseur=2)
segment(A, E, couleur="bleu", trait="tirets")
segment(B, F, couleur="bleu", epaisseur=2)
segment(C, G, couleur="bleu", epaisseur=2)
segment(D, H, couleur="bleu", epaisseur=2)
segment(point(-1.042, 3.732, visible=faux), point(0, 1.827, visible=faux), couleur="orange", epaisseur=2)
vecteur(point(-1.042, 3.732, visible=faux), point(-0.486, 2.716, visible=faux), couleur="orange", epaisseur=2)
segment(E, E', couleur="orange", epaisseur=2, trait="tirets")
texte(-0.484, 3.344, "u⃗")
```

1. The shadow of a point.
   a. Give parametric equations of the line through $M(a\,;b\,;c)$ with direction vector $\vec{u}$. Show that $M'\left(a+\dfrac{c}{2}\,;b+c\,;0\right)$.
   b. Calculate the coordinates of the shadows $E'$, $F'$, $G'$ and $H'$. What are the shadows of ~A~, ~B~, ~C~ and ~D~?
2. A pole. We replace the cube by a vertical pole $[AE]$, of height ~2~ m.
   a. Calculate the length of its shadow $[AE']$ and the angle, to the nearest tenth of a degree, between the rays and the ground.
   b. What is the length of the shadow of a vertical pole of height ~h~?
3. The shadow of a face. Consider two points ~M~ and ~N~, with $\overrightarrow{MN}\begin{pmatrix}p\\q\\r\end{pmatrix}$.
   a. Show that $\overrightarrow{M'N'}\begin{pmatrix}p+\dfrac{r}{2}\\q+r\\0\end{pmatrix}$. What can you say about the shadows of two parallel segments of the same length?
   b. Show that the shadow of the face ~EFGH~ is a square congruent to this face.
4. The shadow of the cube. We accept without proof that the shadow of the cube, including the face on the ground, is the region bounded by the hexagon $ABF'G'H'D$.
   a. Draw this hexagon seen from above, on a grid. Compare its opposite sides.
   b. Calculate the area of the shadow, then the area of the part that is not under the cube.
5. A wall. A long wall is built in the plane with equation ~y=3~. Part of the shadow of the cube falls on this wall.
   a. Calculate the coordinates of the points $G_1$ and $H_1$ where the rays through ~G~ and through ~H~ hit the wall. Does the ray through ~F~ hit the wall or the ground first?
   b. Let ~I~ be the midpoint of $[FG]$ and ~J~ that of $[DH]$. Show that their shadows $I'$ and $J'$ are at the foot of the wall.
   c. We accept without proof that the shadow on the wall is the quadrilateral $I'G_1H_1J'$. What type of quadrilateral is it? Calculate its area, then the area of the shadow left on the ground.
6. The regular hexagon. The Sun has moved: its rays have direction vector $\vec{v}\begin{pmatrix}1\\1\\-1\end{pmatrix}$. The shadow of the cube falls on a screen perpendicular to the rays. The position of the screen does not change the shape of the shadow. So, for the calculations, we choose the plane ~R~ with equation $x+y-z=0$: the image of a point ~M~ is the point where the line through ~M~ with direction vector $\vec{v}$ meets ~R~.
   a. Check that $\vec{v}$ is normal to ~R~ and is a direction vector of the line $(EC)$. Show that $M(a\,;b\,;c)$ has image $(a+t\,;b+t\,;c-t)$, with $t=\dfrac{c-a-b}{3}$.
   b. Show that ~E~ and ~C~ have the same image ~K~. Calculate its coordinates and those of the images $B_2$, $D_2$ and $G_2$ of ~B~, ~D~ and ~G~. What are the images of ~A~, ~F~ and ~H~?
   c. We accept without proof that the shadow is bounded by the hexagon $AB_2FG_2HD_2$. Show that this hexagon is regular, with centre ~K~. Calculate its area.

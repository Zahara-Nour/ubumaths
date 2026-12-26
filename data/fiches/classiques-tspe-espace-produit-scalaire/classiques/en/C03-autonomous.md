In a triangle, the three altitudes always meet at a single point. In a tetrahedron ~ABCD~, the **altitude** from ~A~ is the line that passes through ~A~ and is orthogonal to the plane $(BCD)$. Two edges are **opposite** if they have no vertex in common, like $[AB]$ and $[CD]$.

```figure
fenetre: -3.7 ; 4.1 ; -2.2 ; 4.5
taille: moyenne
description: A tetrahedron ABCD and its altitude from A, in orange. It meets the plane BCD at a right angle at the point A'.
---
A = point(0.4, 3.734, etiquette="haut")
B = point(-3, -0.254, etiquette="gauche")
C = point(1.8, -1.479, etiquette="bas")
D = point(3.4, 0.592, etiquette="droite")
A' = point(0.4, -0.254, etiquette="bas")
segment(A, B, couleur="bleu", epaisseur=2)
segment(A, C, couleur="bleu", epaisseur=2)
segment(A, D, couleur="bleu", epaisseur=2)
segment(B, C, couleur="bleu", epaisseur=2)
segment(C, D, couleur="bleu", epaisseur=2)
segment(B, D, couleur="bleu", trait="tirets")
segment(B, A', couleur="gris", trait="tirets")
segment(A, A', couleur="orange", epaisseur=2, trait="tirets")
segment(point(0.1, -0.254, visible=faux), point(0.1, 0.018, visible=faux), couleur="orange")
segment(point(0.1, 0.018, visible=faux), point(0.4, 0.018, visible=faux), couleur="orange")
```

1. Prove that the altitudes from ~A~ and from ~B~ meet if and only if the lines $(AB)$ and $(CD)$ are orthogonal. You may use the plane that passes through ~A~ and has normal vector $\overrightarrow{CD}$.
2. Prove that $\overrightarrow{AB}\cdot\overrightarrow{CD}+\overrightarrow{AC}\cdot\overrightarrow{DB}+\overrightarrow{AD}\cdot\overrightarrow{BC}=0$. Deduce that, if two pairs of opposite edges are orthogonal, so is the third. Then show that the four altitudes have a common point.
3. In an orthonormal coordinate system, let $A(-2\,;0\,;0)$, $B(3\,;0\,;0)$, $C(0\,;3\,;0)$ and $D(0\,;2\,;2)$. Show that the four altitudes of the tetrahedron ~ABCD~ have a common point ~H~, and find its coordinates.
4. Find four vertices of a cube that form a tetrahedron whose four altitudes have no common point.

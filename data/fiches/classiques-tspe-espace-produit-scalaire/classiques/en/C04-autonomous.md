A cube has centre ~O~ and edge ~2~. In an orthonormal coordinate system with origin ~O~, whose axes are parallel to the edges, its vertices are the eight points $(\pm1\,;\pm1\,;\pm1)$. The centres of its six faces are $A(1\,;0\,;0)$, $A'(-1\,;0\,;0)$, $B(0\,;1\,;0)$, $B'(0\,;-1\,;0)$, $C(0\,;0\,;1)$ and $C'(0\,;0\,;-1)$. They are the vertices of an **octahedron**, a solid with eight faces.

```figure
fenetre: -3.6 ; 3.6 ; -3.3 ; 3.3
taille: grande
description: A cube drawn in perspective, in grey. The centres A, A', B, B', C and C' of its six faces are the vertices of an octahedron, in blue. Hidden edges are dashed.
---
A = point(-1.008, -0.72, etiquette="aucune")
texte(-0.5, -0.95, "A")
A' = point(1.008, 0.72, etiquette="aucune")
texte(0.5, 0.95, "A'")
B = point(2.4, 0, etiquette="aucune")
texte(2.72, 0, "B")
B' = point(-2.4, 0, etiquette="aucune")
texte(-2.72, 0, "B'")
C = point(0, 2.4, etiquette="aucune")
texte(0, 2.72, "C")
C' = point(0, -2.4, etiquette="aucune")
texte(0, -2.72, "C'")
segment(point(-1.392, -1.68, visible=faux), point(-1.392, 3.12, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.392, -1.68, visible=faux), point(3.408, -1.68, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.392, -1.68, visible=faux), point(-3.408, -3.12, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.392, 3.12, visible=faux), point(3.408, 3.12, visible=faux), couleur="gris")
segment(point(-1.392, 3.12, visible=faux), point(-3.408, 1.68, visible=faux), couleur="gris")
segment(point(3.408, -1.68, visible=faux), point(3.408, 3.12, visible=faux), couleur="gris")
segment(point(3.408, -1.68, visible=faux), point(1.392, -3.12, visible=faux), couleur="gris")
segment(point(3.408, 3.12, visible=faux), point(1.392, 1.68, visible=faux), couleur="gris")
segment(point(-3.408, -3.12, visible=faux), point(-3.408, 1.68, visible=faux), couleur="gris")
segment(point(-3.408, -3.12, visible=faux), point(1.392, -3.12, visible=faux), couleur="gris")
segment(point(-3.408, 1.68, visible=faux), point(1.392, 1.68, visible=faux), couleur="gris")
segment(point(1.392, -3.12, visible=faux), point(1.392, 1.68, visible=faux), couleur="gris")
segment(A, B, couleur="bleu", epaisseur=2)
segment(A, B', couleur="bleu", epaisseur=2)
segment(A, C, couleur="bleu", epaisseur=2)
segment(A, C', couleur="bleu", epaisseur=2)
segment(A', B, couleur="bleu", trait="tirets")
segment(A', B', couleur="bleu", trait="tirets")
segment(A', C, couleur="bleu", trait="tirets")
segment(A', C', couleur="bleu", trait="tirets")
segment(B, C, couleur="bleu", epaisseur=2)
segment(B, C', couleur="bleu", epaisseur=2)
segment(B', C, couleur="bleu", epaisseur=2)
segment(B', C', couleur="bleu", epaisseur=2)
```

1. Show that the eight faces of the octahedron are congruent equilateral triangles. Calculate its total area and its volume. What fraction of the cube does it fill?
2. The angle between the faces ~ABC~ and $ABC'$ is defined as the angle $\widehat{CIC'}$, where ~I~ is the midpoint of $[AB]$. Justify that the lines $(IC)$ and $(IC')$ are perpendicular to $(AB)$, then calculate this angle to the nearest hundredth of a degree.
3. We join the centres of the eight faces of the octahedron.
   a. Show that the line through ~O~ and the centre of the triangle ~ABC~ is orthogonal to the plane $(ABC)$. Calculate the distance from ~O~ to this plane.
   b. Show that the eight centres are the vertices of a cube. What fraction of the original cube does it fill?
   c. We start again inside this small cube, and so on. After how many steps does the volume of the cube first become less than one billionth of that of the original cube?

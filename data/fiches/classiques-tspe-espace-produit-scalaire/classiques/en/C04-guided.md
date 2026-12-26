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

1. A regular solid.
   a. Calculate the lengths ~AB~, ~AC~ and ~BC~. Show that the twelve edges have the same length.
   b. Deduce what kind of triangles the eight faces are, then the total area of the octahedron.
2. Show that $ABA'B'$ is a square. Deduce the volume of the octahedron. What fraction of the cube does it fill?
3. Consider the vertex $S(1\,;1\,;1)$ of the cube.
   a. Show that $\overrightarrow{OS}$ is a normal vector to the plane $(ABC)$, then that $T\left(\dfrac{1}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$ is the orthogonal projection of ~O~ onto this plane.
   b. Calculate the distance from ~O~ to the plane $(ABC)$. Show that the planes $(ABC)$ and $(A'B'C')$ are parallel and calculate the distance between them.
4. The angle between two faces. Let ~I~ be the midpoint of $[AB]$. Show that $(IC)$ and $(IC')$ are perpendicular to $(AB)$. Calculate the angle $\widehat{CIC'}$ between the faces ~ABC~ and $ABC'$, to the nearest hundredth of a degree.
5. A tetrahedron around the octahedron. Let $U(1\,;-1\,;-1)$, $V(-1\,;1\,;-1)$ and $W(-1\,;-1\,;1)$.
   a. Show that the tetrahedron ~SUVW~ is regular and that the midpoints of its edges are the vertices of the octahedron.
   b. The tetrahedron ~SUVW~ is obtained by removing four corners from the cube. Calculate its volume. Four corners, such as ~SABC~, are then removed from it: the octahedron remains. Use this to recover the volume of the octahedron.
   c. The faces ~SUV~ and ~SUW~ share the edge $[SU]$, with midpoint ~A~. Show that $\widehat{VAW}$ is the angle between these faces and calculate its cosine. Compare this angle with the one in question 4).
6. A cube inside the octahedron. The centres of the eight faces of the octahedron are the points $\left(\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\right)$.
   a. What is the edge of the cube they form? What fraction of the original cube does it fill?
   b. We start again inside this small cube, and so on. Express the volume of the cube after ~n~ steps. What is its limit?

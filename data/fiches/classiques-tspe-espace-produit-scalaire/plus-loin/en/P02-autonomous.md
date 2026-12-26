A playing die is a cube: its faces are congruent squares, and three faces meet at each vertex. Which other solids are just as regular? There are infinitely many regular polygons, but we are going to prove that there are only five of these solids.

**Definitions.** A **regular polygon** is a convex polygon whose sides all have the same length and whose angles all have the same measure. A **polyhedron** is a solid bounded by polygons, its faces. It is **convex** when it lies entirely on the same side of the plane of each of its faces.

A **regular polyhedron** is a convex polyhedron whose faces are all congruent regular polygons with $p$ sides, with the same number $q$ of faces around each vertex. We have $p\geqslant3$ and $q\geqslant3$. For the cube, $p=4$ and $q=3$.

**Two results accepted without proof**, true for every convex polyhedron. Around each vertex, the sum of the angles of the faces is strictly less than $360^\circ$. (With a sum of $360^\circ$, the faces placed around the vertex would lie flat.) Moreover, if $S$ is the number of vertices, $E$ the number of edges and $F$ the number of faces, we have **Euler's formula**:

$$S-E+F=2$$

For the cube: $8-12+6=2$.

1. **Five pairs.** Express in terms of $p$ the angle of a regular polygon with $p$ sides. Then prove that:

   $$(p-2)(q-2)<4$$

   Find all the possible pairs $(p\,;q)$.
2. **Five solids.** By counting in two ways the sides of the faces, then the ends of the edges, express $F$ and $S$ in terms of $E$, $p$ and $q$. Deduce the numbers $S$, $E$ and $F$ for each pair. Present the results in a table. Name the solids: the tetrahedron has $4$ faces, the cube $6$, the octahedron $8$, the dodecahedron $12$ and the icosahedron $20$.
3. **The icosahedron exists.** We have shown that there are at most five possibilities; the solids still have to be built. Here we study the icosahedron, whose faces are equilateral triangles. We use an orthonormal coordinate system in space with origin $O$. Let $\phi=\dfrac{1+\sqrt{5}}{2}$: this is the **golden ratio**. The vertices are the twelve points with coordinates $(0\,;\pm1\,;\pm\phi)$, $(\pm1\,;\pm\phi\,;0)$ and $(\pm\phi\,;0\,;\pm1)$. Let:

   $$\begin{align*} & A(0\,;1\,;\phi)\,,\ B(0\,;-1\,;\phi)\,,\ C(\phi\,;0\,;1)\,, \\ & D(1\,;\phi\,;0)\,,\ G(-1\,;\phi\,;0)\,,\ H(-\phi\,;0\,;1) \end{align*}$$

   ```figure
   fenetre: -2.907 ; 2.907 ; -2.65 ; 2.75
   taille: moyenne
   description: A regular icosahedron seen in perspective: twelve vertices and equilateral triangular faces. The vertices B, C, D, G and H, joined in this order, surround the vertex A. The hidden edges are dashed.
   ---
   segment(point(0.919, -2.25, visible=faux), point(-0.919, -1.196, visible=faux), couleur="gris", trait="tirets")
   segment(point(0.919, -2.25, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, 2.25, visible=faux), point(-0.568, 1.38, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(-2.407, 0.326, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(-0.568, 1.38, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(-1.487, -1.918, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(-2.407, 0.326, visible=faux), point(-0.568, 1.38, visible=faux), couleur="gris", trait="tirets")
   segment(point(2.407, -0.326, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.568, 1.38, visible=faux), point(1.487, 1.918, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.568, 1.38, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(1.487, 1.918, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(0.919, 1.196, visible=faux), point(-0.919, 2.25, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(0.568, -1.38, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(2.407, -0.326, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(-1.487, 0.212, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(1.487, 1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, -2.25, visible=faux), point(0.568, -1.38, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, -2.25, visible=faux), point(2.407, -0.326, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, -2.25, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-0.919, 2.25, visible=faux), point(-2.407, 0.326, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.568, -1.38, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.407, 0.326, visible=faux), point(-1.487, 0.212, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.407, 0.326, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-1.487, 0.212, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-0.919, 2.25, visible=faux), point(-1.487, 0.212, visible=faux), couleur="orange", epaisseur=3)
   segment(point(-0.919, 2.25, visible=faux), point(1.487, 1.918, visible=faux), couleur="orange", epaisseur=3)
   segment(point(0.568, -1.38, visible=faux), point(2.407, -0.326, visible=faux), couleur="orange", epaisseur=3)
   segment(point(0.568, -1.38, visible=faux), point(-1.487, 0.212, visible=faux), couleur="orange", epaisseur=3)
   segment(point(2.407, -0.326, visible=faux), point(1.487, 1.918, visible=faux), couleur="orange", epaisseur=3)
   A = point(0.919, 1.196, couleur="noir", etiquette="aucune")
   texte(0.867, 1.491, "A")
   B = point(-0.919, 2.25, couleur="noir", etiquette="aucune")
   texte(-0.992, 2.664, "B")
   C = point(-1.487, 0.212, couleur="noir", etiquette="aucune")
   texte(-1.659, 0.458, "C")
   D = point(0.568, -1.38, couleur="noir", etiquette="aucune")
   texte(0.85, -1.483, "D")
   G = point(2.407, -0.326, couleur="noir", etiquette="aucune")
   texte(2.801, -0.182, "G")
   H = point(1.487, 1.918, couleur="noir", etiquette="aucune")
   texte(1.868, 2.096, "H")
   ```

   Prove that five congruent equilateral triangles meet at $A$, and that the points $B$, $C$, $D$, $G$ and $H$ are in the same plane, with normal vector $\overrightarrow{OA}$. You may calculate $\phi^2$ in terms of $\phi$. We accept without proof that the twelve points are the vertices of a convex polyhedron and that the faces are arranged in the same way around each vertex.
4. **The angle between two faces.** Two faces have a common edge. From a point of this edge, we draw in each face the half-line perpendicular to the edge: the angle between these two half-lines is the **angle between the two faces**. Calculate the angle between the faces $ABC$ and $ABH$ of the icosahedron, to the nearest hundredth of a degree. You may use the midpoint $I$ of $[AB]$.

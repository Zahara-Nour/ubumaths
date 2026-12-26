In a triangle, the three medians meet at a single point: the centroid. What becomes of this property in space?

Let $ABCD$ be a **tetrahedron**: its four vertices are not coplanar. A **median** of the tetrahedron joins a vertex to the centroid of the opposite face. Let $A'$, $B'$, $C'$ and $D'$ be the centroids of the triangles $BCD$, $ACD$, $ABD$ and $ABC$. Let $I$ be the midpoint of $[CD]$, and recall that $\overrightarrow{BA'}=\dfrac{2}{3}\overrightarrow{BI}$.

```figure
fenetre: -0.55 ; 6.55 ; -2.55 ; 4.95
taille: moyenne
description: A tetrahedron ABCD with vertex A at the top. I is the midpoint of the edge [CD]. In the face BCD, the median [BI] is blue and passes through the centroid A' of this face. The segment [AA'] is orange.
---
segment(point(2.4, 4.4, visible=faux), point(0, 0, visible=faux), couleur="noir")
segment(point(2.4, 4.4, visible=faux), point(1.2, -2, visible=faux), couleur="noir")
segment(point(2.4, 4.4, visible=faux), point(6, 0, visible=faux), couleur="noir")
segment(point(0, 0, visible=faux), point(1.2, -2, visible=faux), couleur="noir")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="noir", trait="tirets")
segment(point(1.2, -2, visible=faux), point(6, 0, visible=faux), couleur="noir")
segment(point(0, 0, visible=faux), point(3.6, -1, visible=faux), couleur="bleu", trait="tirets")
segment(point(2.4, 4.4, visible=faux), point(2.4, -0.667, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
A = point(2.4, 4.4, couleur="noir", etiquette="haut-gauche")
B = point(0, 0, couleur="noir", etiquette="bas-gauche")
C = point(1.2, -2, couleur="noir", etiquette="bas-gauche")
D = point(6, 0, couleur="noir", etiquette="bas-droite")
I = point(3.6, -1, couleur="noir", etiquette="bas-droite")
A' = point(2.4, -0.667, couleur="noir", etiquette="bas-gauche")
```

1. Prove that $\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$. Deduce $\overrightarrow{AA'}$ in terms of $\overrightarrow{AB}$, $\overrightarrow{AC}$ and $\overrightarrow{AD}$.
2. Let $G$ be the point defined by $\overrightarrow{AG}=\dfrac{3}{4}\overrightarrow{AA'}$. Prove that $G$ is the only point in space such that:

   $$\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}=\vec{0}$$

3. Prove that the four medians of the tetrahedron are concurrent at $G$, and that $G$ is their only common point.
4. Compare the tetrahedra $A'B'C'D'$ and $ABCD$: edges, volumes, point where the medians meet.

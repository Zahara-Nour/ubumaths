In a triangle, the three medians meet at a single point: the centroid. What becomes of this property in space?

Let $ABCD$ be a **tetrahedron**: its four vertices are not coplanar. A **median** of the tetrahedron joins a vertex to the centroid of the opposite face. Let $I$ be the midpoint of $[CD]$ and $A'$ the centroid of the triangle $BCD$. Recall that $A'$ lies on the median $[BI]$ of this triangle, with $\overrightarrow{BA'}=\dfrac{2}{3}\overrightarrow{BI}$.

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

1. The centroid of a face.
   a. Express $\overrightarrow{A'B}$, then $\overrightarrow{A'C}+\overrightarrow{A'D}$, in terms of $\overrightarrow{BI}$. Deduce that $\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$.
   b. In this equality, split each vector by going through $A$. Deduce that:

      $$\overrightarrow{AA'}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$$

2. The point $G$. We define it by $\overrightarrow{AG}=\dfrac{3}{4}\overrightarrow{AA'}$.
   a. Express $\overrightarrow{AG}$ in terms of $\overrightarrow{AB}$, $\overrightarrow{AC}$ and $\overrightarrow{AD}$.
   b. Prove that $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}=\vec{0}$.
3. The four medians.
   a. Let $P$ be a point such that $\overrightarrow{PA}+\overrightarrow{PB}+\overrightarrow{PC}+\overrightarrow{PD}=\vec{0}$. Prove that $P=G$.
   b. Let $B'$ be the centroid of the triangle $ACD$ and $H$ the point defined by $\overrightarrow{BH}=\dfrac{3}{4}\overrightarrow{BB'}$. Explain why $H=G$. What can be said about the other two medians? Compare the position of $G$ on each median with the case of the triangle.
   c. Prove that $A'$ does not lie on the line $(AB)$. Deduce that $G$ is the only point common to the four medians.
4. The small tetrahedron. Let $C'$ and $D'$ be the centroids of the triangles $ABD$ and $ABC$.
   a. Express $\overrightarrow{AB'}$ in terms of $\overrightarrow{AC}$ and $\overrightarrow{AD}$. Deduce that $\overrightarrow{A'B'}=-\dfrac{1}{3}\overrightarrow{AB}$.
   b. Compare the edges of the tetrahedron $A'B'C'D'$ with those of $ABCD$: directions and lengths. By what number is the volume divided?
   c. Prove that $\overrightarrow{GA'}=-\dfrac{1}{3}\overrightarrow{GA}$. Deduce that the medians of the small tetrahedron also meet at $G$.

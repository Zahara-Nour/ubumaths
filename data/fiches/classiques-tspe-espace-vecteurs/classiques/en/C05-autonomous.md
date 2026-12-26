The two slopes of a roof meet along an edge, the ridge. When the two gutters are parallel, the ridge is parallel to them. This is a picture of the following theorem.

**Roof theorem.** Let $P_1$ and $P_2$ be two planes intersecting along a line $\Delta$. Let $d_1$ be a line of $P_1$ and $d_2$ a line of $P_2$. If $d_1$ and $d_2$ are parallel, then $\Delta$ is parallel to $d_1$ and to $d_2$.

```figure
fenetre: -5.15 ; 3.15 ; -3.202 ; 1.882
taille: moyenne
description: The two slopes of a roof, seen from above: the planes P₁ and P₂ meet along the line Δ, the ridge, in orange. The line d₁ is drawn in the plane P₁ and the line d₂ in the plane P₂, both in blue.
---
polygone(point(0, 0.9, visible=faux), point(-2, -1.5, visible=faux), point(0.6, -2.4, visible=faux), point(2.6, 0, visible=faux), couleur="gris", epaisseur=0, remplissage="gris", opacite_fond=0.2)
polygone(point(0, 0.9, visible=faux), point(-2, -1.5, visible=faux), point(-4.6, -2.4, visible=faux), point(-2.6, 0, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
segment(point(0, 0.9, visible=faux), point(-2.6, 0, visible=faux), couleur="gris")
segment(point(-2.6, 0, visible=faux), point(-4.6, -2.4, visible=faux), couleur="gris")
segment(point(-4.6, -2.4, visible=faux), point(-2, -1.5, visible=faux), couleur="gris")
segment(point(0, 0.9, visible=faux), point(2.6, 0, visible=faux), couleur="gris")
segment(point(2.6, 0, visible=faux), point(0.6, -2.4, visible=faux), couleur="gris")
segment(point(0.6, -2.4, visible=faux), point(-2, -1.5, visible=faux), couleur="gris")
segment(point(0.36, 1.332, visible=faux), point(-2.36, -1.932, visible=faux), couleur="orange", epaisseur=3)
segment(point(-1.72, 0.612, visible=faux), point(-4.44, -2.652, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.44, 0.612, visible=faux), point(-0.28, -2.652, visible=faux), couleur="bleu", epaisseur=2)
texte(-2.092, -0.678, "P₁", couleur="noir")
texte(0.04, -0.66, "P₂", couleur="noir")
texte(-2.58, -2.196, "Δ", couleur="orange")
texte(-4.66, -2.916, "d₁", couleur="bleu")
texte(-0.5, -2.916, "d₂", couleur="bleu")
```

1. Prove this theorem. You may argue by contradiction, with a direction vector $\vec{u}$ of $d_1$ and of $d_2$ and a direction vector $\vec{w}$ of $\Delta$ that are supposed not to be collinear.
2. Let $SABCD$ be a pyramid whose base $ABCD$ is a parallelogram. Determine the intersection of the planes $(SAB)$ and $(SCD)$, then that of the planes $(SAD)$ and $(SBC)$.

   ```figure
   fenetre: -1.9 ; 5.15 ; -1.75 ; 4.39
   taille: moyenne
   description: A pyramid with apex S whose base ABCD is a parallelogram, drawn in perspective: [AD] is at the front, [BC] at the back. The hidden edges, from B, are dashed. The point M is on the edge [SA], close to S.
   ---
   segment(point(1.07, 3.84, visible=faux), point(-1.35, -1.2, visible=faux), couleur="noir")
   segment(point(1.07, 3.84, visible=faux), point(0, 0, visible=faux), couleur="noir", trait="tirets")
   segment(point(1.07, 3.84, visible=faux), point(4.6, 0, visible=faux), couleur="noir")
   segment(point(1.07, 3.84, visible=faux), point(3.25, -1.2, visible=faux), couleur="noir")
   segment(point(-1.35, -1.2, visible=faux), point(0, 0, visible=faux), couleur="noir", trait="tirets")
   segment(point(-1.35, -1.2, visible=faux), point(3.25, -1.2, visible=faux), couleur="noir")
   segment(point(0, 0, visible=faux), point(4.6, 0, visible=faux), couleur="noir", trait="tirets")
   segment(point(4.6, 0, visible=faux), point(3.25, -1.2, visible=faux), couleur="noir")
   S = point(1.07, 3.84, couleur="noir", etiquette="haut-gauche")
   A = point(-1.35, -1.2, couleur="noir", etiquette="bas-gauche")
   B = point(0, 0, couleur="noir", etiquette="haut-gauche")
   C = point(4.6, 0, couleur="noir", etiquette="bas-droite")
   D = point(3.25, -1.2, couleur="noir", etiquette="bas-droite")
   M = point(0.263, 2.16, couleur="orange", etiquette="haut-gauche")
   ```

3. Let $M$ be the point of $[SA]$ such that $\overrightarrow{SM}=\dfrac{1}{3}\overrightarrow{SA}$. Determine the cross-section of the pyramid by the plane $(BCM)$: locate its fourth vertex, state what kind of quadrilateral it is, and compare the lengths of its two parallel sides.
4. Three planes intersect in pairs along three distinct lines. Prove that these three lines are concurrent or parallel. Give an example of each case with three faces of a common solid.

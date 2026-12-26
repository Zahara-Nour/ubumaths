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

1. The proof, by contradiction. Let $\vec{u}$ be a direction vector of $d_1$ and of $d_2$, and $\vec{w}$ a direction vector of $\Delta$. Suppose that $\vec{u}$ and $\vec{w}$ are not collinear.
   a. Prove that $(\vec{u}\,;\vec{w})$ is a basis of the direction of $P_1$, and also of that of $P_2$.
   b. Deduce a contradiction, then conclude.
2. A pyramid. Let $SABCD$ be a pyramid whose base $ABCD$ is a parallelogram.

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

   a. Prove that the planes $(SAB)$ and $(SCD)$ intersect along a line. Determine this line.
   b. Similarly, determine the intersection of the planes $(SAD)$ and $(SBC)$.
3. A cross-section. Let $M$ be the point of $[SA]$ such that $\overrightarrow{SM}=\dfrac{1}{3}\overrightarrow{SA}$. The pyramid is cut by the plane $(BCM)$.
   a. Prove that the planes $(BCM)$ and $(SAD)$ intersect along the line parallel to $(AD)$ passing through $M$.
   b. Let $N$ be the point defined by $\overrightarrow{SN}=\dfrac{1}{3}\overrightarrow{SD}$. Prove that $\overrightarrow{MN}=\dfrac{1}{3}\overrightarrow{AD}$. Deduce that the line of question 3) a) cuts $[SD]$ at $N$.
   c. What kind of quadrilateral is the cross-section $BCNM$? Calculate $MN$ for $BC=6$ cm.
4. Three planes. Let $Q_1$, $Q_2$ and $Q_3$ be three planes intersecting in pairs along three distinct lines: $a_1$ is the intersection of $Q_2$ and $Q_3$, $a_2$ that of $Q_1$ and $Q_3$, $a_3$ that of $Q_1$ and $Q_2$.
   a. Suppose that $a_2$ and $a_3$ meet at a point $O$. Prove that $a_1$ passes through $O$.
   b. Suppose that $a_2$ and $a_3$ do not meet. Why are they parallel? Prove that $a_1$ is parallel to them.
   c. Give an example of each of the two cases with three faces of a common solid.

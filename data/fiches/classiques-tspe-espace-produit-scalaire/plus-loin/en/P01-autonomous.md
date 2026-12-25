In a plane, only one circle passes through three points that are not on the same line. In space, how many spheres pass through the four vertices of a tetrahedron? We are going to prove that there is always exactly one, then find it in some examples.

**Reminders.** The **sphere** with centre $\Omega$ and radius $r$ is the set of points at distance $r$ from $\Omega$. The plane passing through a point $K$ with normal vector $\vec{n}$ is the set of points $M$ such that $\overrightarrow{KM}\cdot\vec{n}=0$.

**Definition.** The **perpendicular bisector plane** of a segment $[AB]$ is the plane passing through the midpoint $I$ of $[AB]$ with normal vector $\overrightarrow{AB}$.

```figure
fenetre: -2.716 ; 2.716 ; -2.046 ; 2.046
taille: moyenne
description: A segment [AB] with midpoint I and, seen in perspective, a part of the plane passing through I and perpendicular to (AB). A point M of this plane is joined to A and to B. The parts of the segments behind the plane are dashed.
---
polygone(point(-1.261, -1.073, visible=faux), point(1.261, -1.746, visible=faux), point(1.261, 1.073, visible=faux), point(-1.261, 1.746, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
segment(point(0, 0, visible=faux), point(-2.216, -0.97, visible=faux), couleur="noir", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.261, 0.552, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
segment(point(1.261, 0.552, visible=faux), point(2.216, 0.97, visible=faux), couleur="noir", epaisseur=2)
segment(point(0.394, 0.834, visible=faux), point(-2.216, -0.97, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.394, 0.834, visible=faux), point(1.261, 0.899, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
segment(point(1.261, 0.899, visible=faux), point(2.216, 0.97, visible=faux), couleur="orange", epaisseur=2)
A = point(2.216, 0.97, couleur="noir", etiquette="aucune")
texte(2.333, 1.29, "A")
B = point(-2.216, -0.97, couleur="noir", etiquette="aucune")
texte(-2.457, -0.73, "B")
I = point(0, 0, couleur="noir", etiquette="aucune")
texte(0.144, -0.308, "I")
M = point(0.394, 0.834, couleur="noir", etiquette="aucune")
texte(0.115, 1.029, "M")
```

Throughout the exercise, $ABCD$ is a tetrahedron: its four vertices are not in the same plane.

1. **Exactly one sphere.** Prove that the perpendicular bisector plane of $[AB]$ is the set of points $M$ such that $MA=MB$. Deduce that only one sphere passes through $A$, $B$, $C$ and $D$: it is called the **circumscribed sphere** of the tetrahedron. You may intersect the perpendicular bisector planes of $[AB]$ and $[AC]$, then study the position of their intersection relative to the perpendicular bisector plane of $[AD]$.
2. **An example.** In an orthonormal coordinate system, we are given $A(0\,;0\,;0)$, $B(4\,;0\,;0)$, $C(6\,;6\,;0)$ and $D(0\,;2\,;6)$. We accept without proof that these points are the vertices of a tetrahedron. Prove that $MA=MB$ is equivalent to $\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$, then find the centre and the radius of the circumscribed sphere of $ABCD$.
3. **The regular tetrahedron.** A tetrahedron is **regular** when its six edges have the same length $a$. Prove that the radius of its circumscribed sphere is $\dfrac{a\sqrt{6}}{4}$. You may choose four vertices of a cube with edge $c$ which form a regular tetrahedron.
4. **The Monge point.** This point is named after Gaspard Monge, the founder of descriptive geometry. $ABCD$ is any tetrahedron again and $\Omega$ is the centre of its circumscribed sphere. The point $N$ is defined by:

   $$\overrightarrow{\Omega N}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}+\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right)$$

   With each edge, we associate the plane which passes through its midpoint and is orthogonal to the opposite edge, the one that has no vertex in common with it. Prove that $N$ is in these six planes. Calculate the coordinates of $N$ for the tetrahedron in question 2), then check the result for the edge $[AB]$.

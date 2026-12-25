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

Throughout the exercise, $ABCD$ is a tetrahedron: its four vertices are not in the same plane. In particular, three of them are never on the same line.

1. **The perpendicular bisector plane.** Let $M$ be a point in space.
   a. Prove that $MB^2-MA^2=-2\,\overrightarrow{IM}\cdot\overrightarrow{AB}$. Deduce that the perpendicular bisector plane of $[AB]$ is the set of points $M$ such that $MA=MB$.
   b. Prove that $MA=MB$ is also equivalent to $\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$.
2. **Exactly one sphere.**
   a. Prove that the perpendicular bisector planes of $[AB]$ and $[AC]$ intersect in a line. Call it $\Delta$. What can we say about the distances from a point of $\Delta$ to the points $A$, $B$ and $C$?
   b. Let $\vec{d}$ be a direction vector of $\Delta$. Prove that $\vec{d}$ is a normal vector to the plane $(ABC)$.
   c. Suppose that $\Delta$ is parallel to the perpendicular bisector plane of $[AD]$, or contained in this plane. Prove that $D$ would then be in the plane $(ABC)$. Conclude.
   d. Deduce that there is a unique point $\Omega$ at the same distance from $A$, $B$, $C$ and $D$, then that only one sphere passes through these four points. It is called the **circumscribed sphere** of the tetrahedron.
3. **An example.** In an orthonormal coordinate system, we are given $A(0\,;0\,;0)$, $B(4\,;0\,;0)$, $C(6\,;6\,;0)$ and $D(0\,;2\,;6)$.
   a. Check that the vector $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$ is normal to the plane $(ABC)$, then that $D$ is not in this plane.
   b. Using question 1) b), calculate the coordinates of $\Omega$.
   c. Calculate the radius of the circumscribed sphere, then check that $\Omega D$ has the same value.
4. **Cuboid and regular tetrahedron.** We change the tetrahedron, still in an orthonormal coordinate system.
   a. Let $p$, $q$ and $s$ be three strictly positive numbers. We are given $A(0\,;0\,;0)$, $B(p\,;0\,;0)$, $C(0\,;q\,;0)$ and $D(0\,;0\,;s)$: these are four vertices of a cuboid. Find the centre and the radius of the circumscribed sphere of $ABCD$, then prove that it passes through the eight vertices of the cuboid.
   b. A tetrahedron is **regular** when its six edges have the same length. Consider a cube with edge $c$. We choose four of its vertices: $A(0\,;0\,;0)$, $B(c\,;c\,;0)$, $C(c\,;0\,;c)$ and $D(0\,;c\,;c)$. Prove that $ABCD$ is a regular tetrahedron with edge $a=c\sqrt{2}$. To check that $D$ is not in the plane $(ABC)$, you may use the vector $\vec{n}\begin{pmatrix}1\\-1\\-1\end{pmatrix}$.
   c. Deduce that the radius of the circumscribed sphere of a regular tetrahedron with edge $a$ is $\dfrac{a\sqrt{6}}{4}$.
5. **The Monge point.** This point is named after Gaspard Monge, the founder of descriptive geometry. $ABCD$ is any tetrahedron again and $\Omega$ is the centre of its circumscribed sphere. The point $N$ is defined by:

   $$\overrightarrow{\Omega N}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}+\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right)$$

   a. Let $I$ be the midpoint of $[AB]$. Prove that $\overrightarrow{IN}=\dfrac{1}{2}\left(\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right)$.
   b. Prove that $\overrightarrow{IN}\cdot\overrightarrow{CD}=0$. What can we deduce about the plane passing through $I$ and orthogonal to the line $(CD)$?
   c. With each edge, we associate the plane which passes through its midpoint and is orthogonal to the opposite edge, the one that has no vertex in common with it. Prove that these six planes have a common point.
   d. Calculate the coordinates of $N$ for the tetrahedron in question 3), then check the result of question 5) b) by calculation.

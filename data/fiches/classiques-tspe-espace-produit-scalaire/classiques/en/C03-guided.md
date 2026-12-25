In a triangle, the three altitudes always meet at a single point. In a tetrahedron ~ABCD~, the **altitude** from ~A~ is the line that passes through ~A~ and is orthogonal to the plane $(BCD)$. Do the four altitudes meet?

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

Two edges are **opposite** if they have no vertex in common, like $[AB]$ and $[CD]$.

1. An identity. Let $\vec{b}=\overrightarrow{AB}$, $\vec{c}=\overrightarrow{AC}$ and $\vec{d}=\overrightarrow{AD}$.
   a. Show that $\overrightarrow{AB}\cdot\overrightarrow{CD}+\overrightarrow{AC}\cdot\overrightarrow{DB}+\overrightarrow{AD}\cdot\overrightarrow{BC}=0$.
   b. Two pairs of opposite edges are orthogonal. What can you say about the third pair?
2. Suppose that the altitudes from ~A~ and from ~B~ have a common point ~H~. Calculate $\overrightarrow{AH}\cdot\overrightarrow{CD}$ and $\overrightarrow{BH}\cdot\overrightarrow{CD}$. Deduce that $(AB)$ and $(CD)$ are orthogonal.
3. Conversely, suppose that $(AB)$ and $(CD)$ are orthogonal. Let ~P~ be the plane that passes through ~A~ and has normal vector $\overrightarrow{CD}$.
   a. Show that ~P~ contains ~B~, then the altitudes from ~A~ and from ~B~.
   b. Show that these two altitudes are not parallel. Conclude.
4. Suppose that the opposite edges are orthogonal in all three pairs.
   a. The altitudes from ~A~ and from ~B~ meet at ~H~. Show that $\overrightarrow{CH}\cdot\overrightarrow{BD}=0$ and $\overrightarrow{CH}\cdot\overrightarrow{AD}=0$. Deduce that ~H~ is on the altitude from ~C~.
   b. Show that ~H~ is also on the altitude from ~D~. State the condition for the four altitudes to have a common point. The tetrahedron is then called **orthocentric**.
5. Two examples, in an orthonormal coordinate system.
   a. Let $A(-2\,;0\,;0)$, $B(3\,;0\,;0)$, $C(0\,;3\,;0)$ and $D(0\,;2\,;2)$. Show that ~ABCD~ is orthocentric and check that $H(0\,;2\,;1)$ is on the four altitudes.
   b. Let $E(0\,;0\,;0)$, $F(1\,;0\,;0)$, $G(1\,;1\,;0)$ and $K(1\,;1\,;1)$ be vertices of a cube. Which altitudes of the tetrahedron ~EFGK~ meet the one from ~E~?
6. A test with a tape measure.
   a. Show the following equality:

      $$AC^2+BD^2-AD^2-BC^2=-2\,\overrightarrow{AB}\cdot\overrightarrow{CD}$$

   b. Deduce that ~ABCD~ is orthocentric if and only if:

      $$AB^2+CD^2=AC^2+BD^2=AD^2+BC^2$$

      Check this on the example of question 5) a). Is a regular tetrahedron orthocentric?

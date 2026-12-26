In a methane molecule, one carbon atom is surrounded by four hydrogen atoms, placed at the vertices of a **regular tetrahedron**: a pyramid whose four faces are equilateral triangles of the same size. The carbon atom is at the same distance from the four vertices. What is the angle between two bonds joining carbon to hydrogen?

**A new tool: the scalar product in space.** To locate a point in space, we add to the ~x~-axis and the ~y~-axis a third axis, the ~z~-axis, perpendicular to the other two: the third coordinate is a height. We use the same unit on all three axes. The coordinates of a vector are worked out as in the plane: $\overrightarrow{AB}$ has coordinates $(x_B-x_A\,;y_B-y_A\,;z_B-z_A)$, and two vectors are added coordinate by coordinate.

Two vectors $\vec{u}$ and $\vec{v}$ drawn from the same point always lie in one plane. In this plane, we can measure their angle $\theta$, and the equality $\vec{u}\cdot\vec{v}=\|\vec{u}\|\times\|\vec{v}\|\times\cos\theta$ still makes sense. We assume that the rules used in the plane remain true (order of the factors, expansion) and that, for $\vec{u}(x\,;y\,;z)$ and $\vec{v}(x'\,;y'\,;z')$:

$$\begin{align*} \vec{u}\cdot\vec{v} &= xx'+yy'+zz' \\ \|\vec{u}\| &= \sqrt{x^2+y^2+z^2} \end{align*}$$

1. Practice: let $\vec{u}(1\,;2\,;2)$ and $\vec{v}(2\,;1\,;-2)$.
   a. Work out $\|\vec{u}\|$ and $\|\vec{v}\|$.
   b. Work out $\vec{u}\cdot\vec{v}$. What can be said about the two vectors?
2. A warm-up in the plane. Let $\vec{e}$, $\vec{f}$ and $\vec{g}$ be three vectors in the plane, of magnitude ~1~, such that $\vec{e}+\vec{f}+\vec{g}=\vec{0}$, and such that any two of them make the same angle $\alpha$, between $0^\circ$ and $180^\circ$.
   a. Express $\vec{e}\cdot\vec{e}$, $\vec{e}\cdot\vec{f}$ and $\vec{e}\cdot\vec{g}$ in terms of $\alpha$ or as a number.
   b. Expand $\vec{e}\cdot(\vec{e}+\vec{f}+\vec{g})$. Deduce $\cos\alpha$, then $\alpha$.
3. The molecule in a cube. We place the carbon atom at the origin $O$ and the four hydrogen atoms at four vertices of a cube with centre $O$ and edge ~2~: $A(1\,;1\,;1)$, $B(1\,;-1\,;-1)$, $C(-1\,;1\,;-1)$ and $D(-1\,;-1\,;1)$.

   ```figure
   fenetre: -2.2 ; 2.2 ; -1.7 ; 1.7
   taille: moyenne
   description: A cube in perspective, in grey. Four of its vertices, A, B, C and D, are joined in pairs by blue line segments and form a tetrahedron. The point O, at the centre of the cube, is joined to A, B, C and D by four orange line segments.
   ---
   O = point(0, 0, couleur="noir", etiquette="bas")
   A = point(0.4, 0.75, couleur="noir", etiquette="droite")
   B = point(-1.6, -1.25, couleur="noir", etiquette="bas-gauche")
   C = point(1.6, -0.75, couleur="noir", etiquette="droite")
   D = point(-0.4, 1.25, couleur="noir", etiquette="haut")
   P = point(0.4, -1.25, visible=faux)
   Q = point(-1.6, 0.75, visible=faux)
   R = point(1.6, 1.25, visible=faux)
   S = point(-0.4, -0.75, visible=faux)
   segment(S, B, couleur="gris", trait="tirets")
   segment(S, C, couleur="gris", trait="tirets")
   segment(S, D, couleur="gris", trait="tirets")
   segment(A, P, couleur="gris")
   segment(A, Q, couleur="gris")
   segment(A, R, couleur="gris")
   segment(B, P, couleur="gris")
   segment(B, Q, couleur="gris")
   segment(C, P, couleur="gris")
   segment(C, R, couleur="gris")
   segment(D, Q, couleur="gris")
   segment(D, R, couleur="gris")
   segment(A, B, couleur="bleu")
   segment(A, C, couleur="bleu")
   segment(A, D, couleur="bleu")
   segment(B, C, couleur="bleu")
   segment(B, D, couleur="bleu")
   segment(C, D, couleur="bleu")
   segment(O, A, couleur="orange", epaisseur=3)
   segment(O, B, couleur="orange", epaisseur=3)
   segment(O, C, couleur="orange", epaisseur=3)
   segment(O, D, couleur="orange", epaisseur=3)
   ```

   a. Work out the coordinates of $\overrightarrow{AB}$, then the distance $AB$. Each edge of the tetrahedron $ABCD$ is a diagonal of a face of the cube: deduce that this tetrahedron is regular.
   b. Work out $OA$, $OB$, $OC$ and $OD$.
   c. Work out $\overrightarrow{OA}\cdot\overrightarrow{OB}$. Deduce $\cos\widehat{AOB}$, then the angle $\widehat{AOB}$ to the nearest tenth of a degree.
   d. Check that the five other angles between two bonds have the same size.
4. The same angle, almost without coordinates.
   a. Check that $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD}=\vec{0}$.
   b. Let $\theta$ be the angle between any two bonds and ~r~ the common length of the four bonds. By working out $\overrightarrow{OA}\cdot(\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD})$ in two ways, prove that $1+3\cos\theta=0$. Compare with question 2) b).
5. Two consequences.
   a. In methane, a bond is about ~109~ pm long (one picometre, written pm, is $10^{-12}$ m). Using the cosine rule in triangle $AOB$, work out the distance between two hydrogen atoms, to the nearest picometre.

      Source: NIST, Computational Chemistry Comparison and Benchmark Database; rounded value.

   b. The edges $[AB]$ and $[CD]$ of the tetrahedron have no point in common. Prove that the vectors $\overrightarrow{AB}$ and $\overrightarrow{CD}$ are nevertheless orthogonal.

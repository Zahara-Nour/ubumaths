A rod carries a mass of ~2~ kg at one end $A$ and a mass of ~3~ kg at the other end $B$. We ignore the weight of the rod, which is ~10~ dm long. At which point $G$ should it be hung so that it stays horizontal? The balance point is closer to the heavier mass. Mathematicians call it a **barycentre**.

**A new tool.** We give each point a number: a **coefficient**. Let ~a~ and ~b~ be two numbers such that $a+b\neq0$. The barycentre of $(A\,;a)$ and $(B\,;b)$ is the point $G$ such that:

$$a\,\overrightarrow{GA}+b\,\overrightarrow{GB}=\vec{0}$$

Similarly, if $a+b+c\neq0$, the barycentre of $(A\,;a)$, $(B\,;b)$ and $(C\,;c)$ is the point $G$ such that:

$$a\,\overrightarrow{GA}+b\,\overrightarrow{GB}+c\,\overrightarrow{GC}=\vec{0}$$

In questions 1) a) and 2) a), we prove that this point exists and is unique. For example, the barycentre of $(A\,;1)$ and $(B\,;1)$ satisfies $\overrightarrow{GA}+\overrightarrow{GB}=\vec{0}$: it is the midpoint of $[AB]$.

1. Two points.
   a. By writing $\overrightarrow{GB}=\overrightarrow{GA}+\overrightarrow{AB}$, prove that $G$ is the barycentre of $(A\,;a)$ and $(B\,;b)$ if and only if $\overrightarrow{AG}=\dfrac{b}{a+b}\,\overrightarrow{AB}$.
   b. Practice: place the barycentre $G$ of $(A\,;2)$ and $(B\,;3)$, with $AB=10$. By Archimedes' law of the lever, the rod is balanced if the product of the mass and the distance to the hanging point is the same on each side. Check that $G$ is suitable.
   c. Let $M$ be any point. By writing $\overrightarrow{MA}=\overrightarrow{MG}+\overrightarrow{GA}$, prove the **reduction** formula: $a\,\overrightarrow{MA}+b\,\overrightarrow{MB}=(a+b)\,\overrightarrow{MG}$.
2. Three points, with $a+b+c\neq0$.
   a. Prove in the same way that $\overrightarrow{AG}=\dfrac{b\,\overrightarrow{AB}+c\,\overrightarrow{AC}}{a+b+c}$.
   b. Prove that, for every point $M$, $a\,\overrightarrow{MA}+b\,\overrightarrow{MB}+c\,\overrightarrow{MC}=(a+b+c)\,\overrightarrow{MG}$.
3. Grouping points. Let $ABC$ be a triangle and $G$ the barycentre of $(A\,;1)$, $(B\,;1)$ and $(C\,;2)$. Let $I$ be the midpoint of $[AB]$, $K$ the barycentre of $(A\,;1)$ and $(C\,;2)$, and $J$ the barycentre of $(B\,;1)$ and $(C\,;2)$.

   ```figure
   fenetre: -1.2 ; 9.2 ; -1.2 ; 7.2
   taille: moyenne
   description: A triangle ABC. I is the midpoint of [AB], K is a point of [AC] and J a point of [BC]. The line segments [CI], [BK] and [AJ] are drawn.
   ---
   A = point(0, 0, couleur="noir", etiquette="bas-gauche")
   B = point(8, 0, couleur="noir", etiquette="bas-droite")
   C = point(2, 6, couleur="noir", etiquette="haut")
   segment(A, B, couleur="noir")
   segment(B, C, couleur="noir")
   segment(C, A, couleur="noir")
   I = point(4, 0, couleur="noir", etiquette="bas")
   K = point(1.333, 4, couleur="noir", etiquette="gauche")
   J = point(4, 4, couleur="noir", etiquette="haut-droite")
   segment(C, I, couleur="bleu")
   segment(B, K, couleur="orange")
   segment(A, J, couleur="vert", trait="tirets")
   ```

   a. Using the reduction formula, prove that $2\,\overrightarrow{GI}+2\,\overrightarrow{GC}=\vec{0}$. Where is the point $G$?
   b. Express $\overrightarrow{AK}$ in terms of $\overrightarrow{AC}$. Prove that $\overrightarrow{GB}+3\,\overrightarrow{GK}=\vec{0}$, then that $\overrightarrow{BG}=\dfrac{3}{4}\,\overrightarrow{BK}$.
   c. Prove in the same way that $\overrightarrow{AG}=\dfrac{3}{4}\,\overrightarrow{AJ}$. What can be said about the lines $(CI)$, $(BK)$ and $(AJ)$?
4. **Level lines**. As a point $M$ moves in the plane, an expression such as $MA^2+MB^2+2MC^2$ changes value. The level line ~k~ of this expression is the set of points $M$ where it equals ~k~, just as a contour line on a map joins the points at the same altitude. We keep the point $G$ of question 3), with $A(0\,;0)$, $B(8\,;0)$ and $C(2\,;6)$ in an orthonormal coordinate system.
   a. Work out the coordinates of $G$, then check that $GA^2+GB^2+2GC^2=72$.
   b. By expanding $\left(\overrightarrow{MG}+\overrightarrow{GA}\right)\cdot\left(\overrightarrow{MG}+\overrightarrow{GA}\right)$ and the two similar expressions, prove that $MA^2+MB^2+2MC^2=4MG^2+72$ for every point $M$.
   c. Find the level lines ~108~, ~72~ and ~60~.
5. When the sum of the coefficients is zero. We study $MA^2+MB^2-2MC^2$, with the same points. Here ~1+1-2=0~: there is no barycentre, but everything can be expressed from $C$.
   a. By writing $\overrightarrow{MA}=\overrightarrow{MC}+\overrightarrow{CA}$ and $\overrightarrow{MB}=\overrightarrow{MC}+\overrightarrow{CB}$, prove that:

      $$MA^2+MB^2-2MC^2=4\,\overrightarrow{MC}\cdot\overrightarrow{CI}+112$$

   b. Find the level line ~112~.
   c. Prove that $M$ is on the level line ~32~ if and only if $\overrightarrow{CM}\cdot\overrightarrow{CI}=20$. Work out $\overrightarrow{CG}\cdot\overrightarrow{CI}$, then find this level line.

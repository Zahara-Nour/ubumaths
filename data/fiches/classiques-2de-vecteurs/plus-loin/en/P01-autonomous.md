Three lines drawn at random almost never pass through a single point. Three points placed at random are almost never aligned. In a triangle, one short calculation lets us recognise both situations.

The first result is named after Giovanni Ceva, an Italian mathematician of the 17th century. The second is named after Menelaus of Alexandria, a Greek mathematician who lived around the year 100.

Let $ABC$ be a triangle that is not flat. The point $P$ is on the line $(BC)$, the point $Q$ on the line $(CA)$ and the point $R$ on the line $(AB)$. These three points are different from $A$, $B$ and $C$. Lines are called **concurrent** when they all pass through a single point.

**A new tool: the number of a point.** The points $B$, $P$ and $C$ are aligned. So the vectors $\overrightarrow{BP}$ and $\overrightarrow{PC}$ are collinear, and $\overrightarrow{PC}$ is not zero. Then there is exactly one number ~p~ such that:

$$\overrightarrow{BP}=p\,\overrightarrow{PC}$$

Here we call it the **number of $P$**, from $B$ to $C$.

*Examples.*

- If $P$ is the midpoint of $[BC]$, then $\overrightarrow{BP}=\overrightarrow{PC}$, so ~p=1~.
- If $\overrightarrow{BP}=\dfrac{2}{3}\overrightarrow{BC}$, then $\overrightarrow{PC}=\dfrac{1}{3}\overrightarrow{BC}$. So $\overrightarrow{BP}=2\,\overrightarrow{PC}$ and ~p=2~.
- If $B$ is the midpoint of $[PC]$, then $\overrightarrow{PB}=\dfrac{1}{2}\overrightarrow{PC}$. So $\overrightarrow{BP}=-\dfrac{1}{2}\overrightarrow{PC}$ and $p=-\dfrac{1}{2}$.

*The sign.* If ~p>0~, the vectors $\overrightarrow{BP}$ and $\overrightarrow{PC}$ have the same direction: $P$ is between $B$ and $C$. In this case, ~p~ is the quotient of the lengths: $p=\dfrac{BP}{PC}$. If ~p<0~, the two vectors have opposite directions: $P$ is on the line $(BC)$, but outside the segment $[BC]$.

The number ~p~ is never equal to ~0~, because $P$ is not at $B$. It is never equal to ~-1~: otherwise we would have $\overrightarrow{BP}+\overrightarrow{PC}=\vec{0}$, that is $\overrightarrow{BC}=\vec{0}$, and $B$ and $C$ would be the same point.

*The number fixes the point.* We replace $\overrightarrow{PC}$ with $\overrightarrow{BC}-\overrightarrow{BP}$:

$$\begin{align*} \overrightarrow{BP} &= p\,\overrightarrow{BC}-p\,\overrightarrow{BP} \\ (1+p)\,\overrightarrow{BP} &= p\,\overrightarrow{BC} \\ \overrightarrow{BP} &= \dfrac{p}{1+p}\,\overrightarrow{BC} \end{align*}$$

We were able to divide by ~1+p~, because ~p~ is not equal to ~-1~. So the number ~p~ gives the position of $P$: **two points of $(BC)$ that have the same number are the same point**.

*The three numbers.* We always go round in the same order: from $A$ to $B$, from $B$ to $C$, then from $C$ to $A$. Let ~p~, ~q~ and ~r~ be the numbers of the points $P$, $Q$ and $R$:

$$\begin{align*} \overrightarrow{BP} &= p\,\overrightarrow{PC} \\ \overrightarrow{CQ} &= q\,\overrightarrow{QA} \\ \overrightarrow{AR} &= r\,\overrightarrow{RB} \end{align*}$$

As for $P$, we have $\overrightarrow{CQ}=\dfrac{q}{1+q}\,\overrightarrow{CA}$ and $\overrightarrow{AR}=\dfrac{r}{1+r}\,\overrightarrow{AB}$.

In the other direction, the number becomes its reciprocal. For example, $\overrightarrow{BP}=2\,\overrightarrow{PC}$ gives $\overrightarrow{CP}=\dfrac{1}{2}\overrightarrow{PB}$. Similarly, $\overrightarrow{BP}=p\,\overrightarrow{PC}$ gives $\overrightarrow{CP}=\dfrac{1}{p}\,\overrightarrow{PB}$.

1. Ceva's theorem. We suppose that $P$, $Q$ and $R$ are between the vertices: ~p~, ~q~ and ~r~ are positive. We also suppose that the lines $(AP)$, $(BQ)$ and $(CR)$ meet at a single point $O$. We accept that $O$ is between $A$ and $P$, between $B$ and $Q$, and between $C$ and $R$.

   ```figure
   fenetre: -0.9 ; 9.9 ; -0.9 ; 6.8
   taille: moyenne
   description: A triangle ABC. The point P is on the side [BC], Q on [CA] and R on [AB]. The segments [AP], [BQ] and [CR], in orange, meet at a single point O, inside the triangle.
   ---
   segment(point(3, 6, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(9, 0, visible=faux), point(3, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(3, 6, visible=faux), point(5.5, 0, visible=faux), couleur="orange", epaisseur=2)
   segment(point(0, 0, visible=faux), point(7.258, 1.742, visible=faux), couleur="orange", epaisseur=2)
   segment(point(9, 0, visible=faux), point(1.174, 2.348, visible=faux), couleur="orange", epaisseur=2)
   A = point(3, 6, couleur="noir", etiquette="haut")
   B = point(0, 0, couleur="noir", etiquette="bas-gauche")
   C = point(9, 0, couleur="noir", etiquette="bas-droite")
   P = point(5.5, 0, couleur="noir", etiquette="bas")
   Q = point(7.258, 1.742, couleur="noir", etiquette="haut-droite")
   R = point(1.174, 2.348, couleur="noir", etiquette="haut-gauche")
   O = point(5, 1.2, couleur="noir", etiquette="haut-droite")
   ```

   **Comparing two areas.** When two triangles have the same height, the ratio of their areas is equal to the ratio of their bases.

   *Example.* Two triangles have a height of ~4~ cm. Their bases measure ~6~ cm and ~3~ cm. Their areas are ~12~ cm² and ~6~ cm². The ratio of the areas is ~2~, like the ratio of the bases.

   In general, the area is half the product of the base and the height. In the quotient of the two areas, the half and the height cancel out: only the quotient of the bases is left. This is what happens when two triangles have a common vertex and their bases are on the same line.

   a. Prove that ~p~ is the ratio of the area of the triangle $OAB$ to that of the triangle $OCA$. You may first compare the triangles $ABP$ and $ACP$, then the triangles $OBP$ and $OCP$.
   b. In the same way, write ~q~ and ~r~ as quotients of areas. Deduce that ~pqr=1~. This is **Ceva's theorem**.
2. The converse. We still suppose that $P$, $Q$ and $R$ are between the vertices. We now know that ~pqr=1~, but we do not know whether the three lines are concurrent. We accept that $(AP)$ and $(BQ)$ meet at a point $O$ inside the triangle, and that $(CO)$ cuts the segment $[AB]$ at a point $S$, different from $A$ and from $B$. Prove that $S$ and $R$ are the same point, then conclude.
3. Two consequences.
   a. A median of a triangle joins a vertex to the midpoint of the opposite side. Prove that the three medians are concurrent.
   b. The **inscribed circle** is the circle, inside the triangle, that touches each side at exactly one point. Let $I$ be its centre. In this question, $P$, $Q$ and $R$ are the points where it touches $[BC]$, $[CA]$ and $[AB]$; they are between the vertices. *Reminder:* the radius that ends at one of these points is perpendicular to the side. Prove that the lengths $AR$ and $AQ$ are equal. Using the same reasoning at $B$ and at $C$, prove that the lines $(AP)$, $(BQ)$ and $(CR)$ are concurrent.
4. Menelaus' theorem. A line $d$ does not pass through any vertex of the triangle. It cuts $(BC)$ at $P$, $(CA)$ at $Q$ and $(AB)$ at $R$.

   ```figure
   fenetre: -3.4 ; 5.2 ; -1 ; 4.4
   taille: moyenne
   description: A triangle ABC. A line d, in red, cuts the side [BC] at P and the side [CA] at Q. It cuts the line (AB) at R, outside the segment [AB], on the same side as A.
   ---
   segment(point(-3.2, 0, visible=faux), point(5, 0, visible=faux), couleur="bleu", epaisseur=1)
   segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(4, 0, visible=faux), point(1, 3.5, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(1, 3.5, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-3.2, -0.6, visible=faux), point(3.8, 2.9, visible=faux), couleur="rouge", epaisseur=2)
   A = point(0, 0, couleur="noir", etiquette="bas")
   B = point(4, 0, couleur="noir", etiquette="bas")
   C = point(1, 3.5, couleur="noir", etiquette="haut")
   P = point(2.2, 2.1, couleur="noir", etiquette="aucune")
   Q = point(0.333, 1.167, couleur="noir", etiquette="haut-gauche")
   R = point(-2, 0, couleur="noir", etiquette="bas-droite")
   texte(4.05, 3.1, "d", couleur="rouge")
   texte(2.95, 1.9, "P")
   ```

   **Thales' theorem with vectors.** Two lines meet at $E$. The points $F$ and $G$ are on the first line, the points $H$ and $J$ on the second. They are different from $E$, and $F$ and $G$ are different. We suppose that the lines $(FH)$ and $(GJ)$ are parallel.

   ```figure
   fenetre: -0.7 ; 6.9 ; -0.8 ; 3.8
   taille: petite
   description: Two blue lines meet at E. F and G are on the first line, H and J on the second. The lines (FH) and (GJ), in red, are parallel.
   ---
   segment(point(-0.4, -0.24, visible=faux), point(5.5, 3.3, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-0.4, 0, visible=faux), point(6.6, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2, 1.2, visible=faux), point(2.4, 0, visible=faux), couleur="rouge", epaisseur=2)
   segment(point(5, 3, visible=faux), point(6, 0, visible=faux), couleur="rouge", epaisseur=2)
   E = point(0, 0, couleur="noir", etiquette="bas")
   F = point(2, 1.2, couleur="noir", etiquette="haut-gauche")
   G = point(5, 3, couleur="noir", etiquette="haut-gauche")
   H = point(2.4, 0, couleur="noir", etiquette="bas")
   J = point(6, 0, couleur="noir", etiquette="bas")
   ```

   Thales' theorem says that the lengths satisfy $\dfrac{EF}{EG}=\dfrac{EH}{EJ}$. Moreover, if $F$ and $G$ are on the same side of $E$, then so are $H$ and $J$; if $E$ is between $F$ and $G$, it is also between $H$ and $J$. So one number ~k~ works on both lines:

   $$\begin{align*} \overrightarrow{EF} &= k\,\overrightarrow{EG} \\ \overrightarrow{EH} &= k\,\overrightarrow{EJ} \end{align*}$$

   *Example.* If $\overrightarrow{EF}=\dfrac{2}{5}\overrightarrow{EG}$, then $\overrightarrow{EH}=\dfrac{2}{5}\overrightarrow{EJ}$. This leaves $\overrightarrow{FG}=\dfrac{3}{5}\overrightarrow{EG}$ and $\overrightarrow{HJ}=\dfrac{3}{5}\overrightarrow{EJ}$. So $\overrightarrow{EF}=\dfrac{2}{3}\overrightarrow{FG}$ and $\overrightarrow{EH}=\dfrac{2}{3}\overrightarrow{HJ}$: the number of $F$, from $E$ to $G$, is also the number of $H$, from $E$ to $J$.

   This is true in general. We have $\overrightarrow{FG}=(1-k)\,\overrightarrow{EG}$ and $\overrightarrow{HJ}=(1-k)\,\overrightarrow{EJ}$. So the number of $F$ and the number of $H$ are both equal to $\dfrac{k}{1-k}$. To remember, with the same number ~m~:

   $$\begin{align*} \text{if } \overrightarrow{EF} &= m\,\overrightarrow{FG} \\ \text{then } \overrightarrow{EH} &= m\,\overrightarrow{HJ} \end{align*}$$

   a. We draw the parallel to $d$ through $C$. Prove that it cuts the line $(AB)$ at a point $D$, different from $A$ and from $B$.
   b. Using Thales' theorem, express $\overrightarrow{BR}$ in terms of $\overrightarrow{RD}$, then $\overrightarrow{DR}$ in terms of $\overrightarrow{RA}$. Deduce that ~pqr=-1~. This is **Menelaus' theorem**.

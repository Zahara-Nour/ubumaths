We characterise the point $G$ by a vector equality in which the four vertices play the same role: it is then on all four medians at once.

1. We have $\overrightarrow{A'B}=-\dfrac{2}{3}\overrightarrow{BI}$ and $\overrightarrow{A'I}=\overrightarrow{BI}-\overrightarrow{BA'}=\dfrac{1}{3}\overrightarrow{BI}$. Since $I$ is the midpoint of $[CD]$:

   $$\overrightarrow{A'C}+\overrightarrow{A'D}=2\overrightarrow{A'I}=\dfrac{2}{3}\overrightarrow{BI}$$

   Adding $\overrightarrow{A'B}$, we obtain **$\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$**.

   We split each vector by going through $A$: $3\overrightarrow{A'A}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}=\vec{0}$. So:

   $$\overrightarrow{AA'}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$$

2. We replace $\overrightarrow{AA'}$: $\overrightarrow{AG}=\dfrac{1}{4}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$. So:

   $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD} \\ &= 4\overrightarrow{GA}+4\overrightarrow{AG}=\vec{0} \end{align*}$$

   Let $P$ be a point which satisfies the same equality. We split by going through $G$:

   $$\begin{align*} \vec{0} &= \overrightarrow{PA}+\overrightarrow{PB}+\overrightarrow{PC}+\overrightarrow{PD} \\ &= 4\overrightarrow{PG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{PG} \end{align*}$$

   So $P=G$. **$G$ satisfies the equality, and it is the only point in space which does.**

3. Let $H$ be the point defined from $B$ as $G$ is from $A$: $\overrightarrow{BH}=\dfrac{3}{4}\overrightarrow{BB'}$. The calculations of questions 1) and 2) are valid for any vertex, so $\overrightarrow{HA}+\overrightarrow{HB}+\overrightarrow{HC}+\overrightarrow{HD}=\vec{0}$. By question 2), $H=G$: $G$ is on the median $[BB']$. Similarly, $G$ is on $[CC']$ and on $[DD']$.

   This common point is unique. Indeed, if the lines $(AA')$ and $(BB')$ were the same, $A'$ would be on $(AB)$. Now $A$ is not in the plane $(BCD)$, so $(AB)$ cuts this plane at the single point $B$, and $A'\neq B$: this is impossible.

   **The four medians are concurrent at $G$, their only common point, located at three quarters of each one, starting from the vertex.** In a triangle, it was at two thirds.

   ```figure
   fenetre: -0.55 ; 6.55 ; -2.55 ; 4.95
   taille: moyenne
   description: The tetrahedron ABCD, in grey. Its four medians [AA'], [BB'], [CC'] and [DD'], in orange dashes, meet at the point G inside the solid.
   ---
   segment(point(2.4, 4.4, visible=faux), point(0, 0, visible=faux), couleur="gris")
   segment(point(2.4, 4.4, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
   segment(point(2.4, 4.4, visible=faux), point(6, 0, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(1.2, -2, visible=faux), point(6, 0, visible=faux), couleur="gris")
   segment(point(2.4, 4.4, visible=faux), point(2.4, -0.667, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(0, 0, visible=faux), point(3.2, 0.8, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(1.2, -2, visible=faux), point(2.8, 1.467, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(6, 0, visible=faux), point(1.2, 0.8, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   A = point(2.4, 4.4, couleur="noir", etiquette="haut-gauche")
   B = point(0, 0, couleur="noir", etiquette="bas-gauche")
   C = point(1.2, -2, couleur="noir", etiquette="bas-gauche")
   D = point(6, 0, couleur="noir", etiquette="bas-droite")
   A' = point(2.4, -0.667, couleur="bleu", etiquette="bas-droite")
   B' = point(3.2, 0.8, couleur="bleu", etiquette="haut-droite")
   C' = point(2.8, 1.467, couleur="bleu", etiquette="haut-droite")
   D' = point(1.2, 0.8, couleur="bleu", etiquette="haut")
   G = point(2.4, 0.6, couleur="noir", etiquette="haut-gauche")
   ```

4. Since $I$ is the midpoint of $[CD]$, $\overrightarrow{AB'}=\dfrac{2}{3}\overrightarrow{AI}=\dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)$. So:

   $$\begin{align*} \overrightarrow{A'B'} &= \overrightarrow{AB'}-\overrightarrow{AA'} \\ &= \dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)-\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right) \\ &= -\dfrac{1}{3}\overrightarrow{AB} \end{align*}$$

   No vertex plays a special role: the five other edges are calculated in the same way. **Each edge of $A'B'C'D'$ is parallel to an edge of $ABCD$, and three times shorter.** The small tetrahedron is therefore a reduction of the large one, with scale factor $\dfrac{1}{3}$. Since $\left(\dfrac{1}{3}\right)^3=\dfrac{1}{27}$, **the volume is divided by $27$**.

   Finally, $\overrightarrow{GA'}=\dfrac{1}{4}\overrightarrow{AA'}=\dfrac{1}{3}\overrightarrow{AG}=-\dfrac{1}{3}\overrightarrow{GA}$, and similarly for the other three vertices. We add these equalities:

   $$\begin{align*} &\overrightarrow{GA'}+\overrightarrow{GB'}+\overrightarrow{GC'}+\overrightarrow{GD'} \\ &= -\dfrac{1}{3}\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}\right)=\vec{0} \end{align*}$$

   By questions 2) and 3), applied to the tetrahedron $A'B'C'D'$, **its medians also meet at $G$**.

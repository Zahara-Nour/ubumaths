We characterise the point $G$ by a vector equality in which the four vertices play the same role: it is then on all four medians at once.

1.
   a. We have $\overrightarrow{A'B}=-\overrightarrow{BA'}=-\dfrac{2}{3}\overrightarrow{BI}$. Since $I$ is the midpoint of $[CD]$, $\overrightarrow{IC}+\overrightarrow{ID}=\vec{0}$, so, by vector addition:

      $$\begin{align*} \overrightarrow{A'C}+\overrightarrow{A'D} &= 2\overrightarrow{A'I}+\overrightarrow{IC}+\overrightarrow{ID} \\ &= 2\overrightarrow{A'I} \end{align*}$$

      Now $\overrightarrow{A'I}=\overrightarrow{BI}-\overrightarrow{BA'}=\dfrac{1}{3}\overrightarrow{BI}$, so $\overrightarrow{A'C}+\overrightarrow{A'D}=\dfrac{2}{3}\overrightarrow{BI}$. The sum of the three vectors is $-\dfrac{2}{3}\overrightarrow{BI}+\dfrac{2}{3}\overrightarrow{BI}$: **$\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$**.
   b. We write $\overrightarrow{A'B}=\overrightarrow{A'A}+\overrightarrow{AB}$, and similarly for $C$ and $D$. The equality becomes:

      $$3\overrightarrow{A'A}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}=\vec{0}$$

      So $3\overrightarrow{AA'}=\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}$, that is, **$\overrightarrow{AA'}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$**.

2.
   a. We replace $\overrightarrow{AA'}$: $\dfrac{3}{4}\times\dfrac{1}{3}=\dfrac{1}{4}$, so **$\overrightarrow{AG}=\dfrac{1}{4}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$**.
   b. We split each vector by going through $A$:

      $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD} \\ &= 4\overrightarrow{GA}+4\overrightarrow{AG}=\vec{0} \end{align*}$$

      **The equality is proved.**

3.
   a. We split by going through $G$:

      $$\begin{align*} &\overrightarrow{PA}+\overrightarrow{PB}+\overrightarrow{PC}+\overrightarrow{PD} \\ &= 4\overrightarrow{PG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{PG} \end{align*}$$

      This sum is zero, so $\overrightarrow{PG}=\vec{0}$: **$P=G$**. Only one point in space satisfies the equality.
   b. The calculations of questions 1) and 2) are valid for any vertex. Starting from $B$, we obtain $\overrightarrow{HA}+\overrightarrow{HB}+\overrightarrow{HC}+\overrightarrow{HD}=\vec{0}$: it is the same equality, because it does not favour any vertex. By question 3) a), **$H=G$**: $G$ is on the median $[BB']$.

      The same reasoning, starting from $C$ then from $D$, shows that $G$ is also on the other two medians. **The four medians pass through $G$, located at three quarters of each one, starting from the vertex.** In a triangle, it was at two thirds.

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

   c. The point $A$ is not in the plane $(BCD)$, so the line $(AB)$ cuts this plane at the single point $B$. Now $A'$ is in this plane and $A'\neq B$: **$A'$ is not on $(AB)$**.

      If the lines $(AA')$ and $(BB')$ were the same, this line would pass through $A$ and $B$: it would be $(AB)$, and $A'$ would be on $(AB)$. This is impossible. The two lines are therefore distinct and have at most one common point. **The four medians are concurrent, and $G$ is their only common point.**

4.
   a. In the triangle $ACD$, $I$ is the midpoint of $[CD]$, so $\overrightarrow{AI}=\dfrac{1}{2}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)$. Since $\overrightarrow{AB'}=\dfrac{2}{3}\overrightarrow{AI}$, we obtain **$\overrightarrow{AB'}=\dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)$**. So:

      $$\begin{align*} \overrightarrow{A'B'} &= \overrightarrow{AB'}-\overrightarrow{AA'} \\ &= \dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)-\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right) \\ &= -\dfrac{1}{3}\overrightarrow{AB} \end{align*}$$

   b. No vertex plays a special role: each edge of the small tetrahedron is calculated in the same way, for example $\overrightarrow{A'C'}=-\dfrac{1}{3}\overrightarrow{AC}$ or $\overrightarrow{C'D'}=-\dfrac{1}{3}\overrightarrow{CD}$. **Each edge of $A'B'C'D'$ is parallel to an edge of $ABCD$, and three times shorter.**

      The small tetrahedron is therefore a reduction of the large one, with scale factor $\dfrac{1}{3}$. Since $\left(\dfrac{1}{3}\right)^3=\dfrac{1}{27}$, **the volume is divided by $27$**.

      ```figure
      fenetre: -0.55 ; 6.55 ; -2.55 ; 4.95
      taille: moyenne
      description: The tetrahedron ABCD, in grey, and inside it the small tetrahedron A'B'C'D', in blue. The small one is upside down: A' is at the bottom and its edges are parallel to those of the large one.
      ---
      segment(point(2.4, 4.4, visible=faux), point(0, 0, visible=faux), couleur="gris")
      segment(point(2.4, 4.4, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
      segment(point(2.4, 4.4, visible=faux), point(6, 0, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(1.2, -2, visible=faux), point(6, 0, visible=faux), couleur="gris")
      segment(point(2.4, -0.667, visible=faux), point(3.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.4, -0.667, visible=faux), point(2.8, 1.467, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.4, -0.667, visible=faux), point(1.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3.2, 0.8, visible=faux), point(2.8, 1.467, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3.2, 0.8, visible=faux), point(1.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.8, 1.467, visible=faux), point(1.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      A = point(2.4, 4.4, couleur="noir", etiquette="haut-gauche")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(1.2, -2, couleur="noir", etiquette="bas-gauche")
      D = point(6, 0, couleur="noir", etiquette="bas-droite")
      A' = point(2.4, -0.667, couleur="bleu", etiquette="bas-gauche")
      B' = point(3.2, 0.8, couleur="bleu", etiquette="haut-droite")
      C' = point(2.8, 1.467, couleur="bleu", etiquette="haut-droite")
      D' = point(1.2, 0.8, couleur="bleu", etiquette="bas-gauche")
      ```

   c. We have $\overrightarrow{AG}=\dfrac{3}{4}\overrightarrow{AA'}$, so $\overrightarrow{GA'}=\dfrac{1}{4}\overrightarrow{AA'}$. Thus $\overrightarrow{GA'}=\dfrac{1}{3}\overrightarrow{AG}$, that is, **$\overrightarrow{GA'}=-\dfrac{1}{3}\overrightarrow{GA}$**. We prove similarly that $\overrightarrow{GB'}=-\dfrac{1}{3}\overrightarrow{GB}$, $\overrightarrow{GC'}=-\dfrac{1}{3}\overrightarrow{GC}$ and $\overrightarrow{GD'}=-\dfrac{1}{3}\overrightarrow{GD}$. We add these equalities:

      $$\begin{align*} &\overrightarrow{GA'}+\overrightarrow{GB'}+\overrightarrow{GC'}+\overrightarrow{GD'} \\ &= -\dfrac{1}{3}\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}\right)=\vec{0} \end{align*}$$

      By question 3), applied to the tetrahedron $A'B'C'D'$, the point which satisfies this equality is the one where its medians meet. **The medians of the small tetrahedron also meet at $G$.**

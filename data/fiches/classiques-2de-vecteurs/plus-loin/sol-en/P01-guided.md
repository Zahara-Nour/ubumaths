The idea is to turn each position into a number. Then we only have to work out a product: ~1~ for concurrent lines, ~-1~ for aligned points.

1.
   a. We use the formula that gives the position of a point from its number.

      - For ~p=2~: $\overrightarrow{BP}=\dfrac{2}{3}\overrightarrow{BC}$. But $\overrightarrow{BC}(-9\,;9)$, so $\overrightarrow{BP}(-6\,;6)$ and **$P(6\,;6)$**.
      - For ~q=1~: $\overrightarrow{CQ}=\dfrac{1}{2}\overrightarrow{CA}$. The point $Q$ is the midpoint of $[CA]$: **$Q(1.5\,;4.5)$**.
      - For $r=\dfrac{1}{2}$: the quotient $\dfrac{r}{1+r}$ is $\dfrac{1}{3}$, so $\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$. But $\overrightarrow{AB}(12\,;0)$, so $\overrightarrow{AR}(4\,;0)$ and **$R(4\,;0)$**.

   b. We look for collinear vectors.

      - $\overrightarrow{AP}(6\,;6)$ and $\overrightarrow{AO}(3.6\,;3.6)$, so $\overrightarrow{AO}=0.6\,\overrightarrow{AP}$.
      - $\overrightarrow{BQ}(-10.5\,;4.5)$ and $\overrightarrow{BO}(-8.4\,;3.6)$, so $\overrightarrow{BO}=0.8\,\overrightarrow{BQ}$.
      - $\overrightarrow{CR}(1\,;-9)$ and $\overrightarrow{CO}(0.6\,;-5.4)$, so $\overrightarrow{CO}=0.6\,\overrightarrow{CR}$.

      **So the point $O$ is on all three lines: they are concurrent.** The product is $pqr=2\times1\times\dfrac{1}{2}=1$.

   c. The quotient of $-\dfrac{1}{2}$ by $1-\dfrac{1}{2}$ is ~-1~, so $\overrightarrow{AR'}=-\overrightarrow{AB}$ and **$R'(-12\,;0)$**.

      We have $\overrightarrow{R'Q}(13.5\,;4.5)$ and $\overrightarrow{R'P}(18\,;6)$. Their determinant is zero: $13.5\times6-4.5\times18=81-81=0$. These vectors are collinear, so **$P$, $Q$ and $R'$ are aligned**. The product of the three numbers is now $2\times1\times\left(-\dfrac{1}{2}\right)=-1$.

      ```figure
      fenetre: -13.6 ; 13.4 ; -1.8 ; 10.4
      taille: grande
      description: The triangle ABC from the example. The segments [AP], [BQ] and [CR], in orange, meet at O. The red line passes through P, Q and R', which is on the line (AB), to the left of A.
      ---
      segment(point(-13, 0, visible=faux), point(13, 0, visible=faux), couleur="bleu", epaisseur=1)
      segment(point(0, 0, visible=faux), point(12, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(12, 0, visible=faux), point(3, 9, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3, 9, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0, 0, visible=faux), point(6, 6, visible=faux), couleur="orange", epaisseur=2)
      segment(point(12, 0, visible=faux), point(1.5, 4.5, visible=faux), couleur="orange", epaisseur=2)
      segment(point(3, 9, visible=faux), point(4, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(-13.2, -0.4, visible=faux), point(8.4, 6.8, visible=faux), couleur="rouge", epaisseur=2)
      A = point(0, 0, couleur="noir", etiquette="bas")
      B = point(12, 0, couleur="noir", etiquette="bas")
      C = point(3, 9, couleur="noir", etiquette="haut")
      P = point(6, 6, couleur="noir", etiquette="haut")
      Q = point(1.5, 4.5, couleur="noir", etiquette="haut-gauche")
      R = point(4, 0, couleur="noir", etiquette="bas")
      O = point(3.6, 3.6, couleur="noir", etiquette="bas-droite")
      R' = point(-12, 0, couleur="noir", etiquette="bas-droite")
      ```

2.
   a. The triangles $ABP$ and $ACP$ have bases $[BP]$ and $[PC]$, on the line $(BC)$, and the same vertex $A$. So they have the same height. The ratio of their areas is equal to the ratio of their bases:

      $$\dfrac{\text{area}(ABP)}{\text{area}(ACP)}=\dfrac{BP}{PC}=p$$

      The triangles $OBP$ and $OCP$ have the same bases $[BP]$ and $[PC]$, and the same vertex $O$. So we also have:

      $$\dfrac{\text{area}(OBP)}{\text{area}(OCP)}=\dfrac{BP}{PC}=p$$

      **Both ratios are equal to ~p~.**

   b. The point $O$ is between $A$ and $P$. So the segment $[BO]$ divides the triangle $ABP$ into two triangles, $OAB$ and $OBP$. Similarly, $[CO]$ divides $ACP$ into $OCA$ and $OCP$. We subtract:

      $$\begin{align*} \text{area}(OAB) &= \text{area}(ABP)-\text{area}(OBP) \\ &= p\times(\text{area}(ACP)-\text{area}(OCP)) \\ &= p\times\text{area}(OCA) \end{align*}$$

      So, in the diagram, the blue area is equal to ~p~ times the orange area.

      ```figure
      fenetre: -0.9 ; 9.9 ; -0.9 ; 6.8
      taille: moyenne
      description: The same diagram. The triangle OAB is shaded blue and the triangle OCA is shaded orange.
      ---
      polygone(point(5, 1.2, visible=faux), point(3, 6, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.25)
      polygone(point(5, 1.2, visible=faux), point(9, 0, visible=faux), point(3, 6, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.25)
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

   c. We do the same with the other two sides.

      - On $(CA)$, the triangles $BCQ$ and $BAQ$ have the same vertex $B$, and the triangles $OCQ$ and $OAQ$ the same vertex $O$. Their bases are $[CQ]$ and $[QA]$, and $\dfrac{CQ}{QA}=q$. By subtraction, $\text{area}(OBC)=q\times\text{area}(OAB)$.
      - On $(AB)$, the triangles $CAR$ and $CBR$ have the same vertex $C$, and the triangles $OAR$ and $OBR$ the same vertex $O$. Their bases are $[AR]$ and $[RB]$, and $\dfrac{AR}{RB}=r$. By subtraction, $\text{area}(OCA)=r\times\text{area}(OBC)$.

      The point $O$ is not on any side: these three areas are not zero, and we can divide. We obtain:

      $$\begin{align*} p &= \dfrac{\text{area}(OAB)}{\text{area}(OCA)} \\ q &= \dfrac{\text{area}(OBC)}{\text{area}(OAB)} \\ r &= \dfrac{\text{area}(OCA)}{\text{area}(OBC)} \end{align*}$$

   d. In the product ~pqr~, each of the three areas appears once in the numerator and once in the denominator. Everything cancels out: **~pqr=1~**.

3.
   a. The point $P$ is between $B$ and $C$: the line $(AP)$ has $B$ on one side and $C$ on the other. The point $Q$ is between $A$ and $C$, and $(AC)$ cuts $(AP)$ only at $A$: so $Q$ is on the same side as $C$. **The points $B$ and $Q$ are on opposite sides of $(AP)$**, so $(AP)$ cuts the segment $[BQ]$ at a point $O$, between $B$ and $Q$.

      We swap the roles. The point $Q$ is between $C$ and $A$: the line $(BQ)$ has $C$ on one side and $A$ on the other. The point $P$ is between $B$ and $C$: it is on the same side as $C$. So the points $A$ and $P$ are on opposite sides of $(BQ)$. The line $(BQ)$ therefore cuts the segment $[AP]$, and this can only be at $O$. **The point $O$ is between $A$ and $P$.**

   b. The point $O$ is between $A$ and $P$, and $C$ is not on $(AP)$. So the line $(CO)$ has $A$ on one side and $P$ on the other. The point $P$ is between $B$ and $C$, and $(BC)$ cuts $(CO)$ only at $C$: $B$ is on the same side as $P$. **So the points $A$ and $B$ are on opposite sides of $(CO)$**: this line cuts $[AB]$ at a point $S$, between $A$ and $B$.

      In the same way, we find that $O$ is between $C$ and $S$: the line $(AP)$ has $C$ on one side, $B$ and $S$ on the other.

   c. The points $P$, $Q$ and $S$ are between the vertices, and the lines $(AP)$, $(BQ)$ and $(CS)$ all pass through $O$. Let ~s~ be the number of $S$, from $A$ to $B$. By Ceva's theorem, ~pqs=1~. But ~pqr=1~, so ~pqs=pqr~. Since ~pq~ is not zero, we can divide by ~pq~: **~s=r~**.

      The points $S$ and $R$ of $(AB)$ have the same number: they are the same point. So the line $(CR)$ is the line $(CS)$, which passes through $O$. **The lines $(AP)$, $(BQ)$ and $(CR)$ are concurrent at $O$.**

4.
   a. For the medians, $P$, $Q$ and $R$ are the midpoints of the sides. They are between the vertices, and ~p=q=r=1~. So ~pqr=1~ and, by the converse of Ceva's theorem, **the three medians are concurrent**.

   b. The radius $[IR]$ is perpendicular to $(AB)$, and the radius $[IQ]$ to $(CA)$. So the triangles $AIR$ and $AIQ$ are right-angled at $R$ and at $Q$, with the same hypotenuse $[AI]$. By Pythagoras' theorem:

      $$\begin{align*} AR^2 &= AI^2-IR^2 \\ AQ^2 &= AI^2-IQ^2 \end{align*}$$

      But $IR=IQ$, because they are two radii of the circle. So $AR^2=AQ^2$. Lengths are positive, so **$AR=AQ$**.

   c. The points $P$, $Q$ and $R$ are between the vertices: their numbers are quotients of lengths.

      $$\begin{align*} p &= \dfrac{BP}{PC}=\dfrac{y}{z} \\ q &= \dfrac{CQ}{QA}=\dfrac{z}{x} \\ r &= \dfrac{AR}{RB}=\dfrac{x}{y} \end{align*}$$

      The product is ~pqr=1~, because ~x~, ~y~ and ~z~ cancel out. By the converse of Ceva's theorem, **the lines $(AP)$, $(BQ)$ and $(CR)$ are concurrent**.

      Be careful: their common point is not, in general, the centre $I$ of the circle. In the diagram, the sides measure $AB=9$, $CA=12$ and $BC=15$. We have ~x=3~, ~y=6~ and ~z=9~, so $p=\dfrac{2}{3}$, ~q=3~ and $r=\dfrac{1}{2}$. The three lines meet at $M$, which is not at $I$.

      ```figure
      fenetre: -1.2 ; 16.2 ; -1.4 ; 8.6
      taille: grande
      description: A triangle ABC and its inscribed circle with centre I, which touches the sides at P, Q and R. The segments [AP], [BQ] and [CR], in orange, meet at M, a different point from I.
      ---
      segment(point(5.4, 7.2, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0, 0, visible=faux), point(15, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(15, 0, visible=faux), point(5.4, 7.2, visible=faux), couleur="bleu", epaisseur=2)
      cercle(point(6, 3, visible=faux), rayon=3, couleur="gris", epaisseur=2)
      segment(point(5.4, 7.2, visible=faux), point(6, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(0, 0, visible=faux), point(7.8, 5.4, visible=faux), couleur="orange", epaisseur=2)
      segment(point(15, 0, visible=faux), point(3.6, 4.8, visible=faux), couleur="orange", epaisseur=2)
      A = point(5.4, 7.2, couleur="noir", etiquette="haut")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(15, 0, couleur="noir", etiquette="bas-droite")
      P = point(6, 0, couleur="noir", etiquette="bas")
      Q = point(7.8, 5.4, couleur="noir", etiquette="haut-droite")
      R = point(3.6, 4.8, couleur="noir", etiquette="haut-gauche")
      I = point(6, 3, couleur="noir", etiquette="droite")
      M = point(5.673, 3.927, couleur="noir", etiquette="aucune")
      texte(4.2, 3.75, "M")
      ```

5.
   a. We have $\overrightarrow{CD}(-27\,;-9)$ and $\overrightarrow{PQ}(-4.5\,;-1.5)$, so $\overrightarrow{CD}=6\,\overrightarrow{PQ}$: **the lines $(CD)$ and $(PQ)$ are parallel**.

      We have $\overrightarrow{BR'}(-24\,;0)$ and $\overrightarrow{R'D}(-12\,;0)$, so $\overrightarrow{BR'}=2\,\overrightarrow{R'D}$: **from $B$ to $D$, the number of $R'$ is ~2~**. We have $\overrightarrow{DR'}(12\,;0)$ and $\overrightarrow{R'A}(12\,;0)$: **from $D$ to $A$, the number of $R'$ is ~1~**. We recognise ~p=2~ and ~q=1~.

   b. The line $d$ cuts $(AB)$: it is not parallel to $(AB)$. So the parallel to $d$ through $C$ is not parallel to $(AB)$ either. **It cuts $(AB)$ at a point $D$.**

      If $D$ were at $A$, this parallel would be the line $(CA)$. But $d$ cuts $(CA)$ at $Q$ without passing through $C$: it is not parallel to $(CA)$. So $D$ is not at $A$. Similarly, $d$ cuts $(BC)$ at $P$ without passing through $C$, so **$D$ is not at $B$ either**.

   c. We apply Thales' theorem twice, with the parallel lines $d$ and $(CD)$.

      - The lines $(BC)$ and $(BD)$ meet at $B$. The line $d$ cuts them at $P$ and at $R$. We know that $\overrightarrow{BP}=p\,\overrightarrow{PC}$, so **$\overrightarrow{BR}=p\,\overrightarrow{RD}$**.
      - The lines $(AC)$ and $(AD)$ meet at $A$. The line $d$ cuts them at $Q$ and at $R$. We know that $\overrightarrow{CQ}=q\,\overrightarrow{QA}$. So, from $A$ to $C$, the number of $Q$ is $\dfrac{1}{q}$. From $A$ to $D$, the number of $R$ is also $\dfrac{1}{q}$. We go back in the other direction, from $D$ to $A$: **$\overrightarrow{DR}=q\,\overrightarrow{RA}$**.

   d. Since $\overrightarrow{RD}=-\overrightarrow{DR}$, we have:

      $$\begin{align*} \overrightarrow{BR} &= p\,\overrightarrow{RD} \\ &= -p\,\overrightarrow{DR} \\ &= -pq\,\overrightarrow{RA} \end{align*}$$

      Moreover, $\overrightarrow{AR}=r\,\overrightarrow{RB}$. We take the opposite of each side: $\overrightarrow{RA}=r\,\overrightarrow{BR}$. We substitute:

      $$\overrightarrow{BR}=-pqr\,\overrightarrow{BR}$$

      The vector $\overrightarrow{BR}$ is not zero, because $R$ is not at $B$. So ~-pqr=1~, that is **~pqr=-1~**.

      *Remark.* The product ~pqr~ is negative, so either exactly one of the three numbers is negative, or all three are. So a line that does not pass through any vertex cuts two sides of the triangle, or none. It cannot cut all three.

6.
   a. Suppose that $(PQ)$ is parallel to $(AB)$. The lines $(CA)$ and $(CB)$ meet at $C$, and $(PQ)$ cuts them at $Q$ and at $P$. We know that $\overrightarrow{CQ}=q\,\overrightarrow{QA}$. By Thales' theorem, **$\overrightarrow{CP}=q\,\overrightarrow{PB}$**.

      So the number of $P$, from $C$ to $B$, is ~q~. From $B$ to $C$, it is the reciprocal: $p=\dfrac{1}{q}$, that is **~pq=1~**. Then ~pqr=-1~ gives ~r=-1~. **This is impossible**: the number of a point is never equal to ~-1~.

   b. The points $P$ and $Q$ are not at $C$, the only point common to $(BC)$ and $(CA)$: so they are different, and the line $(PQ)$ exists.

      If $(PQ)$ passed through $A$ or through $C$, it would have two points in common with $(CA)$: this vertex and $Q$. It would be the line $(CA)$, and $P$ would be on $(CA)$, so at $C$: this is false. If $(PQ)$ passed through $B$, it would be the line $(BC)$, and $Q$ would be at $C$: this is false. **The line $(PQ)$ does not pass through any vertex.**

      So we can apply Menelaus' theorem to the points $P$, $Q$ and $T$: ~pqt=-1~. But ~pqr=-1~, so ~pqt=pqr~, and ~pq~ is not zero: **~t=r~**. The points $T$ and $R$ of $(AB)$ have the same number: they are the same point. **The points $P$, $Q$ and $R$ are aligned.**

   c. **Summary.**

      - When $P$, $Q$ and $R$ are between the vertices, **the lines $(AP)$, $(BQ)$ and $(CR)$ are concurrent if ~pqr=1~, and only in this case**.
      - When $P$, $Q$ and $R$ are on the lines $(BC)$, $(CA)$ and $(AB)$, different from the vertices, **they are aligned if ~pqr=-1~, and only in this case**.

The idea is to turn each position into a number. Then we only have to work out a product: ~1~ for concurrent lines, ~-1~ for aligned points.

1.
   a. The triangles $ABP$ and $ACP$ have bases $[BP]$ and $[PC]$, on the line $(BC)$, and the same vertex $A$. So they have the same height. The ratio of their areas is equal to the ratio of their bases:

      $$\dfrac{\text{area}(ABP)}{\text{area}(ACP)}=\dfrac{BP}{PC}=p$$

      The triangles $OBP$ and $OCP$ have the same bases $[BP]$ and $[PC]$, and the same vertex $O$. So we also have:

      $$\dfrac{\text{area}(OBP)}{\text{area}(OCP)}=\dfrac{BP}{PC}=p$$

      **Both ratios are equal to ~p~.**

      The point $O$ is between $A$ and $P$. So the segment $[BO]$ divides the triangle $ABP$ into two triangles, $OAB$ and $OBP$. Similarly, $[CO]$ divides $ACP$ into $OCA$ and $OCP$. We subtract:

      $$\begin{align*} \text{area}(OAB) &= \text{area}(ABP)-\text{area}(OBP) \\ &= p\times(\text{area}(ACP)-\text{area}(OCP)) \\ &= p\times\text{area}(OCA) \end{align*}$$

      The area of $OCA$ is not zero, because $O$ is not on $(CA)$. We can divide: **~p~ is the ratio of the area of $OAB$ to that of $OCA$**. In the diagram, the blue area is equal to ~p~ times the orange area.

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

   b. We do the same with the other two sides.

      - On $(CA)$, the triangles $BCQ$ and $BAQ$ have the same vertex $B$, and the triangles $OCQ$ and $OAQ$ the same vertex $O$. Their bases are $[CQ]$ and $[QA]$, and $\dfrac{CQ}{QA}=q$. By subtraction, $\text{area}(OBC)=q\times\text{area}(OAB)$.
      - On $(AB)$, the triangles $CAR$ and $CBR$ have the same vertex $C$, and the triangles $OAR$ and $OBR$ the same vertex $O$. Their bases are $[AR]$ and $[RB]$, and $\dfrac{AR}{RB}=r$. By subtraction, $\text{area}(OCA)=r\times\text{area}(OBC)$.

      The point $O$ is not on any side: these three areas are not zero, and we can divide. We obtain:

      $$\begin{align*} p &= \dfrac{\text{area}(OAB)}{\text{area}(OCA)} \\ q &= \dfrac{\text{area}(OBC)}{\text{area}(OAB)} \\ r &= \dfrac{\text{area}(OCA)}{\text{area}(OBC)} \end{align*}$$

      In the product ~pqr~, each of the three areas appears once in the numerator and once in the denominator. Everything cancels out: **~pqr=1~**.

2. The points $P$, $Q$ and $S$ are between the vertices, and the lines $(AP)$, $(BQ)$ and $(CS)$ all pass through $O$. Let ~s~ be the number of $S$, from $A$ to $B$. By Ceva's theorem, ~pqs=1~. But ~pqr=1~, so ~pqs=pqr~. Since ~pq~ is not zero, we can divide by ~pq~: **~s=r~**.

   The points $S$ and $R$ of $(AB)$ have the same number: they are the same point. So the line $(CR)$ is the line $(CS)$, which passes through $O$. **The lines $(AP)$, $(BQ)$ and $(CR)$ are concurrent at $O$.**

   *Why these points exist.* The question accepts this, but we can explain it. The line $(AP)$ has $B$ on one side, $C$ and $Q$ on the other: so it cuts $[BQ]$. Similarly, $(BQ)$ cuts $[AP]$. So the common point $O$ is inside the triangle. Finally, $(CO)$ has $A$ on one side, $P$ and $B$ on the other: so it cuts $[AB]$ between $A$ and $B$.

3.
   a. For the medians, $P$, $Q$ and $R$ are the midpoints of the sides. They are between the vertices, and ~p=q=r=1~. So ~pqr=1~ and, by the converse of Ceva's theorem, **the three medians are concurrent**.

   b. The radius $[IR]$ is perpendicular to $(AB)$, and the radius $[IQ]$ to $(CA)$. So the triangles $AIR$ and $AIQ$ are right-angled at $R$ and at $Q$, with the same hypotenuse $[AI]$. By Pythagoras' theorem:

      $$\begin{align*} AR^2 &= AI^2-IR^2 \\ AQ^2 &= AI^2-IQ^2 \end{align*}$$

      But $IR=IQ$, because they are two radii of the circle. So $AR^2=AQ^2$. Lengths are positive, so **$AR=AQ$**.

      We prove in the same way that $BP=BR$ and $CQ=CP$. Let ~x~ be the length $AR$, ~y~ the length $BP$ and ~z~ the length $CQ$.

      The points $P$, $Q$ and $R$ are between the vertices: their numbers are quotients of lengths.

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

4.
   a. The line $d$ cuts $(AB)$: it is not parallel to $(AB)$. So the parallel to $d$ through $C$ is not parallel to $(AB)$ either. **It cuts $(AB)$ at a point $D$.**

      If $D$ were at $A$, this parallel would be the line $(CA)$. But $d$ cuts $(CA)$ at $Q$ without passing through $C$: it is not parallel to $(CA)$. So $D$ is not at $A$. Similarly, $d$ cuts $(BC)$ at $P$ without passing through $C$, so **$D$ is not at $B$ either**.

      ```figure
      fenetre: -7 ; 5.2 ; -1 ; 4.4
      taille: grande
      description: A triangle ABC. A line d, in red, cuts the side [BC] at P, the side [CA] at Q and the line (AB) at R, outside the segment [AB]. The dashed line through C, parallel to d, cuts the line (AB) at D.
      ---
      segment(point(-6.8, 0, visible=faux), point(5, 0, visible=faux), couleur="bleu", epaisseur=1)
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4, 0, visible=faux), point(1, 3.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, 3.5, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-3.2, -0.6, visible=faux), point(3.8, 2.9, visible=faux), couleur="rouge", epaisseur=2)
      segment(point(-6.7, -0.35, visible=faux), point(1.8, 3.9, visible=faux), couleur="rouge", epaisseur=2, trait="tirets")
      A = point(0, 0, couleur="noir", etiquette="bas")
      B = point(4, 0, couleur="noir", etiquette="bas")
      C = point(1, 3.5, couleur="noir", etiquette="haut-gauche")
      P = point(2.2, 2.1, couleur="noir", etiquette="aucune")
      Q = point(0.333, 1.167, couleur="noir", etiquette="haut-gauche")
      R = point(-2, 0, couleur="noir", etiquette="bas-droite")
      D = point(-6, 0, couleur="noir", etiquette="bas-droite")
      texte(4.05, 3.1, "d", couleur="rouge")
      texte(2.95, 1.9, "P")
      ```

   b. We apply Thales' theorem twice, with the parallel lines $d$ and $(CD)$.

      - The lines $(BC)$ and $(BD)$ meet at $B$. The line $d$ cuts them at $P$ and at $R$. We know that $\overrightarrow{BP}=p\,\overrightarrow{PC}$, so **$\overrightarrow{BR}=p\,\overrightarrow{RD}$**.
      - The lines $(AC)$ and $(AD)$ meet at $A$. The line $d$ cuts them at $Q$ and at $R$. We know that $\overrightarrow{CQ}=q\,\overrightarrow{QA}$. So, from $A$ to $C$, the number of $Q$ is $\dfrac{1}{q}$. From $A$ to $D$, the number of $R$ is also $\dfrac{1}{q}$. We go back in the other direction, from $D$ to $A$: **$\overrightarrow{DR}=q\,\overrightarrow{RA}$**.

      Since $\overrightarrow{RD}=-\overrightarrow{DR}$, we have:

      $$\begin{align*} \overrightarrow{BR} &= p\,\overrightarrow{RD} \\ &= -p\,\overrightarrow{DR} \\ &= -pq\,\overrightarrow{RA} \end{align*}$$

      Moreover, $\overrightarrow{AR}=r\,\overrightarrow{RB}$. We take the opposite of each side: $\overrightarrow{RA}=r\,\overrightarrow{BR}$. We substitute:

      $$\overrightarrow{BR}=-pqr\,\overrightarrow{BR}$$

      The vector $\overrightarrow{BR}$ is not zero, because $R$ is not at $B$. So ~-pqr=1~, that is **~pqr=-1~**.

      *Remark.* The product ~pqr~ is negative, so either exactly one of the three numbers is negative, or all three are. So a line that does not pass through any vertex cuts two sides of the triangle, or none. It cannot cut all three.

      We can also prove the converse: if ~pqr=-1~, then $P$, $Q$ and $R$ are aligned.

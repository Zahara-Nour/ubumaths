Coordinates show that six midpoints of edges are in the same plane. We then only have to look at what this plane cuts in each face.

1. The coordinates of the midpoints are the means of those of the endpoints:

   $I\left(1\,;\dfrac{1}{2}\,;0\right)$, $J\left(\dfrac{1}{2}\,;1\,;0\right)$, $K\left(0\,;1\,;\dfrac{1}{2}\right)$, $L\left(0\,;\dfrac{1}{2}\,;1\right)$, $M\left(\dfrac{1}{2}\,;0\,;1\right)$ and $N\left(1\,;0\,;\dfrac{1}{2}\right)$.

   We deduce $\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$ and $\overrightarrow{IK}\left(-1\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$. Only $\overrightarrow{IJ}$ has a third coordinate equal to zero: these two vectors are not collinear, and $I$, $J$ and $K$ are not collinear.

   We look for $x$ and $y$ such that $\overrightarrow{IL}=x\overrightarrow{IJ}+y\overrightarrow{IK}$, with $\overrightarrow{IL}(-1\,;0\,;1)$. The third coordinate gives $y=2$, the second gives $x=-2$, and the first is satisfied: ~1-2=-1~. We proceed in the same way with $\overrightarrow{IM}\left(-\dfrac{1}{2}\,;-\dfrac{1}{2}\,;1\right)$ and $\overrightarrow{IN}\left(0\,;-\dfrac{1}{2}\,;\dfrac{1}{2}\right)$:

   $$\begin{align*} \overrightarrow{IL} &= -2\overrightarrow{IJ}+2\overrightarrow{IK} \\ \overrightarrow{IM} &= -3\overrightarrow{IJ}+2\overrightarrow{IK} \\ \overrightarrow{IN} &= -2\overrightarrow{IJ}+\overrightarrow{IK} \end{align*}$$

   **The points $L$, $M$ and $N$ are in the plane $(IJK)$.**

2.
   a. The points $I$ and $J$ are in the plane $(IJK)$ and in the plane $(ABC)$. These planes are distinct, because $K$ is not in $(ABC)$: they intersect along the line $(IJ)$. Since $I$ and $J$ are on two sides of the square $ABCD$, the part of this line located in the face is the segment $[IJ]$.

      Each face contains exactly two of the six points, and the same reasoning applies:
      - $[JK]$ in the face $CDHG$;
      - $[KL]$ in the face $ADHE$;
      - $[LM]$ in the face $EFGH$;
      - $[MN]$ in the face $ABFE$;
      - $[NI]$ in the face $BCGF$.

      **The cross-section is the hexagon $IJKLMN$.**

      ```figure
      fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
      taille: moyenne
      description: The cube in grey and its cross-section, the hexagon IJKLMN, in orange. Its centre O is joined to the six vertices by blue dashed segments, which make six triangles.
      ---
      polygone(point(0.32, -1.44, visible=faux), point(3.16, -0.72, visible=faux), point(4, 2, visible=faux), point(2, 4, visible=faux), point(-0.84, 3.28, visible=faux), point(-1.68, 0.56, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.18)
      segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
      segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="gris")
      segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(0.32, -1.44, visible=faux), point(3.16, -0.72, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(3.16, -0.72, visible=faux), point(4, 2, visible=faux), couleur="orange", epaisseur=3)
      segment(point(4, 2, visible=faux), point(2, 4, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(2, 4, visible=faux), point(-0.84, 3.28, visible=faux), couleur="orange", epaisseur=3)
      segment(point(-0.84, 3.28, visible=faux), point(-1.68, 0.56, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(-1.68, 0.56, visible=faux), point(0.32, -1.44, visible=faux), couleur="orange", epaisseur=3)
      segment(point(1.16, 1.28, visible=faux), point(0.32, -1.44, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(3.16, -0.72, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(4, 2, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(2, 4, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(-0.84, 3.28, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(-1.68, 0.56, visible=faux), couleur="bleu", trait="tirets")
      A = point(0, 0, couleur="gris", etiquette="haut-gauche")
      B = point(-1.68, -1.44, couleur="gris", etiquette="bas-gauche")
      C = point(2.32, -1.44, couleur="gris", etiquette="bas-droite")
      D = point(4, 0, couleur="gris", etiquette="bas-droite")
      E = point(0, 4, couleur="gris", etiquette="haut-gauche")
      F = point(-1.68, 2.56, couleur="gris", etiquette="haut-gauche")
      G = point(2.32, 2.56, couleur="gris", etiquette="haut-gauche")
      H = point(4, 4, couleur="gris", etiquette="haut-droite")
      I = point(0.32, -1.44, couleur="noir", etiquette="bas")
      J = point(3.16, -0.72, couleur="noir", etiquette="bas-droite")
      K = point(4, 2, couleur="noir", etiquette="droite")
      L = point(2, 4, couleur="noir", etiquette="haut")
      M = point(-0.84, 3.28, couleur="noir", etiquette="haut-gauche")
      N = point(-1.68, 0.56, couleur="noir", etiquette="gauche")
      O = point(1.16, 1.28, couleur="noir", etiquette="haut-droite")
      ```

   b. We compare the sides with the diagonals of the faces, using coordinates:

      $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{BD}$, $\overrightarrow{JK}=\dfrac{1}{2}\overrightarrow{CH}$, $\overrightarrow{KL}=\dfrac{1}{2}\overrightarrow{DE}$, $\overrightarrow{LM}=\dfrac{1}{2}\overrightarrow{DB}$, $\overrightarrow{MN}=\dfrac{1}{2}\overrightarrow{EB}$ and $\overrightarrow{NI}=\dfrac{1}{2}\overrightarrow{ED}$.

      With $O\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$, we also have $\overrightarrow{OI}=\dfrac{1}{2}\overrightarrow{EB}$, $\overrightarrow{OJ}=\dfrac{1}{2}\overrightarrow{ED}$ and $\overrightarrow{OK}=\dfrac{1}{2}\overrightarrow{BD}$. Moreover, $O$ is the midpoint of $[IL]$, of $[JM]$ and of $[KN]$, so $OL=OI$, $OM=OJ$ and $ON=OK$.

      The diagonals of the faces all measure $c\sqrt{2}$. The six sides and the six distances to $O$ are therefore equal to $\dfrac{c\sqrt{2}}{2}$. The six triangles with vertex $O$ are equilateral: each angle of the hexagon is made of two angles of $60^\circ$ and measures $120^\circ$. **The hexagon $IJKLMN$ is regular.**

3. An equilateral triangle with side $s$ has height $\dfrac{s\sqrt{3}}{2}$ and area $\dfrac{\sqrt{3}}{4}s^2$. Here, $s^2=\dfrac{c^2}{2}$. The area of the six triangles is:

   $$6\times\dfrac{\sqrt{3}}{4}\times\dfrac{c^2}{2}=\dfrac{3\sqrt{3}}{4}c^2$$

   **The area of the cross-section is $\dfrac{3\sqrt{3}}{4}c^2$, that is, about $1.30\,c^2$: it is larger than the area $c^2$ of a face.** For $c=4$ cm, it is $12\sqrt{3}$ cm², **that is, about $20.8$ cm²**.

4. **No.** Each side of the cross-section is in a face of the cube. A plane which does not contain a face cuts it along at most one segment: the cross-section therefore has at most one side per face. Now a cube has only six faces: the cross-section has at most six sides. If the plane contains a face, the cross-section is this face, a square.

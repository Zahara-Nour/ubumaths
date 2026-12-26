Coordinates show that six midpoints of edges are in the same plane. We then only have to look at what this plane cuts in each face.

1.
   a. We read $B(1\,;0\,;0)$, $C(1\,;1\,;0)$, $D(0\,;1\,;0)$, $E(0\,;0\,;1)$, $F(1\,;0\,;1)$ and $H(0\,;1\,;1)$. The coordinates of a midpoint are the means of those of the endpoints:

      $I\left(1\,;\dfrac{1}{2}\,;0\right)$, $J\left(\dfrac{1}{2}\,;1\,;0\right)$, $K\left(0\,;1\,;\dfrac{1}{2}\right)$, $L\left(0\,;\dfrac{1}{2}\,;1\right)$, $M\left(\dfrac{1}{2}\,;0\,;1\right)$ and $N\left(1\,;0\,;\dfrac{1}{2}\right)$.

   b. We obtain $\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$ and $\overrightarrow{IK}\left(-1\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$. The third coordinate of $\overrightarrow{IJ}$ is zero, that of $\overrightarrow{IK}$ is not: $\overrightarrow{IK}$ is not a multiple of $\overrightarrow{IJ}$, which is not zero. The two vectors are not collinear: **$I$, $J$ and $K$ are not collinear**.

2.
   a. We have $\overrightarrow{IL}(-1\,;0\,;1)$. The equality $\overrightarrow{IL}=x\overrightarrow{IJ}+y\overrightarrow{IK}$ is equivalent to the system:

      $$\begin{cases} -\dfrac{1}{2}x-y=-1 \\ \dfrac{1}{2}x+\dfrac{1}{2}y=0 \\ \dfrac{1}{2}y=1 \end{cases}$$

      The third equation gives $y=2$, the second gives $x=-2$. The first is satisfied: $-\dfrac{1}{2}\times(-2)-2=-1$. So $\overrightarrow{IL}=-2\overrightarrow{IJ}+2\overrightarrow{IK}$: **$L$ is in the plane $(IJK)$**.
   b. We have $\overrightarrow{IM}\left(-\dfrac{1}{2}\,;-\dfrac{1}{2}\,;1\right)$. The third coordinate gives $y=2$, the second gives $\dfrac{1}{2}x+1=-\dfrac{1}{2}$, so $x=-3$. The first is satisfied: $\dfrac{3}{2}-2=-\dfrac{1}{2}$. So **$\overrightarrow{IM}=-3\overrightarrow{IJ}+2\overrightarrow{IK}$**.

      We have $\overrightarrow{IN}\left(0\,;-\dfrac{1}{2}\,;\dfrac{1}{2}\right)$. The third coordinate gives $y=1$, the second gives $\dfrac{1}{2}x+\dfrac{1}{2}=-\dfrac{1}{2}$, so $x=-2$. The first is satisfied: ~1-1=0~. So **$\overrightarrow{IN}=-2\overrightarrow{IJ}+\overrightarrow{IK}$**.

      **The points $M$ and $N$ are in the plane $(IJK)$**: the six midpoints are coplanar.

3.
   a. The points $I$ and $J$ are both in the plane $(IJK)$ and in the plane $(ABC)$. These two planes are distinct, because $K$ is not in $(ABC)$: they intersect along the line $(IJ)$. The points $I$ and $J$ are on two sides of the square $ABCD$, so the part of the line $(IJ)$ located in this square is the segment $[IJ]$. **The plane cuts the face $ABCD$ along $[IJ]$.**
   b. The same reasoning holds in each face, because each one contains exactly two of the six points:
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

4.
   a. The coordinates of the midpoint of $[IL]$ are the means of those of $I\left(1\,;\dfrac{1}{2}\,;0\right)$ and $L\left(0\,;\dfrac{1}{2}\,;1\right)$: we find $\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$, which is $O$. The same calculation with $J$ and $M$, then with $K$ and $N$, gives the same point. **$O$ is the midpoint of $[IL]$, of $[JM]$ and of $[KN]$.**
   b. We have $\overrightarrow{BD}(-1\,;1\,;0)$ and $\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$, so **$\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{BD}$**. We have $\overrightarrow{EB}(1\,;0\,;-1)$ and $\overrightarrow{OI}\left(\dfrac{1}{2}\,;0\,;-\dfrac{1}{2}\right)$, so **$\overrightarrow{OI}=\dfrac{1}{2}\overrightarrow{EB}$**.

      The segments $[BD]$ and $[EB]$ are diagonals of squares with side $c$: their length is $c\sqrt{2}$, by Pythagoras' theorem. So **$IJ=OI=\dfrac{c\sqrt{2}}{2}$**.
   c. The six sides of the hexagon and the six segments joining $O$ to the vertices all have length $\dfrac{c\sqrt{2}}{2}$. The six triangles $OIJ$, $OJK$, $OKL$, $OLM$, $OMN$ and $ONI$ are therefore equilateral: their angles measure $60^\circ$.

      At each vertex of the hexagon, two of these triangles meet: the angle of the hexagon is $120^\circ$. All the sides are equal and so are all the angles: **the hexagon $IJKLMN$ is regular**.

5.
   a. In an equilateral triangle with side $s$, the height measures $\dfrac{s\sqrt{3}}{2}$, so the area is $\dfrac{\sqrt{3}}{4}s^2$. Here, $s=\dfrac{c\sqrt{2}}{2}$ and $s^2=\dfrac{c^2}{2}$. The hexagon is made of six triangles:

      $$6\times\dfrac{\sqrt{3}}{4}\times\dfrac{c^2}{2}=\dfrac{3\sqrt{3}}{4}c^2$$

      **The area of the hexagon is $\dfrac{3\sqrt{3}}{4}c^2$, that is, about $1.30\,c^2$: it is larger than the area $c^2$ of a face.**
   b. For $c=4$ cm, $\dfrac{3\sqrt{3}}{4}\times16=12\sqrt{3}$. **The area is $12\sqrt{3}$ cm², that is, about $20.8$ cm².**

6. **No.** Each side of the cross-section is in a face of the cube. A plane which does not contain a face cuts it along at most one segment: the cross-section therefore has at most one side per face. Now a cube has only six faces: the cross-section has at most six sides. If the plane contains a face, the cross-section is this face, a square. The hexagon is therefore the polygon with the most sides.

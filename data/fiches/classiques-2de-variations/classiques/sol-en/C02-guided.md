The idea is to unfold the box: on a flat drawing, the shortest path is a line segment.

1.
   a. The length of the path is ~AB+BC+CG=6+4+3=13~. **Along the edges, the ant walks ~13~ dm.**
   b. The triangle $ABC$ has a right angle at $B$. By Pythagoras' theorem, ~AC^2=6^2+4^2=52~. The edge $[CG]$ is perpendicular to the bottom face, so the triangle $ACG$ has a right angle at $C$:

      $$AG^2=AC^2+CG^2=52+9=61$$

      So **$AG=\sqrt{61}\approx7.81$ dm**. The ant cannot follow this path: it goes through the inside of the box. **No path is shorter**, because a straight line is the shortest path between two points.

2.
   a. The point $M$ is on $[EF]$ and ~EF=6~, so **~x~ is in $[0\,;6]$**. The triangle $AEM$ has a right angle at $E$, with ~AE=3~ and ~EM=x~:

      $$AM=\sqrt{x^2+9}$$

      The triangle $MFG$ has a right angle at $F$, with ~MF=6-x~ and ~FG=BC=4~:

      $$MG=\sqrt{(6-x)^2+16}$$

      We add the two lengths: **$f(x)=\sqrt{x^2+9}+\sqrt{(6-x)^2+16}$**.

   b. To two decimal places, we get:

      | $x$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $10.21$ | $9.57$ | $9.26$ | $9.24$ |

      | $x$ | $4$ | $5$ | $6$ |
      | --- | --- | --- | --- |
      | $f(x)$ | $9.47$ | $9.95$ | $10.71$ |

   c. Here is the graph of ~f~.

      ```courbe
      x: 0 ; 7
      y: 9 ; 11
      grille: 1 ; 0.5
      axes: x = x (dm) ; y = f(x) (dm)
      f(x) = sqrt(x^2+9)+sqrt((6-x)^2+16) sur [0 ; 6]   bleu
      taille: moyenne
      description: Graph of f on the interval from 0 to 6. It goes down from about 10.2 to about 9.2, reached between x = 2 and x = 3, then goes back up to about 10.7.
      ```

      We read that ~f~ seems to be decreasing, then increasing. **The minimum seems to be reached between ~2~ and ~3~.**

3.
   a. Here is the completed program.

      ```python
      from math import sqrt

      def f(x):
          am = sqrt(x**2 + 9)
          mg = sqrt((6 - x)**2 + 16)
          return am + mg

      x_min = 0
      m = f(0)
      for k in range(601):
          x = k * 0.01
          if f(x) < m:
              m = f(x)
              x_min = x
      print(x_min, m)
      ```

      With `range(601)`, the variable `k` goes from ~0~ to ~600~. Since ~600*0.01=6~, `x` goes from ~0~ to ~6~: the whole interval is scanned.

   b. **The program gives $x\approx2.57$ and a minimum of about ~9.2195~ dm.** This is not a proof: it only tried ~601~ values. Between two of these values, ~f(x)~ could be smaller.

4.
   a. Laid flat, the two faces form a rectangle of ~6~ dm by ~3+4=7~ dm. One possible path is shown as a grey dashed line, the shortest one is in orange.

      ```figure
      fenetre: -1.6 ; 7.2 ; -0.9 ; 7.9
      taille: moyenne
      description: The faces ABFE and EFGH laid flat, one above the other, attached along the edge EF. They form a rectangle of 6 dm by 7 dm. A grey dashed path goes from A to some point of EF, then to G. The orange segment joins A to G and meets EF at M.
      ---
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
      polygone(point(0, 3, visible=faux), point(6, 3, visible=faux), point(6, 7, visible=faux), point(0, 7, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
      segment(point(0, 0, visible=faux), point(4.6, 3, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      segment(point(4.6, 3, visible=faux), point(6, 7, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      segment(point(0, 0, visible=faux), point(6, 7, visible=faux), couleur="orange", epaisseur=2)
      A = point(0, 0, etiquette="bas-gauche")
      B = point(6, 0, etiquette="bas-droite")
      E = point(0, 3, etiquette="gauche")
      F = point(6, 3, etiquette="droite")
      G = point(6, 7, etiquette="haut-droite")
      H = point(0, 7, etiquette="haut-gauche")
      M = point(2.571, 3, etiquette="haut-gauche")
      texte(3, -0.45, "6 dm")
      texte(-0.2, 1.5, "3 dm", ancre="droite")
      texte(-0.2, 5, "4 dm", ancre="droite")
      ```

   b. Laying the faces flat does not change the lengths $AM$ and $MG$. On the drawing, the path of the ant goes from $A$ to $G$ through $M$. It is at least as long as the segment joining $A$ to $G$: **~f(x)>=d~**.

      This segment is a diagonal of the rectangle. By Pythagoras' theorem, ~d^2=6^2+7^2=85~. **So $d=\sqrt{85}\approx9.22$ dm.**

   c. The lengths are equal when $M$ is on the segment joining $A$ to $G$. In the triangle $AHG$ of the drawing, $E$ is on $[AH]$, and the lines $(EM)$ and $(HG)$ are parallel. Similar triangles give:

      $$\dfrac{EM}{HG}=\dfrac{AE}{AH} \text{ so } \dfrac{x}{6}=\dfrac{3}{7}$$

      **We get $x=\dfrac{18}{7}\approx2.57$**, which is indeed in $[0\,;6]$. The minimum of ~f~ is $\sqrt{85}$, reached for $x=\dfrac{18}{7}$. The program had found approximate values of these two numbers.

5. Laid flat, the faces form a rectangle each time, and the shortest path is its diagonal.

   ```figure
   fenetre: -1.7 ; 11 ; -1.1 ; 10.2
   taille: moyenne
   description: At the top, the faces ABFE and BCGF laid flat, attached along the edge BF: a rectangle of 10 dm by 3 dm. At the bottom, the faces ADHE and EFGH laid flat, attached along the edge EH: a rectangle of 9 dm by 4 dm. In each rectangle, an orange segment joins A to G.
   ---
   polygone(point(0, 6.2, visible=faux), point(6, 6.2, visible=faux), point(6, 9.2, visible=faux), point(0, 9.2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(6, 6.2, visible=faux), point(10, 6.2, visible=faux), point(10, 9.2, visible=faux), point(6, 9.2, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 6.2, visible=faux), point(10, 9.2, visible=faux), couleur="orange", epaisseur=2)
   polygone(point(0, 0, visible=faux), point(3, 0, visible=faux), point(3, 4, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(3, 0, visible=faux), point(9, 0, visible=faux), point(9, 4, visible=faux), point(3, 4, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 0, visible=faux), point(9, 4, visible=faux), couleur="orange", epaisseur=2)
   texte(-0.45, 5.8, "A")
   texte(6, 5.6, "B")
   texte(10.45, 5.8, "C")
   texte(10.45, 9.6, "G")
   texte(6, 9.75, "F")
   texte(-0.45, 9.6, "E")
   texte(-0.45, -0.4, "A")
   texte(3, -0.6, "E")
   texte(9.45, -0.4, "F")
   texte(9.45, 4.4, "G")
   texte(3, 4.55, "H")
   texte(-0.45, 4.4, "D")
   texte(3, 5.6, "6 dm")
   texte(8, 5.6, "4 dm")
   texte(-0.95, 7.7, "3 dm")
   texte(1.5, -0.6, "3 dm")
   texte(6, -0.6, "6 dm")
   texte(-0.95, 2, "4 dm")
   ```

   a. The front and right-hand faces are attached along the edge $[BF]$. They form a rectangle of ~6+4=10~ dm by ~3~ dm. **The length of the shortest path is $\sqrt{10^2+3^2}=\sqrt{109}\approx10.44$ dm.**
   b. The left-hand and top faces are attached along the edge $[EH]$. They form a rectangle of ~3+6=9~ dm by ~4~ dm. **The length of the shortest path is $\sqrt{9^2+4^2}=\sqrt{97}\approx9.85$ dm.**
   c. One side of the rectangle is the edge that is crossed. The other side is the sum of the two other lengths of the box. So two edges of the same length give the same rectangle.

      - Bottom then back: the ant crosses $[CD]$, of length ~6~, like $[EF]$. The length of the shortest path is $\sqrt{85}$ dm.
      - Bottom then right: the ant crosses $[BC]$, of length ~4~, like $[EH]$. The length of the shortest path is $\sqrt{97}$ dm.
      - Left then back: the ant crosses $[DH]$, of length ~3~, like $[BF]$. The length of the shortest path is $\sqrt{109}$ dm.

      Since ~85<97<109~, **the length of the shortest path from $A$ to $G$ is $\sqrt{85}\approx9.22$ dm.** It crosses the edge $[EF]$ or the edge $[CD]$.

6.
   a. Laid flat, the two faces form a rectangle with sides ~a~ and ~b+c~. The shortest path is its diagonal. The square of its length is:

      $$\begin{align*} &a^2+(b+c)^2 \\ &= a^2+b^2+2bc+c^2 \\ &= a^2+b^2+c^2+2bc \end{align*}$$

   b. Around an edge of length ~b~, we find ~a^2+b^2+c^2+2ac~ in the same way, and around an edge of length ~c~, we find ~a^2+b^2+c^2+2ab~. Only the last term changes. It is the smallest when the two smallest lengths are multiplied. **Rule: add the two smallest edges together, and cross an edge of the greatest length.**

      For the box, ~6^2+4^2+3^2=61~. We work out each case, according to the length of the edge crossed.

      - Edge of ~6~: ~61+2*4*3=61+24=85~.
      - Edge of ~4~: ~61+2*6*3=61+36=97~.
      - Edge of ~3~: ~61+2*6*4=61+48=109~.

      We find the three lengths again, and the smallest one comes from the edges ~4~ and ~3~.

   c. The rectangle is ~10~ cm by ~20~ cm. **The length of the shortest path is $\sqrt{10^2+20^2}=\sqrt{500}=10\sqrt{5}\approx22.4$ cm.** Using similar triangles, the distance ~x~ between one end of the edge and the crossing point satisfies $\dfrac{x}{10}=\dfrac{10}{20}$, so ~x=5~. **The path passes through the midpoint of the edge.** Along the edges, the ant would walk ~10+10+10=30~ cm.

The idea is to write the area with a single variable, the height of the rectangle, then to study where this function increases and decreases.

1. The line $(MN)$ is parallel to $(BC)$, and $[AH]$ is perpendicular to both lines. So the quadrilateral $MKHQ$ is a rectangle, and ~KH=MQ=x~.
   a. For ~x=2~, we have ~AK=8-2=6~. In the triangle $ABH$, $(MK)$ is parallel to $(BH)$. In the triangle $ABC$, $(MN)$ is parallel to $(BC)$. Similar triangles give:

      $$\dfrac{AK}{AH}=\dfrac{AM}{AB} \text{ and } \dfrac{AM}{AB}=\dfrac{MN}{BC}$$

      So $\dfrac{MN}{12}=\dfrac{6}{8}$, and $MN=12\times\dfrac{6}{8}=9$. The area is ~f(2)=9*2=18~. **For ~x=2~, the area of the rectangle is ~18~ dm².**

   b. The height of the rectangle goes from ~0~ to ~8~ dm: **~x~ is in $[0\,;8]$**. This time ~AK=8-x~, so:

      $$\begin{align*} MN &= 12\times\dfrac{8-x}{8} \\ &= 1.5(8-x) \\ &= 12-1.5x \end{align*}$$

      The area is ~f(x)=x(12-1.5x)~, that is **~f(x)=12x-1.5x^2~**.

   c. We find ~f(0)=0~ and ~f(8)=96-96=0~. **The rectangle is flat**: for ~x=0~, it is reduced to the segment $[BC]$; for ~x=8~, it is reduced to the segment $[AH]$.

2.
   a. We replace ~x~ with each value.

      | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $10.5$ | $18$ | $22.5$ | $24$ |

      | $x$ | $5$ | $6$ | $7$ | $8$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $22.5$ | $18$ | $10.5$ | $0$ |

   b. Here is the graph of ~f~.

      ```courbe
      x: 0 ; 10
      y: 0 ; 26
      grille: 1 ; 2
      axes: x = x (dm) ; y = f(x) (dm²)
      f(x) = 12*x-1.5*x^2 sur [0 ; 8]   bleu
      taille: moyenne
      description: Graph of f on the interval from 0 to 8. It starts at the point (0 ; 0), goes up to the point (4 ; 24), then goes down to the point (8 ; 0).
      ```

      We read that ~f~ seems to be increasing on $[0\,;4]$, then decreasing on $[4\,;8]$. **The area seems to be the largest for ~x=4~**, where it is ~24~ dm².

3.
   a. We group the terms, then use ~b^2-a^2=(b-a)(b+a)~:

      $$\begin{align*} &f(b)-f(a) \\ &= 12b-1.5b^2-12a+1.5a^2 \\ &= 12(b-a)-1.5(b^2-a^2) \\ &= 12(b-a)-1.5(b-a)(b+a) \\ &= (b-a)(12-1.5(a+b)) \end{align*}$$

   b. Since ~a<b~, the factor ~b-a~ is strictly positive. So ~f(b)-f(a)~ has the same sign as ~12-1.5(a+b)~.

      - If ~a<b<=4~, then ~a+b<8~, so ~1.5(a+b)<12~. The second factor is positive and ~f(a)<f(b)~: **~f~ is strictly increasing on $[0\,;4]$.**
      - If ~4<=a<b~, then ~a+b>8~, so ~1.5(a+b)>12~. The second factor is negative and ~f(a)>f(b)~: **~f~ is strictly decreasing on $[4\,;8]$.**

   c. Here is the table of variations.

      ```variation
      variable: x
      domain: 0, 4, 8

      variation: f(x)
        0: 0, bottom
        4: 24, top
        8: 0, bottom
      ```

      The maximum of ~f~ is ~24~, reached for ~x=4~. Then ~MN=12-1.5*4=6~. **The largest rectangle is ~6~ dm by ~4~ dm, and its area is ~24~ dm².**

      The area of the triangle is $\dfrac{12\times8}{2}=48$ dm². **The largest rectangle takes up half of the triangle.**

   d. We expand:

      $$\begin{align*} &24-1.5(x-4)^2 \\ &= 24-1.5(x^2-8x+16) \\ &= 24-1.5x^2+12x-24 \\ &= 12x-1.5x^2 \end{align*}$$

      So ~f(x)=24-1.5(x-4)^2~. A square is always positive or zero: we subtract from ~24~ a number that is positive or zero, so ~f(x)<=24~. Nothing is subtracted when ~x-4=0~. **We find the maximum ~24~ again, reached for ~x=4~ only.**

4.
   a. We have ~f(6)=72-54=18~, and we know that ~f(2)=18~.

      - On $[0\,;4]$, ~f~ is strictly increasing and ~f(2)=18~: the area is at least ~18~ when ~2<=x<=4~.
      - On $[4\,;8]$, ~f~ is strictly decreasing and ~f(6)=18~: the area is at least ~18~ when ~4<=x<=6~.

      **The possible heights are the numbers in $[2\,;6]$.**

   b. The rectangle is a square when ~MN=MQ~, that is ~12-1.5x=x~. We get ~2.5x=12~, so ~x=4.8~. **The square has height ~4.8~ dm and area ~4.8^2=23.04~ dm².**

      Since ~23.04<24~, **it is not the largest rectangle**. But ~23.04/24=0.96~: the square reaches ~96~ % of the maximum area.

5.
   a. The reasoning of question 1) still holds, with ~AK=h-x~. We have $\dfrac{MN}{L}=\dfrac{h-x}{h}$, so $MN=\dfrac{L(h-x)}{h}$. We multiply by the height ~x~: **$f(x)=\dfrac{Lx(h-x)}{h}$**.
   b. We expand the given expression:

      $$\begin{align*} &\dfrac{Lh}{4}-\dfrac{L}{h}\left(x-\dfrac{h}{2}\right)^2 \\ &= \dfrac{Lh}{4}-\dfrac{L}{h}\left(x^2-hx+\dfrac{h^2}{4}\right) \\ &= \dfrac{Lh}{4}-\dfrac{Lx^2}{h}+Lx-\dfrac{Lh}{4} \\ &= Lx-\dfrac{Lx^2}{h} \\ &= \dfrac{Lx(h-x)}{h} \end{align*}$$

      This is indeed ~f(x)~. The number $\dfrac{L}{h}$ is positive, and a square is positive or zero. So $f(x)\leqslant\dfrac{Lh}{4}$, with equality only for $x=\dfrac{h}{2}$.

      Now $S=\dfrac{Lh}{2}$. **The maximum area is $\dfrac{S}{2}$, half the area of the triangle. It is reached at half the height.** The rectangle is then $\dfrac{L}{2}$ by $\dfrac{h}{2}$.

   c. The area of this board is $\dfrac{6\times8}{2}=24$ dm².

      - On the hypotenuse: the base is ~10~ dm. The height ~h~ satisfies $\dfrac{10h}{2}=24$, so ~h=4.8~. The largest rectangle is **~5~ dm by ~2.4~ dm**. Its area is ~5*2.4=12~ dm² and its perimeter ~2*(5+2.4)=14.8~ dm.
      - On the side of ~8~ dm: the height is the other side of the right angle, ~6~ dm. The largest rectangle is **~4~ dm by ~3~ dm**. Its area is ~4*3=12~ dm² and its perimeter ~2*(4+3)=14~ dm.

      **The two rectangles have the same area, half that of the triangle, but not the same perimeter.**

6.
   a. For ~x=4~, we have ~KH=4~ and ~AK=8-4=4~. Since $K$ is on $[AH]$, **$K$ is the midpoint of $[AH]$**.

      Folding along $[MN]$ is a reflection in the line $(MN)$. The line $(AH)$ is perpendicular to $(MN)$, and $K$ is the midpoint of $[AH]$. **So the point $A$ lands on $H$.**

   b. From question 1), $\dfrac{AM}{AB}=\dfrac{AK}{AH}=\dfrac{1}{2}$: the point $M$ is the midpoint of $[AB]$. In the triangle $ABH$, the lines $(MQ)$ and $(AH)$ are parallel. Similar triangles give $\dfrac{BQ}{BH}=\dfrac{BM}{BA}=\dfrac{1}{2}$: **$Q$ is the midpoint of $[BH]$**.

      The fold $(MQ)$ is perpendicular to $(BH)$ and passes through its midpoint: **$B$ lands on $H$**. In the same way, $P$ is the midpoint of $[HC]$, so **$C$ also lands on $H$**.

   c. After folding, the corners $AMN$, $BMQ$ and $CNP$ have moved onto the triangles $HMN$, $HMQ$ and $HNP$.

      ```figure
      fenetre: -1 ; 13 ; -1 ; 9
      taille: moyenne
      description: The triangle ABC, dashed, and the rectangle MNPQ of height 4. The three corners are folded into the rectangle. The corner A has moved onto the triangle HMN, in blue; the corner B onto the triangle HMQ, in orange; the corner C onto the triangle HNP, in yellow. These three triangles form the rectangle. K is the midpoint of AH, Q that of BH, P that of HC.
      ---
      polygone(point(5, 0, visible=faux), point(2.5, 4, visible=faux), point(8.5, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3)
      polygone(point(5, 0, visible=faux), point(2.5, 4, visible=faux), point(2.5, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
      polygone(point(5, 0, visible=faux), point(8.5, 4, visible=faux), point(8.5, 0, visible=faux), couleur="jaune", remplissage="jaune", opacite_fond=0.35)
      polygone(point(2.5, 4, visible=faux), point(8.5, 4, visible=faux), point(8.5, 0, visible=faux), point(2.5, 0, visible=faux), couleur="noir", epaisseur=2, opacite_fond=0)
      segment(point(5, 8, visible=faux), point(2.5, 4, visible=faux), couleur="bleu", trait="tirets")
      segment(point(5, 8, visible=faux), point(8.5, 4, visible=faux), couleur="bleu", trait="tirets")
      segment(point(0, 0, visible=faux), point(2.5, 4, visible=faux), couleur="orange", trait="tirets")
      segment(point(0, 0, visible=faux), point(2.5, 0, visible=faux), couleur="orange", trait="tirets")
      segment(point(12, 0, visible=faux), point(8.5, 4, visible=faux), couleur="jaune", trait="tirets")
      segment(point(12, 0, visible=faux), point(8.5, 0, visible=faux), couleur="jaune", trait="tirets")
      segment(point(5, 8, visible=faux), point(5, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(5, 0, visible=faux), point(2.5, 4, visible=faux), couleur="noir")
      segment(point(5, 0, visible=faux), point(8.5, 4, visible=faux), couleur="noir")
      A = point(5, 8, etiquette="haut")
      B = point(0, 0, etiquette="bas-gauche")
      C = point(12, 0, etiquette="bas-droite")
      H = point(5, 0, etiquette="bas")
      K = point(5, 4, etiquette="haut-droite")
      M = point(2.5, 4, etiquette="haut-gauche")
      N = point(8.5, 4, etiquette="haut-droite")
      P = point(8.5, 0, etiquette="bas")
      Q = point(2.5, 0, etiquette="bas")
      ```

      The point $H$ is on the side $[QP]$ of the rectangle. So the segments $[HM]$ and $[HN]$ divide the rectangle into these three triangles: **the corners cover it exactly, with no gap and no overlap.**

      The triangle $ABC$ is made of the rectangle and the three corners, which together have the same area as the rectangle. **We find again that the rectangle takes up half of the triangle.**

      Note: for ~x=2~, the area of the rectangle is ~18~ dm² and that of the corners is ~48-18=30~ dm². The corners still cover the rectangle, but they stick out.

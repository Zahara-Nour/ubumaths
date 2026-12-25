The idea is to write the area with a single variable, the height of the rectangle, then to study where this function increases and decreases.

1. The segment $[AH]$ meets $[MN]$ at a point $K$. The line $(MN)$ is parallel to $(BC)$, so $MKHQ$ is a rectangle: ~KH=MQ=x~ and ~AK=8-x~.

   We use similar triangles in the triangle $ABH$, then in the triangle $ABC$:

   $$\dfrac{AK}{AH}=\dfrac{AM}{AB} \text{ and } \dfrac{AM}{AB}=\dfrac{MN}{BC}$$

   So $\dfrac{MN}{12}=\dfrac{8-x}{8}$, and ~MN=1.5(8-x)=12-1.5x~. The area is ~f(x)=x(12-1.5x)~. **We get ~f(x)=12x-1.5x^2~, with ~x~ in $[0\,;8]$.**

   | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | $0$ | $10.5$ | $18$ | $22.5$ | $24$ |

   | $x$ | $5$ | $6$ | $7$ | $8$ |
   | --- | --- | --- | --- | --- |
   | $f(x)$ | $22.5$ | $18$ | $10.5$ | $0$ |

   ```courbe
   x: 0 ; 10
   y: 0 ; 26
   grille: 1 ; 2
   axes: x = x (dm) ; y = f(x) (dm²)
   f(x) = 12*x-1.5*x^2 sur [0 ; 8]   bleu
   taille: moyenne
   description: Graph of f on the interval from 0 to 8. It starts at the point (0 ; 0), goes up to the point (4 ; 24), then goes down to the point (8 ; 0).
   ```

   We read that ~f~ seems to be increasing on $[0\,;4]$, then decreasing on $[4\,;8]$. **The maximum seems to be ~24~, reached for ~x=4~.**

2. Let ~a~ and ~b~ be two numbers in $[0\,;8]$, with ~a<b~. We use ~b^2-a^2=(b-a)(b+a)~:

   $$\begin{align*} &f(b)-f(a) \\ &= 12b-1.5b^2-12a+1.5a^2 \\ &= 12(b-a)-1.5(b^2-a^2) \\ &= (b-a)(12-1.5(a+b)) \end{align*}$$

   The factor ~b-a~ is strictly positive. We look for the sign of the other factor.

   - If ~a<b<=4~, then ~a+b<8~, so ~12-1.5(a+b)>0~ and ~f(a)<f(b)~: ~f~ is strictly increasing on $[0\,;4]$.
   - If ~4<=a<b~, then ~a+b>8~, so ~12-1.5(a+b)<0~ and ~f(a)>f(b)~: ~f~ is strictly decreasing on $[4\,;8]$.

   ```variation
   variable: x
   domain: 0, 4, 8

   variation: f(x)
     0: 0, bottom
     4: 24, top
     8: 0, bottom
   ```

   The maximum is ~24~, reached for ~x=4~, and then ~MN=12-1.5*4=6~. **The largest rectangle is ~6~ dm by ~4~ dm.**

   We have ~f(2)=24-6=18~ and ~f(6)=72-54=18~. From the table of variations, the area is less than ~18~ before ~2~ and after ~6~, and at least ~18~ in between. **The possible heights are the numbers in $[2\,;6]$.**

3.
   a. The area of the first board is $\dfrac{12\times8}{2}=48$ dm², and ~24~ is half of ~48~, at half the height. **Result: the largest rectangle takes up half of the triangle, and its height is half the height of the triangle.**

      Proof. As in question 1), $\dfrac{MN}{L}=\dfrac{h-x}{h}$. So, for ~x~ in $[0\,;h]$:

      $$f(x)=\dfrac{Lx(h-x)}{h}=Lx-\dfrac{Lx^2}{h}$$

      The area of the triangle is $S=\dfrac{Lh}{2}$, so $\dfrac{S}{2}=\dfrac{Lh}{4}$. We work out the difference:

      $$\begin{align*} \dfrac{S}{2}-f(x) &= \dfrac{Lh}{4}-Lx+\dfrac{Lx^2}{h} \\ &= \dfrac{L}{h}\left(\dfrac{h^2}{4}-hx+x^2\right) \\ &= \dfrac{L}{h}\left(x-\dfrac{h}{2}\right)^2 \end{align*}$$

      The number $\dfrac{L}{h}$ is positive and a square is positive or zero. So $f(x)\leqslant\dfrac{S}{2}$, with equality only for $x=\dfrac{h}{2}$. **This is the result stated above.** The rectangle is then $\dfrac{L}{2}$ by $\dfrac{h}{2}$.

   b. The area of this board is $\dfrac{6\times8}{2}=24$ dm². From question a), the area of the largest rectangle is ~12~ dm², whichever side is chosen. **As far as the area is concerned, both choices are equally good.** Only the shape changes.

      - On the hypotenuse: the height ~h~ satisfies $\dfrac{10h}{2}=24$, so ~h=4.8~. The rectangle is ~5~ dm by ~2.4~ dm. Its perimeter is ~2*(5+2.4)=14.8~ dm.
      - On the side of ~8~ dm: the height is ~6~ dm. The rectangle is ~4~ dm by ~3~ dm. Its perimeter is ~2*(4+3)=14~ dm.

4. For ~x=4~, we have ~KH=4~ and ~AK=8-4=4~: $K$ is the midpoint of $[AH]$. The fold $(MN)$ is perpendicular to $(AH)$ and passes through its midpoint: $A$ lands on $H$.

   We have $\dfrac{AM}{AB}=\dfrac{AK}{AH}=\dfrac{1}{2}$, so $M$ is the midpoint of $[AB]$. The lines $(MQ)$ and $(AH)$ are parallel. Similar triangles in the triangle $ABH$ show that $Q$ is the midpoint of $[BH]$. The fold $(MQ)$ is perpendicular to $(BH)$ and passes through its midpoint: $B$ lands on $H$. In the same way, $P$ is the midpoint of $[HC]$ and $C$ lands on $H$. **All three points land on $H$.**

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

   The corners have moved onto the triangles $HMN$, $HMQ$ and $HNP$. Since $H$ is on $[QP]$, these three triangles make up the rectangle exactly, with no gap and no overlap. So the three corners together have the same area as the rectangle. **The rectangle takes up half of the triangle.**

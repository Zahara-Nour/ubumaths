The length of the ladder gives a relation between ~a~ and ~b~. We turn it into a relation between the coordinates of the cat, then we check that all the points found are really reached.

1.
   a. The coordinate system is orthonormal, so ~AB^2=(0-a)^2+(b-0)^2=a^2+b^2~. The ladder is ~5~ m long, so **~a^2+b^2=25~**.
   b. For ~a=3~, ~b^2=25-9=16~ and ~b>=0~, so ~b=4~. For ~a=4~, ~b^2=25-16=9~, so ~b=3~. The height of the top changes from ~4~ m to ~3~ m: **it goes down by ~1~ m**.
   c. For ~a=5~, ~b^2=0~, so ~b=0~. The height of the top changes from ~3~ m to ~0~ m: **it goes down by ~3~ m**. For the same movement of the foot, the top goes down much more at the end.

2.
   a. The midpoint of $[AB]$ is $M\left(\dfrac{a}{2}\,;\dfrac{b}{2}\right)$.
   b. We calculate:

      $$\begin{align*} OM^2 &= \dfrac{a^2}{4}+\dfrac{b^2}{4} \\ &= \dfrac{a^2+b^2}{4}=\dfrac{25}{4} \end{align*}$$

      So $OM=\dfrac{5}{2}$: ~M~ moves on **the circle with centre ~O~ and radius $\dfrac{5}{2}$**.

   c. The triangle ~OAB~ is right-angled at ~O~. The midpoint of the hypotenuse of a right-angled triangle is at the same distance from the three vertices, so $OM=\dfrac{AB}{2}=\dfrac{5}{2}$.
   d. Since ~x>=0~ and ~y>=0~, the point $A(2x\,;0)$ is on the floor and the point $B(0\,;2y)$ is on the wall. Moreover ~M~ is on the circle, so $x^2+y^2=\dfrac{25}{4}$ and:

      $$AB^2=4x^2+4y^2=4\times\dfrac{25}{4}=25$$

      So ~AB=5~: this is a position of the ladder. The midpoint of $[AB]$ has coordinates $\left(\dfrac{2x}{2}\,;\dfrac{2y}{2}\right)$, that is, $(x\,;y)$: **it is the point ~M~**.

   e. According to questions b) and d), the cat passes through all the points of the circle such that ~x>=0~ and ~y>=0~, and only through these. **It follows a quarter circle**, from the point $\left(0\,;\dfrac{5}{2}\right)$ (vertical ladder) to the point $\left(\dfrac{5}{2}\,;0\right)$ (ladder lying on the floor).

3.
   a. The point ~P~ is on the segment $[AB]$, with ~AP=1~ and ~AB=5~. The vectors $\overrightarrow{AP}$ and $\overrightarrow{AB}$ have the same direction, so $\overrightarrow{AP}=\dfrac{1}{5}\overrightarrow{AB}$. Now $\overrightarrow{AB}\begin{pmatrix}-a\\b\end{pmatrix}$, so ~P~ has coordinates:

      $$\left(a-\dfrac{a}{5}\,;0+\dfrac{b}{5}\right)$$

      This gives **$P\left(\dfrac{4a}{5}\,;\dfrac{b}{5}\right)$**.

   b. With $x=\dfrac{4a}{5}$ and $y=\dfrac{b}{5}$:

      $$\begin{align*} \dfrac{x^2}{16}+y^2 &= \dfrac{16a^2}{25\times16}+\dfrac{b^2}{25} \\ &= \dfrac{a^2+b^2}{25}=1 \end{align*}$$

   c. We want $x=\dfrac{4a}{5}$ and $y=\dfrac{b}{5}$, that is, $a=\dfrac{5x}{4}$ and ~b=5y~. These two numbers are positive or zero, and:

      $$\begin{align*} a^2+b^2 &= \dfrac{25x^2}{16}+25y^2 \\ &= 25\left(\dfrac{x^2}{16}+y^2\right)=25 \end{align*}$$

      So this is a position of the ladder: **the one where the foot is $A\left(\dfrac{5x}{4}\,;0\right)$ and the top is $B(0\,;5y)$**. Thus ~P~ passes through all the points such that ~x>=0~, ~y>=0~ and $\dfrac{x^2}{16}+y^2=1$, and only through these.

   d. Vertical ladder: ~a=0~ and ~b=5~, so $P(0\,;1)$. Ladder lying on the floor: ~a=5~ and ~b=0~, so $P(4\,;0)$. These two points are ~1~ m and ~4~ m from ~O~: **~P~ does not move on a circle with centre ~O~**.

4.
   a. We calculate:

      $$OS^2=\left(\dfrac{x}{4}\right)^2+y^2=\dfrac{x^2}{16}+y^2=1$$

      So ~OS=1~: **~S~ is on the circle with centre ~O~ and radius ~1~**.

   b. The points ~S~ and ~P~ have the same ~y~-coordinate, and the ~x~-coordinate of ~P~ is ~4~ times that of ~S~. **The path of ~P~ is obtained by stretching ~4~ times, in the horizontal direction, the quarter circle with centre ~O~ and radius ~1~** located in the region ~x>=0~, ~y>=0~. This curve is a quarter of an **ellipse**.

      On the figure, the path of ~M~ is in blue and that of ~P~ is in orange.

      ```figure
      fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
      taille: grande
      description: The ladder with its foot 3 m from the wall, the quarter circle described by M and the quarter ellipse described by P.
      ---
      O = point(0, 0, etiquette="bas-gauche")
      segment(O, point(0, 5.3, visible=faux), couleur="noir")
      segment(O, point(5.5, 0, visible=faux), couleur="noir")
      A = point(3, 0, etiquette="bas")
      B = point(0, 4, etiquette="gauche")
      segment(A, B, couleur="gris", epaisseur=2)
      arc(O, rayon=2.5, debut=0, fin=90, couleur="bleu", epaisseur=2)
      pour i de 0 a 30:
          E[i] = point(4*sin(3*i), cos(3*i), visible=faux)
      pour i de 0 a 29:
          segment(E[i], E[i+1], couleur="orange", epaisseur=2)
      M = point(1.5, 2, etiquette="haut-droite", couleur="bleu")
      P = point(2.4, 0.8, etiquette="haut-droite", couleur="orange")
      texte(-0.35, 2.5, "2.5")
      texte(2.4, -0.35, "2.5")
      texte(-0.3, 1, "1")
      texte(4, -0.35, "4")
      ```

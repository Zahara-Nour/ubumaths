The length of the ladder gives ~a^2+b^2=25~. We turn this relation into a relation between the coordinates of the cat, then we check that all the points found are really reached.

1. The coordinate system is orthonormal and ~AB=5~, so ~a^2+b^2=25~. The midpoint of $[AB]$ is $M\left(\dfrac{a}{2}\,;\dfrac{b}{2}\right)$, so:

   $$OM^2=\dfrac{a^2}{4}+\dfrac{b^2}{4}=\dfrac{25}{4}$$

   Thus **$OM=\dfrac{5}{2}$**: ~M~ is on the circle with centre ~O~ and radius $\dfrac{5}{2}$, and its two coordinates are positive or zero.

   Conversely, let $M(x\,;y)$ be a point of this circle with ~x>=0~ and ~y>=0~. Let $A(2x\,;0)$ and $B(0\,;2y)$. Then:

   $$AB^2=4(x^2+y^2)=4\times\dfrac{25}{4}=25$$

   So ~AB=5~: this is a position of the ladder, and its midpoint is $(x\,;y)$, that is, ~M~. **The cat describes exactly the quarter circle with centre ~O~ and radius $\dfrac{5}{2}$ located in the region ~x>=0~, ~y>=0~.**

2. The point ~P~ is on $[AB]$ with ~AP=1~ and ~AB=5~, so $\overrightarrow{AP}=\dfrac{1}{5}\overrightarrow{AB}$. Since $\overrightarrow{AB}\begin{pmatrix}-a\\b\end{pmatrix}$, we obtain $P\left(a-\dfrac{a}{5}\,;\dfrac{b}{5}\right)$, that is, **$P\left(\dfrac{4a}{5}\,;\dfrac{b}{5}\right)$**.

   With $x=\dfrac{4a}{5}$ and $y=\dfrac{b}{5}$, we have ~x>=0~, ~y>=0~ and:

   $$\begin{align*} \dfrac{x^2}{16}+y^2 &= \dfrac{16a^2}{25\times16}+\dfrac{b^2}{25} \\ &= \dfrac{a^2+b^2}{25}=1 \end{align*}$$

   Conversely, let ~x>=0~ and ~y>=0~ be such that $\dfrac{x^2}{16}+y^2=1$. Let $a=\dfrac{5x}{4}$ and ~b=5y~. These numbers are positive or zero, and:

   $$\begin{align*} a^2+b^2 &= \dfrac{25x^2}{16}+25y^2 \\ &= 25\left(\dfrac{x^2}{16}+y^2\right)=25 \end{align*}$$

   This is a position of the ladder, and ~P~ then has coordinates $(x\,;y)$. **So ~P~ describes exactly the set given in the question.**

   This set contains $(0\,;1)$ (vertical ladder) and $(4\,;0)$ (ladder lying on the floor), which are ~1~ m and ~4~ m from ~O~: **it is not part of a circle with centre ~O~**.

3. Let ~S~ be the point $\left(\dfrac{x}{4}\,;y\right)$. We have:

   $$OS^2=\left(\dfrac{x}{4}\right)^2+y^2=\dfrac{x^2}{16}+y^2=1$$

   **~S~ is on the circle with centre ~O~ and radius ~1~.** The points ~S~ and ~P~ have the same ~y~-coordinate, and the ~x~-coordinate of ~P~ is ~4~ times that of ~S~. So we draw the quarter of this circle located in the region ~x>=0~, ~y>=0~, then we stretch it ~4~ times in the horizontal direction. This curve is a quarter of an **ellipse**.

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

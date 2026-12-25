Each piece of information is the equation of a plane: to solve the problem, we look for the points that three planes have in common.

1.
   a. We obtain:

      $$\begin{align*} P_1 &: 3x+2y+z=39 \\ P_2 &: 2x+3y+z=34 \\ P_3 &: x+2y+3z=26 \end{align*}$$

   b. The normal vectors $\begin{pmatrix}3\\2\\1\end{pmatrix}$ and $\begin{pmatrix}2\\3\\1\end{pmatrix}$ have the same third coordinate, but different first coordinates: they are not collinear. **The planes $P_1$ and $P_2$ are not parallel, so they intersect in a line.**

2.
   a. The coordinates of a point of ~d~ satisfy both equations. Subtracting the second from the first, we obtain $(3x+2y+z)-(2x+3y+z)=39-34$, that is, **$x-y=5$**.
   b. With ~x=t~, we have **~y=t-5~**. The equation of $P_1$ then gives:

      $$\begin{align*} z &= 39-3t-2(t-5) \\ &= 49-5t \end{align*}$$

      **We obtain $z=49-5t$.**
   c. We substitute into both equations:

      $$\begin{align*} 3t+2(t-5)+(49-5t) &= 39 \\ 2t+3(t-5)+(49-5t) &= 34 \end{align*}$$

      Both equalities are true for every real number ~t~: each point obtained is in both planes. Conversely, questions a) and b) show that every point of ~d~ has this form. So ~d~ has parametric equations:

      $$\begin{cases} x=t \\ y=-5+t \\ z=49-5t \end{cases}\ (t\in\mathbb{R})$$

      **A direction vector of ~d~ is $\begin{pmatrix}1\\1\\-5\end{pmatrix}$.**

3. The point of ~d~ with parameter ~t~ is in $P_3$ if and only if:

   $$\begin{align*} t+2(t-5)+3(49-5t) &= 26 \\ 137-12t &= 26 \\ t &= \dfrac{111}{12} \\ &= \dfrac{37}{4} \end{align*}$$

   There is only one value of ~t~, so there is **only one common point: $\left(\dfrac{37}{4}\,;\dfrac{17}{4}\,;\dfrac{11}{4}\right)$**.

   **A good sheaf gives ~9.25~ dou, a medium one ~4.25~ dou and a poor one ~2.75~ dou.** Check:

   $$\begin{align*} 3\times9.25+2\times4.25+2.75 &= 39 \\ 2\times9.25+3\times4.25+2.75 &= 34 \\ 9.25+2\times4.25+3\times2.75 &= 26 \end{align*}$$

4.
   a. We calculate the two combinations:

      $$\begin{align*} 3L_2-2L_1 &: 5y+z=24 \\ 3L_3-L_1 &: 4y+8z=39 \end{align*}$$

      We eliminate ~y~: ~5~ times the second equation minus ~4~ times the first gives $40z-4z=195-96$, so $36z=99$ and $z=\dfrac{11}{4}$. Then $5y=24-\dfrac{11}{4}=\dfrac{85}{4}$, so $y=\dfrac{17}{4}$. Finally, $L_1$ gives $3x=39-\dfrac{34}{4}-\dfrac{11}{4}=\dfrac{111}{4}$, so $x=\dfrac{37}{4}$. **We find the solution again.** Today this method is called “Gaussian elimination”: it was known in China long before Gauss.
   b. For the point of ~d~ with parameter ~t~, we have $5(t-5)+(49-5t)=24$. **So the plane with equation $5y+z=24$ contains ~d~.** This is to be expected: its equation is a combination of $L_1$ and $L_2$, which are both true on ~d~.

      Its normal vector $\begin{pmatrix}0\\5\\1\end{pmatrix}$ is not collinear with $\begin{pmatrix}3\\2\\1\end{pmatrix}$, so this plane meets $P_1$ in a line: this line is ~d~. We replace $P_2$ by another plane that meets $P_1$ in the same line. **The points common to the three planes are still those common to ~d~ and $P_3$: the solution does not change.**

5. The new plane has normal vector $\begin{pmatrix}5\\5\\2\end{pmatrix}$. For the point of ~d~ with parameter ~t~:

   $$5t+5(t-5)+2(49-5t)=73$$

   a. The equation $5x+5y+2z=73$ is true for all the points of ~d~: the plane contains ~d~. **The three planes have the whole line ~d~ in common: there are infinitely many solutions.** The information tells us nothing new: it is the sum of the first two.

      The three volumes are strictly positive if and only if ~t>0~, $t-5>0$ and $49-5t>0$, that is, **$5<t<9.8$**.
   b. On ~d~, the left-hand side is always equal to ~73~, never to ~80~. The plane with equation $5x+5y+2z=80$ has no point in common with ~d~: it is parallel to ~d~. **The three planes have no common point: there is no solution.** The pieces of information contradict each other.

      Even so, no two of the normal vectors $\begin{pmatrix}3\\2\\1\end{pmatrix}$, $\begin{pmatrix}2\\3\\1\end{pmatrix}$ and $\begin{pmatrix}5\\5\\2\end{pmatrix}$ are collinear: **any two of the planes intersect in a line**. The three lines of intersection have no common point. Any two of them lie in the same plane: so they are parallel. The three planes form a prism. The diagram shows the planes seen along the direction of ~d~, with angles not to scale: a) with ~73~ dou, b) with ~80~ dou.

      ```figure
      fenetre: -3.7 ; 3.7 ; -1.35 ; 1.75
      taille: grande
      description: The three planes seen along the direction of the line d: each plane appears as a line. The third plane is in orange. a) With 73 dou, it passes through d. b) With 80 dou, the three lines form a triangle. The angles are not to scale.
      ---
      segment(point(-1.022, -0.714, visible=faux), point(-3.621, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(-3.621, 1.466, "P₁")
      segment(point(-2.878, -0.714, visible=faux), point(-0.279, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(-0.279, 1.466, "P₂")
      segment(point(-3.6, 0, visible=faux), point(-0.3, 0, visible=faux), couleur="orange", epaisseur=2)
      point(-1.95, 0, etiquette="aucune")
      texte(-1.95, -0.27, "d")
      texte(-1.95, -1.15, "a)")
      segment(point(2.878, -0.714, visible=faux), point(0.279, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(0.279, 1.466, "P₁")
      segment(point(1.022, -0.714, visible=faux), point(3.621, 1.286, visible=faux), couleur="bleu", epaisseur=2)
      texte(3.621, 1.466, "P₂")
      segment(point(0.3, 0.953, visible=faux), point(3.6, 0.953, visible=faux), couleur="orange", epaisseur=2)
      point(1.95, 0, etiquette="aucune")
      texte(1.95, -0.27, "d")
      texte(1.95, -1.15, "b)")
      ```

6. For the point of ~d~ with parameter ~t~:

   $$\begin{align*} t+2(t-5)+m(49-5t) &= 26 \\ (3-5m)t &= 36-49m \end{align*}$$

   - If $m\neq\dfrac{3}{5}$, the number $3-5m$ is not zero: there is only one value of ~t~. **The three planes have exactly one common point.**
   - If $m=\dfrac{3}{5}$, the left-hand side is ~0~ and the right-hand side is $36-\dfrac{147}{5}=\dfrac{33}{5}$: the equation has no solution. **The three planes then have no common point**, and the third one is parallel to ~d~.

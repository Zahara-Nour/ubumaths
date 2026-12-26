Each piece of information is the equation of a plane: to solve the problem, we look for the points that three planes have in common.

1. The planes have equations $3x+2y+z=39$ and $2x+3y+z=34$. Their normal vectors $\begin{pmatrix}3\\2\\1\end{pmatrix}$ and $\begin{pmatrix}2\\3\\1\end{pmatrix}$ are not collinear: they have the same third coordinate, but different first coordinates. **So the planes $P_1$ and $P_2$ intersect in a line.**

   A point common to the two planes satisfies the difference of the two equations: $x-y=5$. So with ~x=t~, we have ~y=t-5~, then:

   $$\begin{align*} z &= 39-3t-2(t-5) \\ &= 49-5t \end{align*}$$

   Conversely, for every real number ~t~:

   $$\begin{align*} 3t+2(t-5)+(49-5t) &= 39 \\ 2t+3(t-5)+(49-5t) &= 34 \end{align*}$$

   **So the line ~d~ has parametric equations:**

   $$\begin{cases} x=t \\ y=-5+t \\ z=49-5t \end{cases}\ (t\in\mathbb{R})$$

2. The third piece of information gives the plane $P_3$, with equation $x+2y+3z=26$. The point of ~d~ with parameter ~t~ is in $P_3$ if and only if:

   $$\begin{align*} t+2(t-5)+3(49-5t) &= 26 \\ 137-12t &= 26 \\ t &= \dfrac{37}{4} \end{align*}$$

   Then $y=\dfrac{17}{4}$ and $z=\dfrac{11}{4}$. **A good sheaf gives ~9.25~ dou, a medium one ~4.25~ dou and a poor one ~2.75~ dou.** Check:

   $$\begin{align*} 3\times9.25+2\times4.25+2.75 &= 39 \\ 2\times9.25+3\times4.25+2.75 &= 34 \\ 9.25+2\times4.25+3\times2.75 &= 26 \end{align*}$$

   **The line ~d~ meets $P_3$ at a single point**: it is the only point common to the three planes.

3. For the point of ~d~ with parameter ~t~:

   $$5t+5(t-5)+2(49-5t)=73$$

   **With ~73~ dou**, the equation $5x+5y+2z=73$ is true on the whole line ~d~. The three planes have the line ~d~ in common: **the simultaneous equations have infinitely many solutions**. The information is the sum of the first two pieces. For real sheaves, the volumes are positive: we need $t-5\geqslant0$ and $49-5t\geqslant0$, that is, $5\leqslant t\leqslant9.8$. There are still infinitely many solutions.

   **With ~80~ dou**, the equation is not true for any point of ~d~: **there is no solution**. The pieces of information contradict each other. The third plane is parallel to ~d~ without containing it. Its normal vector $\begin{pmatrix}5\\5\\2\end{pmatrix}$ is collinear neither with $\begin{pmatrix}3\\2\\1\end{pmatrix}$ nor with $\begin{pmatrix}2\\3\\1\end{pmatrix}$: any two of the planes intersect in a line. The three lines of intersection are parallel, because they have no common point and any two of them lie in the same plane. The three planes form a prism. The diagram shows the planes seen along the direction of ~d~, with angles not to scale: a) with ~73~ dou, b) with ~80~ dou.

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

4. For the point of ~d~ with parameter ~t~:

   $$\begin{align*} t+2(t-5)+m(49-5t) &= 26 \\ (3-5m)t &= 36-49m \end{align*}$$

   - If $m\neq\dfrac{3}{5}$, the number $3-5m$ is not zero: there is only one value of ~t~. **The three planes have exactly one common point.**
   - If $m=\dfrac{3}{5}$, the left-hand side is ~0~ and the right-hand side is $36-\dfrac{147}{5}=\dfrac{33}{5}$: the equation has no solution. **The three planes have no common point**, and the third one is parallel to ~d~.

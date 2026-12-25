On suit chaque rayon avec une représentation paramétrique, jusqu'au plan qui reçoit l'ombre.

1. La droite passant par ~M~ et dirigée par $\vec{u}$ a pour représentation paramétrique :

   $$\begin{cases} x=a+t \\ y=b+2t \\ z=c-2t \end{cases}\ (t\in\mathbb{R})$$

   Elle coupe le sol quand $c-2t=0$, c'est-à-dire $t=\dfrac{c}{2}$. Donc **$M'\left(a+\dfrac{c}{2}\,;b+c\,;0\right)$**.

   Pour ~A~, ~B~, ~C~ et ~D~, ~c=0~ : **ces points sont leurs propres ombres**. Pour $E(0\,;0\,;2)$, $F(2\,;0\,;2)$, $G(2\,;2\,;2)$ et $H(0\,;2\,;2)$, on obtient **$E'(1\,;2\,;0)$, $F'(3\,;2\,;0)$, $G'(3\,;4\,;0)$ et $H'(1\,;4\,;0)$**.

2. Un carreau a pour côté ~1~ m. La ligne ~y=3~ sert à la question 3).

   ```figure
   fenetre: -0.8 ; 4.6 ; -0.7 ; 4.7
   grille: 1
   taille: moyenne
   description: L'ombre du cube vue de dessus, sur un quadrillage : l'hexagone ABF'G'H'D, en bleu. Le carré ABCD, sous le cube, est en tirets. La ligne y = 3 est en orange.
   ---
   polygone(point(0, 0, visible=faux), point(2, 0, visible=faux), point(3, 2, visible=faux), point(3, 4, visible=faux), point(1, 4, visible=faux), point(0, 2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   A = point(0, 0, etiquette="bas-gauche")
   B = point(2, 0, etiquette="bas-droite")
   C = point(2, 2, etiquette="haut-gauche")
   D = point(0, 2, etiquette="gauche")
   E' = point(1, 2, etiquette="haut")
   F' = point(3, 2, etiquette="droite")
   G' = point(3, 4, etiquette="haut-droite")
   H' = point(1, 4, etiquette="haut-gauche")
   segment(B, C, couleur="noir", trait="tirets")
   segment(C, D, couleur="noir", trait="tirets")
   segment(point(-0.8, 3, visible=faux), point(4.6, 3, visible=faux), couleur="orange", epaisseur=2)
   texte(4.6, 3.12, "y = 3", ancre="bas-droite")
   ```

   L'hexagone est contenu dans un rectangle de côtés ~3~ et ~4~. Il manque deux coins : deux triangles rectangles dont les côtés de l'angle droit mesurent ~1~ et ~2~. L'aire est donc :

   $$3\times4-2\times\dfrac{1\times2}{2}=10$$

   **L'ombre a pour aire ~10~ m².**

3. **Les sommets.** Le point de paramètre ~t~ du rayon passant par $M(a\,;b\,;c)$ est sur le mur quand $b+2t=3$.

   - Pour ~G~ et ~H~, $2+2t=3$ donne $t=\dfrac{1}{2}$. Ces rayons touchent le mur en $G_1\left(\dfrac{5}{2}\,;3\,;1\right)$ et $H_1\left(\dfrac{1}{2}\,;3\,;1\right)$.
   - Le rayon passant par ~F~ touche le sol en $F'(3\,;2\,;0)$, avant le mur. Entre ~F~ et ~G~, un point $I(2\,;b\,;2)$ a son ombre juste au pied du mur quand $b+2=3$, soit ~b=1~ : c'est le milieu de $[FG]$, d'ombre $I'(3\,;3\,;0)$.
   - Le point ~D~ est au sol, avant le mur. Entre ~D~ et ~H~, un point $J(0\,;2\,;c)$ a son ombre au pied du mur quand $2+c=3$, soit ~c=1~ : c'est le milieu de $[DH]$, d'ombre $J'\left(\dfrac{1}{2}\,;3\,;0\right)$.

   **Les sommets sont $I'(3\,;3\,;0)$, $G_1\left(\dfrac{5}{2}\,;3\,;1\right)$, $H_1\left(\dfrac{1}{2}\,;3\,;1\right)$ et $J'\left(\dfrac{1}{2}\,;3\,;0\right)$.**

   **L'aire sur le mur.** Les vecteurs $\overrightarrow{J'I'}\begin{pmatrix}2.5\\0\\0\end{pmatrix}$ et $\overrightarrow{H_1G_1}\begin{pmatrix}2\\0\\0\end{pmatrix}$ sont colinéaires, et $\overrightarrow{J'H_1}\begin{pmatrix}0\\0\\1\end{pmatrix}$ leur est orthogonal. **C'est un trapèze rectangle**, d'aire :

   $$\dfrac{(2.5+2)\times1}{2}=2.25$$

   **Il y a ~2.25~ m² d'ombre sur le mur.**

   **L'aire au sol.** Sans le mur, la partie de l'hexagone au-delà de la ligne ~y=3~ est le trapèze $J'I'G'H'$, de bases ~2.5~ et ~2~ et de hauteur ~1~, d'aire ~2.25~ m² aussi. Il reste donc $10-2.25$ : **~7.75~ m² d'ombre au sol**, partie sous le cube comprise.

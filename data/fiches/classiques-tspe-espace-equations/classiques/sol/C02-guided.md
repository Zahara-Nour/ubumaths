On suit chaque rayon avec une représentation paramétrique, jusqu'au plan qui reçoit l'ombre.

1.
   a. La droite a pour représentation paramétrique :

      $$\begin{cases} x=a+t \\ y=b+2t \\ z=c-2t \end{cases}\ (t\in\mathbb{R})$$

      Elle coupe le sol quand $c-2t=0$, c'est-à-dire $t=\dfrac{c}{2}$. En remplaçant, on obtient **$M'\left(a+\dfrac{c}{2}\,;b+c\,;0\right)$**.
   b. On a $E(0\,;0\,;2)$, $F(2\,;0\,;2)$, $G(2\,;2\,;2)$ et $H(0\,;2\,;2)$. Pour ces points, ~c=2~ : on ajoute ~1~ à ~a~ et ~2~ à ~b~. Donc **$E'(1\,;2\,;0)$, $F'(3\,;2\,;0)$, $G'(3\,;4\,;0)$ et $H'(1\,;4\,;0)$**.

      Pour un point du sol, ~c=0~ : **~A~, ~B~, ~C~ et ~D~ sont leurs propres ombres**.

2.
   a. $AE'=\sqrt{1^2+2^2}$ : **l'ombre mesure $\sqrt{5}$ m, soit environ ~2.24~ m**.

      Le triangle $AEE'$ est rectangle en ~A~. On note $\alpha$ l'angle en $E'$ : c'est l'angle entre le rayon et le sol. On a $\tan\alpha=\dfrac{AE}{AE'}=\dfrac{2}{\sqrt{5}}$, donc **$\alpha\approx41.8°$**.
   b. On place le pied du poteau en ~A~ : son sommet est $(0\,;0\,;h)$. L'ombre du sommet est le point $\left(\dfrac{h}{2}\,;h\,;0\right)$. La longueur de l'ombre est donc :

      $$\begin{align*} \sqrt{\dfrac{h^2}{4}+h^2} &= \sqrt{\dfrac{5h^2}{4}} \\ &= \dfrac{h\sqrt{5}}{2} \end{align*}$$

      **L'ombre mesure $\dfrac{h\sqrt{5}}{2}$.** Pour ~h=2~, on retrouve $\sqrt{5}$. Ailleurs sur le sol, la longueur est la même : toutes les coordonnées sont décalées de la même façon.

3.
   a. Si $M(a\,;b\,;c)$, alors $N(a+p\,;b+q\,;c+r)$. D'après la question 1) a), les coordonnées de $\overrightarrow{M'N'}$ sont :

      $$\begin{align*} \left(a+p+\dfrac{c+r}{2}\right)-\left(a+\dfrac{c}{2}\right) &= p+\dfrac{r}{2} \\ (b+q+c+r)-(b+c) &= q+r \\ 0-0 &= 0 \end{align*}$$

      **C'est le résultat annoncé.** Le vecteur $\overrightarrow{M'N'}$ ne dépend que de $\overrightarrow{MN}$. Or deux segments parallèles et de même longueur sont représentés par le même vecteur, en choisissant bien l'ordre des extrémités. **Leurs ombres sont donc parallèles et de même longueur** (ou réduites à des points, si les segments sont parallèles aux rayons).
   b. La face ~EFGH~ est parallèle au sol : pour deux de ses points, ~r=0~, donc $\overrightarrow{M'N'}=\overrightarrow{MN}$. Ainsi $\overrightarrow{E'F'}=\overrightarrow{EF}$, $\overrightarrow{F'G'}=\overrightarrow{FG}$ et $\overrightarrow{E'H'}=\overrightarrow{EH}$. Toutes les longueurs et tous les angles sont conservés : **l'ombre est un carré de côté ~2~, superposable à ~EFGH~**.

4.
   a. Un carreau a pour côté ~1~ m. La ligne ~y=3~ sert à la question 5).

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

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{H'G'}$ sont égaux, de coordonnées $(2\,;0\,;0)$. De même, $\overrightarrow{BF'}=\overrightarrow{DH'}$, de coordonnées $(1\,;2\,;0)$, et $\overrightarrow{F'G'}=\overrightarrow{AD}$, de coordonnées $(0\,;2\,;0)$. **Les côtés opposés de l'hexagone sont parallèles et de même longueur.**
   b. L'hexagone est contenu dans un rectangle de côtés ~3~ et ~4~. Il manque deux coins : deux triangles rectangles dont les côtés de l'angle droit mesurent ~1~ et ~2~. L'aire est donc :

      $$3\times4-2\times\dfrac{1\times2}{2}=10$$

      **L'ombre a pour aire ~10~ m².** Le carré ~ABCD~, sous le cube, a pour aire ~4~ m² : **il reste ~6~ m² d'ombre hors du cube**.

5.
   a. Un rayon touche le mur quand sa deuxième coordonnée vaut ~3~.

      - Rayon passant par ~G~ : $2+2t=3$ donne $t=\dfrac{1}{2}$, d'où **$G_1\left(\dfrac{5}{2}\,;3\,;1\right)$**.
      - Rayon passant par ~H~ : $2+2t=3$ donne $t=\dfrac{1}{2}$, d'où **$H_1\left(\dfrac{1}{2}\,;3\,;1\right)$**.
      - Rayon passant par $F(2\,;0\,;2)$ : il touche le sol pour ~t=1~, au point $F'(3\,;2\,;0)$. Il n'atteindrait le plan du mur que pour $t=\dfrac{3}{2}$. **Il touche d'abord le sol.**
   b. On a $I(2\,;1\,;2)$ et $J(0\,;2\,;1)$. La formule de la question 1) a) donne **$I'(3\,;3\,;0)$ et $J'\left(\dfrac{1}{2}\,;3\,;0\right)$**. Ces deux points ont pour coordonnées ~y=3~ et ~z=0~ : **ils sont à la fois sur le sol et sur le mur**.
   c. $\overrightarrow{J'I'}\begin{pmatrix}2.5\\0\\0\end{pmatrix}$ et $\overrightarrow{H_1G_1}\begin{pmatrix}2\\0\\0\end{pmatrix}$ sont colinéaires, et $\overrightarrow{J'H_1}\begin{pmatrix}0\\0\\1\end{pmatrix}$ leur est orthogonal. **C'est un trapèze rectangle**, de bases ~2.5~ et ~2~ et de hauteur ~1~. Son aire est $\dfrac{(2.5+2)\times1}{2}$ : **~2.25~ m² sur le mur**.

      Sans le mur, la partie de l'hexagone au-delà de la ligne ~y=3~ est le trapèze $J'I'G'H'$, de bases ~2.5~ et ~2~ et de hauteur ~1~, d'aire ~2.25~ m² aussi. Il reste donc au sol $10-2.25$ : **~7.75~ m²**.

6.
   a. Les coefficients de l'équation de ~R~ donnent le vecteur normal $\begin{pmatrix}1\\1\\-1\end{pmatrix}$ : **$\vec{v}$ est normal à ~R~**. De plus, $\overrightarrow{EC}\begin{pmatrix}2\\2\\-2\end{pmatrix}$, donc $\overrightarrow{EC}=2\vec{v}$ : **$\vec{v}$ dirige $(EC)$**.

      Le point $(a+t\,;b+t\,;c-t)$ de la droite passant par ~M~ est dans ~R~ si et seulement si :

      $$\begin{align*} (a+t)+(b+t)-(c-t) &= 0 \\ 3t &= c-a-b \end{align*}$$

      **On obtient $t=\dfrac{c-a-b}{3}$.** L'image de ~M~ est son projeté orthogonal sur ~R~.
   b. Pour $E(0\,;0\,;2)$, $t=\dfrac{2}{3}$. Pour $C(2\,;2\,;0)$, $t=-\dfrac{4}{3}$. **Les deux images sont égales : $K\left(\dfrac{2}{3}\,;\dfrac{2}{3}\,;\dfrac{4}{3}\right)$.** C'est normal, car $(EC)$ est dirigée par $\vec{v}$.

      Pour ~B~, ~D~ et ~G~, $t=-\dfrac{2}{3}$. Donc :

      $$\begin{align*} &B_2\left(\dfrac{4}{3}\,;-\dfrac{2}{3}\,;\dfrac{2}{3}\right) \\ &D_2\left(-\dfrac{2}{3}\,;\dfrac{4}{3}\,;\dfrac{2}{3}\right) \\ &G_2\left(\dfrac{4}{3}\,;\dfrac{4}{3}\,;\dfrac{8}{3}\right) \end{align*}$$

      Pour ~A~, ~F~ et ~H~, ~t=0~ : ces points sont dans ~R~. **Ils sont leurs propres images.**
   c. On calcule les vecteurs qui vont de ~K~ aux sommets :

      $$\overrightarrow{KA}\begin{pmatrix}-\frac{2}{3}\\-\frac{2}{3}\\-\frac{4}{3}\end{pmatrix},\ \overrightarrow{KB_2}\begin{pmatrix}\frac{2}{3}\\-\frac{4}{3}\\-\frac{2}{3}\end{pmatrix},\ \overrightarrow{KF}\begin{pmatrix}\frac{4}{3}\\-\frac{2}{3}\\ \frac{2}{3}\end{pmatrix}$$

      Les trois autres sont leurs opposés : $\overrightarrow{KG_2}=-\overrightarrow{KA}$, $\overrightarrow{KH}=-\overrightarrow{KB_2}$ et $\overrightarrow{KD_2}=-\overrightarrow{KF}$. Les six vecteurs ont le même carré de norme :

      $$\dfrac{4}{9}+\dfrac{4}{9}+\dfrac{16}{9}=\dfrac{8}{3}$$

      Les côtés de l'hexagone sont donnés par ces mêmes vecteurs. Par exemple, $\overrightarrow{AB_2}=\overrightarrow{KB_2}-\overrightarrow{KA}=\overrightarrow{KF}$. De même, $\overrightarrow{B_2F}=\overrightarrow{KG_2}$ et $\overrightarrow{FG_2}=\overrightarrow{KH}$. Les trois autres côtés sont opposés à ceux-ci.

      Les six rayons et les six côtés ont donc la même longueur $\sqrt{\dfrac{8}{3}}=\dfrac{2\sqrt{6}}{3}$. L'hexagone est formé de six triangles équilatéraux de sommet ~K~, dans le plan ~R~ : **il est régulier, de centre ~K~**.

      ```figure
      fenetre: -2.1 ; 2.1 ; -0.5 ; 3.8
      taille: petite
      description: L'image du cube sur le plan R, vue de face : un hexagone régulier de centre K, découpé en six triangles équilatéraux.
      ---
      polygone(point(0, 0, visible=faux), point(1.414, 0.816, visible=faux), point(1.414, 2.449, visible=faux), point(0, 3.266, visible=faux), point(-1.414, 2.449, visible=faux), point(-1.414, 0.816, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      segment(point(0, 1.633, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(1.414, 0.816, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(1.414, 2.449, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(0, 3.266, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(-1.414, 2.449, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 1.633, visible=faux), point(-1.414, 0.816, visible=faux), couleur="gris", trait="tirets")
      point(0, 1.633, etiquette="aucune")
      point(0, 0, etiquette="aucune")
      texte(0, -0.278, "A")
      point(1.414, 0.816, etiquette="aucune")
      texte(1.655, 0.678, "B₂")
      point(1.414, 2.449, etiquette="aucune")
      texte(1.655, 2.588, "F")
      point(0, 3.266, etiquette="aucune")
      texte(0, 3.544, "G₂")
      point(-1.414, 2.449, etiquette="aucune")
      texte(-1.655, 2.588, "H")
      point(-1.414, 0.816, etiquette="aucune")
      texte(-1.655, 0.678, "D₂")
      texte(0.3, 1.633, "K")
      ```

      L'aire d'un triangle équilatéral de côté ~s~ est $\dfrac{\sqrt{3}}{4}s^2$. L'aire de l'hexagone est donc :

      $$6\times\dfrac{\sqrt{3}}{4}\times\dfrac{8}{3}=4\sqrt{3}$$

      **L'aire de l'ombre est $4\sqrt{3}$ m², soit environ ~6.93~ m².**

L'image d'un point est l'intersection d'une droite issue de l'œil et du plan de la fenêtre.

1.
   a. La droite $(OM)$ est dirigée par $\overrightarrow{OM}$. Elle a pour représentation paramétrique :

      $$\begin{cases} x_t=tx \\ y_t=ty \\ z_t=tz \end{cases}\ (t\in\mathbb{R})$$

      Le point de paramètre ~t~ est sur la fenêtre si et seulement si ~ty=2~, c'est-à-dire $t=\dfrac{2}{y}$ (car $y\neq0$). Donc $M'\left(\dfrac{2x}{y}\,;2\,;\dfrac{2z}{y}\right)$ : **$X=\dfrac{2x}{y}$ et $Z=\dfrac{2z}{y}$**.
   b. Si deux points ~M~ et ~N~ ont la même image $M'$, ils sont tous les deux sur la droite $(OM')$. Réciproquement, si ~M~ et ~N~ sont alignés avec ~O~, les droites $(OM)$ et $(ON)$ sont confondues et coupent la fenêtre au même point. **Deux points ont la même image si et seulement s'ils sont alignés avec l'œil.**

2.
   a. Pour la face avant, ~y=4~, donc $X=\dfrac{x}{2}$ et $Z=\dfrac{z}{2}$. Pour la face arrière, ~y=6~, donc $X=\dfrac{x}{3}$ et $Z=\dfrac{z}{3}$.

      | Face avant | Face arrière |
      | --- | --- |
      | $A'(0.5\,;-1.5)$ | $A_1'\left(\frac{1}{3}\,;-1\right)$ |
      | $B'(1.5\,;-1.5)$ | $B_1'(1\,;-1)$ |
      | $C'(1.5\,;-0.5)$ | $C_1'\left(1\,;-\frac{1}{3}\right)$ |
      | $D'(0.5\,;-0.5)$ | $D_1'\left(\frac{1}{3}\,;-\frac{1}{3}\right)$ |

      Les côtés de chaque image sont horizontaux ou verticaux, et de même longueur. **Ce sont deux carrés, de côté ~1~ pour la face avant et $\dfrac{2}{3}$ pour la face arrière.**
   b. Une face est visible si son plan sépare l'œil et le cube.

      - Le cube est au-delà du plan ~y=4~, et l'œil en deçà : la face avant est visible.
      - Le cube est au-dessous du plan ~z=-1~, et l'œil au-dessus : la face de dessus est visible.
      - Le cube est du côté ~x>1~, et l'œil du côté ~x<1~ : la face de gauche $ADD_1A_1$ est visible.

      Pour les trois autres faces, l'œil et le cube sont du même côté du plan : elles sont cachées. **On voit la face avant, la face de dessus et la face de gauche. Le sommet caché est $B_1(3\,;6\,;-3)$**, commun aux trois faces cachées.

      Sur le dessin, les arêtes cachées sont en tirets. Les prolongements en orange servent à la question 3).

      ```figure
      fenetre: -0.25 ; 1.75 ; -1.65 ; 0.15
      taille: grande
      description: Le cube dessiné sur la fenêtre, en bleu, arêtes cachées en tirets. En orange, les images des arêtes perpendiculaires à la fenêtre se prolongent jusqu'à F.
      ---
      segment(point(0.333, -1, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1)
      segment(point(1, -0.333, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1)
      segment(point(0.333, -0.333, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1)
      segment(point(1, -1, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=1, trait="tirets")
      segment(point(0.5, -1.5, visible=faux), point(1.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -1, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -1.5, visible=faux), point(1.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -1, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(0.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -0.333, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -0.333, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -1.5, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1.5, -1.5, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      point(0.5, -1.5, etiquette="aucune")
      texte(0.42, -1.57, "A'")
      point(1.5, -1.5, etiquette="aucune")
      texte(1.58, -1.57, "B'")
      point(1.5, -0.5, etiquette="aucune")
      texte(1.6, -0.5, "C'")
      point(0.5, -0.5, etiquette="aucune")
      texte(0.6, -0.44, "D'")
      point(0.333, -1, etiquette="aucune")
      texte(0.223, -1, "A₁'")
      point(1, -1, etiquette="aucune")
      texte(1.12, -0.93, "B₁'")
      point(1, -0.333, etiquette="aucune")
      texte(1.08, -0.253, "C₁'")
      point(0.333, -0.333, etiquette="aucune")
      texte(0.213, -0.353, "D₁'")
      F = point(0, 0, etiquette="haut-gauche")
      ```

3.
   a. Le point de paramètre ~t~ a pour coordonnées $(x+ta\,;y+tb\,;z+tc)$. Pour ~t>0~, on divise par ~t~ le numérateur et le dénominateur :

      $$\begin{align*} \dfrac{2(x+ta)}{y+tb} &= \dfrac{2\left(\frac{x}{t}+a\right)}{\frac{y}{t}+b} \\ \dfrac{2(z+tc)}{y+tb} &= \dfrac{2\left(\frac{z}{t}+c\right)}{\frac{y}{t}+b} \end{align*}$$

      Quand ~t~ tend vers $+\infty$, les quotients par ~t~ tendent vers ~0~. **L'image tend vers le point $\left(\dfrac{2a}{b}\,;\dfrac{2c}{b}\right)$.** Il ne dépend pas de ~M~ : toutes les droites parallèles à $\vec{w}$ ont le même point de fuite.
   b. Ces arêtes sont dirigées par $\begin{pmatrix}0\\1\\0\end{pmatrix}$ : **leur point de fuite est $F(0\,;0)$**, juste en face de l'œil. Une droite horizontale vérifie ~c=0~ : son point de fuite est $\left(\dfrac{2a}{b}\,;0\right)$. **Les points de fuite des droites horizontales sont sur la droite d'équation ~Z=0~**, à la hauteur de l'œil : c'est la ligne d'horizon.
   c. Si ~b=0~, la droite est parallèle à la fenêtre. L'image du point de paramètre ~t~ est :

      $$\left(\dfrac{2x}{y}+t\times\dfrac{2a}{y}\,;\dfrac{2z}{y}+t\times\dfrac{2c}{y}\right)$$

      Ce point décrit une droite de vecteur directeur $\begin{pmatrix}a\\c\end{pmatrix}$. **Il n'y a pas de point de fuite : des droites parallèles entre elles et parallèles à la fenêtre ont des images parallèles.** C'est le cas des arêtes de la face avant.

4.
   a. $\overrightarrow{DC_1}\begin{pmatrix}2\\2\\0\end{pmatrix}$ et $\overrightarrow{CD_1}\begin{pmatrix}-2\\2\\0\end{pmatrix}$. Avec la formule de la question 3) a), **$V_1(2\,;0)$ et $V_2(-2\,;0)$**.

      Sur la fenêtre, $\overrightarrow{D'C_1'}\begin{pmatrix}\frac{1}{2}\\ \frac{1}{6}\end{pmatrix}$ et $\overrightarrow{D'V_1}\begin{pmatrix}\frac{3}{2}\\ \frac{1}{2}\end{pmatrix}$. Donc $\overrightarrow{D'V_1}=3\,\overrightarrow{D'C_1'}$ : **les points $D'$, $C_1'$ et $V_1$ sont alignés**.

      ```figure
      fenetre: -2.3 ; 2.3 ; -1.6 ; 0.35
      taille: grande
      description: Le même dessin, avec la ligne d'horizon. Les images des diagonales de la face de dessus, en orange, se prolongent jusqu'à V1 et V2, sur la ligne d'horizon, de part et d'autre de F.
      ---
      segment(point(-2.25, 0, visible=faux), point(2.25, 0, visible=faux), couleur="gris", epaisseur=1)
      segment(point(0.5, -1.5, visible=faux), point(1.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -1, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -1.5, visible=faux), point(1.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -1, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(0.5, -0.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1, -0.333, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.5, -1.5, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.333, -0.333, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -1.5, visible=faux), point(0.333, -1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1.5, -1.5, visible=faux), point(1, -1, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.5, -0.5, visible=faux), point(1, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(0.333, -0.333, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.5, -0.5, visible=faux), point(2, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(1.5, -0.5, visible=faux), point(-2, 0, visible=faux), couleur="orange", epaisseur=2)
      point(0, 0, etiquette="aucune")
      texte(0, 0.17, "F")
      point(2, 0, etiquette="aucune")
      texte(2, 0.17, "V₁")
      point(-2, 0, etiquette="aucune")
      texte(-2, 0.17, "V₂")
      point(0.5, -0.5, etiquette="aucune")
      texte(0.64, -0.65, "D'")
      point(1.5, -0.5, etiquette="aucune")
      texte(1.67, -0.5, "C'")
      texte(-1, 0.08, "ligne d'horizon", ancre="bas")
      ```
   b. On a $FV_1=2$. La distance de l'œil à la fenêtre est ~2~ aussi, car ~F~ est le point $(0\,;2\,;0)$ de l'espace, projeté orthogonal de ~O~ sur ~P~. **Les deux distances sont égales.**

      Devant le tableau, on trouve ~F~ en prolongeant les arêtes perpendiculaires au tableau. On trouve $V_1$ en prolongeant la diagonale d'un carré horizontal qui a un côté parallèle au tableau, par exemple un carreau du sol. **Il faut placer son œil juste en face de ~F~, à une distance du tableau égale à $FV_1$.** C'est pourquoi $V_1$ et $V_2$ s'appellent des points de distance.

5. Le point ~S~ est le milieu des diagonales $[DC_1]$ et $[CD_1]$ de la face de dessus. Les points ~D~, ~S~ et $C_1$ sont alignés, donc ils sont dans un même plan avec ~O~. Ce plan coupe la fenêtre suivant une droite, qui contient leurs images. De plus, ~S~ est entre ~D~ et $C_1$, donc $S'$ est sur le segment $[D'C_1']$. De même, $S'$ est sur le segment $[C'D_1']$. **Comme ces deux segments ne sont pas parallèles, $S'$ est leur intersection.**

   Or $S(2\,;5\,;-1)$, donc **$S'(0.8\,;-0.4)$**. Le milieu de $[D'C_1']$ est :

   $$\left(\dfrac{0.5+1}{2}\,;\dfrac{-\frac{1}{2}-\frac{1}{3}}{2}\right)=\left(0.75\,;-\dfrac{5}{12}\right)$$

   **L'image du milieu n'est pas le milieu de l'image** : elle est plus proche de $C_1'$, car la moitié la plus éloignée paraît plus petite.

6. De $Z=\dfrac{2\times(-3)}{y}$, on tire **$y=-\dfrac{6}{Z}$**, qui est bien positif. Puis $X=\dfrac{2x}{y}$ donne $x=\dfrac{Xy}{2}$, soit **$x=-\dfrac{3X}{Z}$**.

   Pour $(1\,;-1)$, on obtient ~y=6~ et ~x=3~ : **c'est le point $B_1(3\,;6\,;-3)$**.

   **Sans savoir que le point est au sol, on ne peut pas le retrouver** : tous les points de la droite $(OB_1)$ situés derrière la fenêtre ont la même image. Une photo seule ne donne donc pas la distance d'un objet.

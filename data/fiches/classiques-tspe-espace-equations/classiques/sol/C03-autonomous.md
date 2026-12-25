L'image d'un point est l'intersection d'une droite issue de l'œil et du plan de la fenêtre.

1. Les points de $(OM)$ ont pour coordonnées $(tx\,;ty\,;tz)$, où ~t~ est un réel. Un tel point est sur la fenêtre si et seulement si ~ty=2~, c'est-à-dire $t=\dfrac{2}{y}$. Donc :

   $$X=\dfrac{2x}{y},\ Z=\dfrac{2z}{y}$$

   Si ~M~ et ~N~ ont la même image $M'$, ils sont tous les deux sur la droite $(OM')$. Réciproquement, si ~M~ et ~N~ sont alignés avec ~O~, les droites $(OM)$ et $(ON)$ sont confondues et coupent la fenêtre au même point. **Deux points ont la même image si et seulement s'ils sont alignés avec l'œil.**

2. Pour la face avant, ~y=4~, donc $X=\dfrac{x}{2}$ et $Z=\dfrac{z}{2}$. Pour la face arrière, ~y=6~, donc $X=\dfrac{x}{3}$ et $Z=\dfrac{z}{3}$.

   | Face avant | Face arrière |
   | --- | --- |
   | $A'(0.5\,;-1.5)$ | $A_1'\left(\frac{1}{3}\,;-1\right)$ |
   | $B'(1.5\,;-1.5)$ | $B_1'(1\,;-1)$ |
   | $C'(1.5\,;-0.5)$ | $C_1'\left(1\,;-\frac{1}{3}\right)$ |
   | $D'(0.5\,;-0.5)$ | $D_1'\left(\frac{1}{3}\,;-\frac{1}{3}\right)$ |

   Une face est visible si son plan sépare l'œil et le cube. C'est le cas de la face avant (plan ~y=4~), de la face de dessus (plan ~z=-1~, l'œil est au-dessus) et de la face de gauche (plan ~x=1~, l'œil est à gauche). Les trois autres faces sont cachées. **Le sommet caché est $B_1$**, commun à ces trois faces : les trois arêtes qui en partent sont en tirets.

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

   Les prolongements en orange servent à la question 4).

3. Le point de paramètre ~t~ de la droite a pour coordonnées $(x+ta\,;y+tb\,;z+tc)$. Pour ~t>0~, on divise par ~t~ le numérateur et le dénominateur :

   $$\begin{align*} \dfrac{2(x+ta)}{y+tb} &= \dfrac{2\left(\frac{x}{t}+a\right)}{\frac{y}{t}+b} \\ \dfrac{2(z+tc)}{y+tb} &= \dfrac{2\left(\frac{z}{t}+c\right)}{\frac{y}{t}+b} \end{align*}$$

   Quand ~t~ tend vers $+\infty$, les quotients par ~t~ tendent vers ~0~. **L'image tend vers $\left(\dfrac{2a}{b}\,;\dfrac{2c}{b}\right)$, qui ne dépend que de $\vec{w}$.** Toutes les droites parallèles à $\vec{w}$ ont donc le même point de fuite.

   **Droites horizontales.** On a ~c=0~ : le point de fuite est $\left(\dfrac{2a}{b}\,;0\right)$. **Il est sur la droite d'équation ~Z=0~**, à la hauteur de l'œil : c'est la ligne d'horizon.

   **Si ~b=0~**, la droite est parallèle à la fenêtre et l'image du point de paramètre ~t~ est :

   $$\left(\dfrac{2x}{y}+t\times\dfrac{2a}{y}\,;\dfrac{2z}{y}+t\times\dfrac{2c}{y}\right)$$

   Ce point décrit une droite de vecteur directeur $\begin{pmatrix}a\\c\end{pmatrix}$. **Il n'y a pas de point de fuite : des droites parallèles entre elles et parallèles à la fenêtre ont des images parallèles.**

4. Les arêtes perpendiculaires à la fenêtre sont dirigées par $\begin{pmatrix}0\\1\\0\end{pmatrix}$ : **$F(0\,;0)$**. C'est le point $(0\,;2\,;0)$ de l'espace, projeté orthogonal de l'œil sur la fenêtre.

   Les diagonales sont dirigées par $\overrightarrow{DC_1}\begin{pmatrix}2\\2\\0\end{pmatrix}$ et $\overrightarrow{CD_1}\begin{pmatrix}-2\\2\\0\end{pmatrix}$ : **$V_1(2\,;0)$ et $V_2(-2\,;0)$**.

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

   On remarque que $FV_1=FV_2=2$ : c'est exactement la distance de l'œil à la fenêtre.

   Devant le tableau, on trouve ~F~ en prolongeant les arêtes perpendiculaires au tableau. On trouve $V_1$ en prolongeant la diagonale d'un carré horizontal qui a un côté parallèle au tableau, par exemple un carreau du sol. **Il faut placer son œil juste en face de ~F~, à une distance du tableau égale à $FV_1$.** C'est pourquoi $V_1$ et $V_2$ s'appellent des points de distance.

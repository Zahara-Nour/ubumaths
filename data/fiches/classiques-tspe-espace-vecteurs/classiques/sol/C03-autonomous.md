Les coordonnées montrent que six milieux d'arêtes sont dans un même plan. Il suffit ensuite de regarder ce que ce plan coupe dans chaque face.

1. Les coordonnées des milieux sont les moyennes de celles des extrémités :

   $I\left(1\,;\dfrac{1}{2}\,;0\right)$, $J\left(\dfrac{1}{2}\,;1\,;0\right)$, $K\left(0\,;1\,;\dfrac{1}{2}\right)$, $L\left(0\,;\dfrac{1}{2}\,;1\right)$, $M\left(\dfrac{1}{2}\,;0\,;1\right)$ et $N\left(1\,;0\,;\dfrac{1}{2}\right)$.

   On en déduit $\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$ et $\overrightarrow{IK}\left(-1\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$. Seule la troisième coordonnée de $\overrightarrow{IJ}$ est nulle : ces deux vecteurs ne sont pas colinéaires, et $I$, $J$ et $K$ ne sont pas alignés.

   On cherche $x$ et $y$ tels que $\overrightarrow{IL}=x\overrightarrow{IJ}+y\overrightarrow{IK}$, avec $\overrightarrow{IL}(-1\,;0\,;1)$. La troisième coordonnée donne $y=2$, la deuxième donne $x=-2$, et la première est vérifiée : ~1-2=-1~. On procède de même avec $\overrightarrow{IM}\left(-\dfrac{1}{2}\,;-\dfrac{1}{2}\,;1\right)$ et $\overrightarrow{IN}\left(0\,;-\dfrac{1}{2}\,;\dfrac{1}{2}\right)$ :

   $$\begin{align*} \overrightarrow{IL} &= -2\overrightarrow{IJ}+2\overrightarrow{IK} \\ \overrightarrow{IM} &= -3\overrightarrow{IJ}+2\overrightarrow{IK} \\ \overrightarrow{IN} &= -2\overrightarrow{IJ}+\overrightarrow{IK} \end{align*}$$

   **Les points $L$, $M$ et $N$ sont dans le plan $(IJK)$.**

2.
   a. Les points $I$ et $J$ sont dans le plan $(IJK)$ et dans le plan $(ABC)$. Ces plans sont distincts, car $K$ n'est pas dans $(ABC)$ : ils se coupent suivant la droite $(IJ)$. Comme $I$ et $J$ sont sur deux côtés du carré $ABCD$, la partie de cette droite située dans la face est le segment $[IJ]$.

      Chaque face contient exactement deux des six points, et le même raisonnement s'applique :
      - $[JK]$ dans la face $CDHG$ ;
      - $[KL]$ dans la face $ADHE$ ;
      - $[LM]$ dans la face $EFGH$ ;
      - $[MN]$ dans la face $ABFE$ ;
      - $[NI]$ dans la face $BCGF$.

      **La section est l'hexagone $IJKLMN$.**

      ```figure
      fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
      taille: moyenne
      description: Le cube en gris et sa section, l'hexagone IJKLMN, en orange. Son centre O est relié aux six sommets par des segments bleus en tirets, qui forment six triangles.
      ---
      polygone(point(0.32, -1.44, visible=faux), point(3.16, -0.72, visible=faux), point(4, 2, visible=faux), point(2, 4, visible=faux), point(-0.84, 3.28, visible=faux), point(-1.68, 0.56, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.18)
      segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
      segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="gris")
      segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(0.32, -1.44, visible=faux), point(3.16, -0.72, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(3.16, -0.72, visible=faux), point(4, 2, visible=faux), couleur="orange", epaisseur=3)
      segment(point(4, 2, visible=faux), point(2, 4, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(2, 4, visible=faux), point(-0.84, 3.28, visible=faux), couleur="orange", epaisseur=3)
      segment(point(-0.84, 3.28, visible=faux), point(-1.68, 0.56, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(-1.68, 0.56, visible=faux), point(0.32, -1.44, visible=faux), couleur="orange", epaisseur=3)
      segment(point(1.16, 1.28, visible=faux), point(0.32, -1.44, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(3.16, -0.72, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(4, 2, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(2, 4, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(-0.84, 3.28, visible=faux), couleur="bleu", trait="tirets")
      segment(point(1.16, 1.28, visible=faux), point(-1.68, 0.56, visible=faux), couleur="bleu", trait="tirets")
      A = point(0, 0, couleur="gris", etiquette="haut-gauche")
      B = point(-1.68, -1.44, couleur="gris", etiquette="bas-gauche")
      C = point(2.32, -1.44, couleur="gris", etiquette="bas-droite")
      D = point(4, 0, couleur="gris", etiquette="bas-droite")
      E = point(0, 4, couleur="gris", etiquette="haut-gauche")
      F = point(-1.68, 2.56, couleur="gris", etiquette="haut-gauche")
      G = point(2.32, 2.56, couleur="gris", etiquette="haut-gauche")
      H = point(4, 4, couleur="gris", etiquette="haut-droite")
      I = point(0.32, -1.44, couleur="noir", etiquette="bas")
      J = point(3.16, -0.72, couleur="noir", etiquette="bas-droite")
      K = point(4, 2, couleur="noir", etiquette="droite")
      L = point(2, 4, couleur="noir", etiquette="haut")
      M = point(-0.84, 3.28, couleur="noir", etiquette="haut-gauche")
      N = point(-1.68, 0.56, couleur="noir", etiquette="gauche")
      O = point(1.16, 1.28, couleur="noir", etiquette="haut-droite")
      ```

   b. On compare les côtés aux diagonales des faces, par les coordonnées :

      $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{BD}$, $\overrightarrow{JK}=\dfrac{1}{2}\overrightarrow{CH}$, $\overrightarrow{KL}=\dfrac{1}{2}\overrightarrow{DE}$, $\overrightarrow{LM}=\dfrac{1}{2}\overrightarrow{DB}$, $\overrightarrow{MN}=\dfrac{1}{2}\overrightarrow{EB}$ et $\overrightarrow{NI}=\dfrac{1}{2}\overrightarrow{ED}$.

      Avec $O\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$, on a aussi $\overrightarrow{OI}=\dfrac{1}{2}\overrightarrow{EB}$, $\overrightarrow{OJ}=\dfrac{1}{2}\overrightarrow{ED}$ et $\overrightarrow{OK}=\dfrac{1}{2}\overrightarrow{BD}$. De plus, $O$ est le milieu de $[IL]$, de $[JM]$ et de $[KN]$, donc $OL=OI$, $OM=OJ$ et $ON=OK$.

      Les diagonales des faces mesurent toutes $c\sqrt{2}$. Les six côtés et les six distances à $O$ sont donc égaux à $\dfrac{c\sqrt{2}}{2}$. Les six triangles de sommet $O$ sont équilatéraux : chaque angle de l'hexagone est formé de deux angles de $60^\circ$ et mesure $120^\circ$. **L'hexagone $IJKLMN$ est régulier.**

3. Un triangle équilatéral de côté $s$ a pour hauteur $\dfrac{s\sqrt{3}}{2}$ et pour aire $\dfrac{\sqrt{3}}{4}s^2$. Ici, $s^2=\dfrac{c^2}{2}$. L'aire des six triangles est :

   $$6\times\dfrac{\sqrt{3}}{4}\times\dfrac{c^2}{2}=\dfrac{3\sqrt{3}}{4}c^2$$

   **L'aire de la section est $\dfrac{3\sqrt{3}}{4}c^2$, soit environ $1.30\,c^2$ : elle est plus grande que l'aire $c^2$ d'une face.** Pour $c=4$ cm, elle vaut $12\sqrt{3}$ cm², **soit environ $20.8$ cm²**.

4. **Non.** Chaque côté de la section est dans une face du cube. Un plan qui ne contient pas une face la coupe suivant un segment au plus : la section a donc au plus un côté par face. Or un cube n'a que six faces : la section a au plus six côtés. Si le plan contient une face, la section est cette face, un carré.

Les coordonnées montrent que six milieux d'arêtes sont dans un même plan. Il suffit ensuite de regarder ce que ce plan coupe dans chaque face.

1.
   a. On lit $B(1\,;0\,;0)$, $C(1\,;1\,;0)$, $D(0\,;1\,;0)$, $E(0\,;0\,;1)$, $F(1\,;0\,;1)$ et $H(0\,;1\,;1)$. Les coordonnées d'un milieu sont les moyennes de celles des extrémités :

      $I\left(1\,;\dfrac{1}{2}\,;0\right)$, $J\left(\dfrac{1}{2}\,;1\,;0\right)$, $K\left(0\,;1\,;\dfrac{1}{2}\right)$, $L\left(0\,;\dfrac{1}{2}\,;1\right)$, $M\left(\dfrac{1}{2}\,;0\,;1\right)$ et $N\left(1\,;0\,;\dfrac{1}{2}\right)$.

   b. On obtient $\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$ et $\overrightarrow{IK}\left(-1\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$. La troisième coordonnée de $\overrightarrow{IJ}$ est nulle, pas celle de $\overrightarrow{IK}$ : $\overrightarrow{IK}$ n'est pas un multiple de $\overrightarrow{IJ}$, qui n'est pas nul. Les deux vecteurs ne sont pas colinéaires : **$I$, $J$ et $K$ ne sont pas alignés**.

2.
   a. On a $\overrightarrow{IL}(-1\,;0\,;1)$. L'égalité $\overrightarrow{IL}=x\overrightarrow{IJ}+y\overrightarrow{IK}$ équivaut au système :

      $$\begin{cases} -\dfrac{1}{2}x-y=-1 \\ \dfrac{1}{2}x+\dfrac{1}{2}y=0 \\ \dfrac{1}{2}y=1 \end{cases}$$

      La troisième équation donne $y=2$, la deuxième donne $x=-2$. La première est vérifiée : $-\dfrac{1}{2}\times(-2)-2=-1$. Donc $\overrightarrow{IL}=-2\overrightarrow{IJ}+2\overrightarrow{IK}$ : **$L$ est dans le plan $(IJK)$**.
   b. On a $\overrightarrow{IM}\left(-\dfrac{1}{2}\,;-\dfrac{1}{2}\,;1\right)$. La troisième coordonnée donne $y=2$, la deuxième donne $\dfrac{1}{2}x+1=-\dfrac{1}{2}$, donc $x=-3$. La première est vérifiée : $\dfrac{3}{2}-2=-\dfrac{1}{2}$. Donc **$\overrightarrow{IM}=-3\overrightarrow{IJ}+2\overrightarrow{IK}$**.

      On a $\overrightarrow{IN}\left(0\,;-\dfrac{1}{2}\,;\dfrac{1}{2}\right)$. La troisième coordonnée donne $y=1$, la deuxième donne $\dfrac{1}{2}x+\dfrac{1}{2}=-\dfrac{1}{2}$, donc $x=-2$. La première est vérifiée : ~1-1=0~. Donc **$\overrightarrow{IN}=-2\overrightarrow{IJ}+\overrightarrow{IK}$**.

      **Les points $M$ et $N$ sont dans le plan $(IJK)$** : les six milieux sont coplanaires.

3.
   a. Les points $I$ et $J$ sont à la fois dans le plan $(IJK)$ et dans le plan $(ABC)$. Ces deux plans sont distincts, car $K$ n'est pas dans $(ABC)$ : ils se coupent suivant la droite $(IJ)$. Les points $I$ et $J$ sont sur deux côtés du carré $ABCD$, donc la partie de la droite $(IJ)$ située dans ce carré est le segment $[IJ]$. **Le plan coupe la face $ABCD$ suivant $[IJ]$.**
   b. Le même raisonnement vaut dans chaque face, car chacune contient exactement deux des six points :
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

4.
   a. Le milieu de $[IL]$ a pour coordonnées les moyennes de celles de $I\left(1\,;\dfrac{1}{2}\,;0\right)$ et de $L\left(0\,;\dfrac{1}{2}\,;1\right)$ : on trouve $\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$, c'est $O$. Le même calcul avec $J$ et $M$, puis avec $K$ et $N$, donne le même point. **$O$ est le milieu de $[IL]$, de $[JM]$ et de $[KN]$.**
   b. On a $\overrightarrow{BD}(-1\,;1\,;0)$ et $\overrightarrow{IJ}\left(-\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$, donc **$\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{BD}$**. On a $\overrightarrow{EB}(1\,;0\,;-1)$ et $\overrightarrow{OI}\left(\dfrac{1}{2}\,;0\,;-\dfrac{1}{2}\right)$, donc **$\overrightarrow{OI}=\dfrac{1}{2}\overrightarrow{EB}$**.

      Les segments $[BD]$ et $[EB]$ sont des diagonales de carrés de côté $c$ : ils ont pour longueur $c\sqrt{2}$, d'après le théorème de Pythagore. Donc **$IJ=OI=\dfrac{c\sqrt{2}}{2}$**.
   c. Les six côtés de l'hexagone et les six segments qui joignent $O$ aux sommets ont tous pour longueur $\dfrac{c\sqrt{2}}{2}$. Les six triangles $OIJ$, $OJK$, $OKL$, $OLM$, $OMN$ et $ONI$ sont donc équilatéraux : leurs angles mesurent $60^\circ$.

      À chaque sommet de l'hexagone, deux de ces triangles se touchent : l'angle de l'hexagone est de $120^\circ$. Tous les côtés sont égaux et tous les angles aussi : **l'hexagone $IJKLMN$ est régulier**.

5.
   a. Dans un triangle équilatéral de côté $s$, la hauteur mesure $\dfrac{s\sqrt{3}}{2}$, donc l'aire est $\dfrac{\sqrt{3}}{4}s^2$. Ici, $s=\dfrac{c\sqrt{2}}{2}$ et $s^2=\dfrac{c^2}{2}$. L'hexagone est formé de six triangles :

      $$6\times\dfrac{\sqrt{3}}{4}\times\dfrac{c^2}{2}=\dfrac{3\sqrt{3}}{4}c^2$$

      **L'aire de l'hexagone est $\dfrac{3\sqrt{3}}{4}c^2$, soit environ $1.30\,c^2$ : elle est plus grande que l'aire $c^2$ d'une face.**
   b. Pour $c=4$ cm, $\dfrac{3\sqrt{3}}{4}\times16=12\sqrt{3}$. **L'aire est $12\sqrt{3}$ cm², soit environ $20.8$ cm².**

6. **Non.** Chaque côté de la section est dans une face du cube. Un plan qui ne contient pas une face la coupe suivant un segment au plus : la section a donc au plus un côté par face. Or un cube n'a que six faces : la section a au plus six côtés. Si le plan contient une face, la section est cette face, un carré. L'hexagone est donc le polygone qui a le plus de côtés.

Un dé à jouer est un cube : ses faces sont des carrés superposables, et trois faces se rejoignent à chaque sommet. Quels autres solides sont aussi réguliers ? Il existe une infinité de polygones réguliers, mais on va démontrer que ces solides ne sont que cinq.

**Définitions.** Un **polygone régulier** est un polygone convexe dont tous les côtés ont la même longueur et tous les angles la même mesure. Un **polyèdre** est un solide limité par des polygones, ses faces. Il est **convexe** quand il est tout entier du même côté du plan de chacune de ses faces.

Un **polyèdre régulier** est un polyèdre convexe dont toutes les faces sont des polygones réguliers superposables à $p$ côtés, avec le même nombre $q$ de faces autour de chaque sommet. On a $p\geqslant3$ et $q\geqslant3$. Pour le cube, $p=4$ et $q=3$.

**Deux résultats admis**, vrais pour tout polyèdre convexe. Autour de chaque sommet, la somme des angles des faces est strictement inférieure à $360^\circ$. (Avec une somme de $360^\circ$, les faces posées autour du sommet seraient à plat.) De plus, si $S$ est le nombre de sommets, $E$ le nombre d'arêtes et $F$ le nombre de faces, on a la **formule d'Euler** :

$$S-E+F=2$$

Pour le cube : $8-12+6=2$.

1. **Cinq couples.** Exprimer en fonction de $p$ l'angle d'un polygone régulier à $p$ côtés. Démontrer alors que :

   $$(p-2)(q-2)<4$$

   Déterminer tous les couples $(p\,;q)$ possibles.
2. **Cinq solides.** En comptant de deux façons les côtés des faces, puis les extrémités des arêtes, exprimer $F$ et $S$ en fonction de $E$, $p$ et $q$. En déduire, pour chaque couple, les nombres $S$, $E$ et $F$. Présenter les résultats dans un tableau. Nommer les solides : le tétraèdre a $4$ faces, le cube $6$, l'octaèdre $8$, le dodécaèdre $12$ et l'icosaèdre $20$.
3. **L'icosaèdre existe.** On a montré qu'il y a au plus cinq possibilités ; il reste à construire les solides. On étudie ici l'icosaèdre, dont les faces sont des triangles équilatéraux. L'espace est muni d'un repère orthonormé d'origine $O$. Soit $\phi=\dfrac{1+\sqrt{5}}{2}$ : c'est le **nombre d'or**. Les sommets sont les douze points de coordonnées $(0\,;\pm1\,;\pm\phi)$, $(\pm1\,;\pm\phi\,;0)$ et $(\pm\phi\,;0\,;\pm1)$. On note :

   $$\begin{align*} & A(0\,;1\,;\phi)\,,\ B(0\,;-1\,;\phi)\,,\ C(\phi\,;0\,;1)\,, \\ & D(1\,;\phi\,;0)\,,\ G(-1\,;\phi\,;0)\,,\ H(-\phi\,;0\,;1) \end{align*}$$

   ```figure
   fenetre: -2.907 ; 2.907 ; -2.65 ; 2.75
   taille: moyenne
   description: Un icosaèdre régulier vu en perspective : douze sommets et des faces en forme de triangles équilatéraux. Les sommets B, C, D, G et H, reliés dans cet ordre, entourent le sommet A. Les arêtes cachées sont en tirets.
   ---
   segment(point(0.919, -2.25, visible=faux), point(-0.919, -1.196, visible=faux), couleur="gris", trait="tirets")
   segment(point(0.919, -2.25, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, 2.25, visible=faux), point(-0.568, 1.38, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(-2.407, 0.326, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(-0.568, 1.38, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(-1.487, -1.918, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.919, -1.196, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(-2.407, 0.326, visible=faux), point(-0.568, 1.38, visible=faux), couleur="gris", trait="tirets")
   segment(point(2.407, -0.326, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.568, 1.38, visible=faux), point(1.487, 1.918, visible=faux), couleur="gris", trait="tirets")
   segment(point(-0.568, 1.38, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(1.487, 1.918, visible=faux), point(1.487, -0.212, visible=faux), couleur="gris", trait="tirets")
   segment(point(0.919, 1.196, visible=faux), point(-0.919, 2.25, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(0.568, -1.38, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(2.407, -0.326, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(-1.487, 0.212, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, 1.196, visible=faux), point(1.487, 1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, -2.25, visible=faux), point(0.568, -1.38, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, -2.25, visible=faux), point(2.407, -0.326, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.919, -2.25, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-0.919, 2.25, visible=faux), point(-2.407, 0.326, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0.568, -1.38, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.407, 0.326, visible=faux), point(-1.487, 0.212, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.407, 0.326, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-1.487, 0.212, visible=faux), point(-1.487, -1.918, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-0.919, 2.25, visible=faux), point(-1.487, 0.212, visible=faux), couleur="orange", epaisseur=3)
   segment(point(-0.919, 2.25, visible=faux), point(1.487, 1.918, visible=faux), couleur="orange", epaisseur=3)
   segment(point(0.568, -1.38, visible=faux), point(2.407, -0.326, visible=faux), couleur="orange", epaisseur=3)
   segment(point(0.568, -1.38, visible=faux), point(-1.487, 0.212, visible=faux), couleur="orange", epaisseur=3)
   segment(point(2.407, -0.326, visible=faux), point(1.487, 1.918, visible=faux), couleur="orange", epaisseur=3)
   A = point(0.919, 1.196, couleur="noir", etiquette="aucune")
   texte(0.867, 1.491, "A")
   B = point(-0.919, 2.25, couleur="noir", etiquette="aucune")
   texte(-0.992, 2.664, "B")
   C = point(-1.487, 0.212, couleur="noir", etiquette="aucune")
   texte(-1.659, 0.458, "C")
   D = point(0.568, -1.38, couleur="noir", etiquette="aucune")
   texte(0.85, -1.483, "D")
   G = point(2.407, -0.326, couleur="noir", etiquette="aucune")
   texte(2.801, -0.182, "G")
   H = point(1.487, 1.918, couleur="noir", etiquette="aucune")
   texte(1.868, 2.096, "H")
   ```

   Démontrer que cinq triangles équilatéraux superposables se rejoignent en $A$, et que les points $B$, $C$, $D$, $G$ et $H$ sont dans un même plan, de vecteur normal $\overrightarrow{OA}$. On pourra calculer $\phi^2$ en fonction de $\phi$. On admet que les douze points sont les sommets d'un polyèdre convexe et que les faces sont disposées de la même façon autour de chaque sommet.
4. **L'angle entre deux faces.** Deux faces ont une arête commune. D'un point de cette arête, on trace dans chaque face la demi-droite perpendiculaire à l'arête : l'angle de ces deux demi-droites est l'**angle entre les deux faces**. Calculer l'angle entre les faces $ABC$ et $ABH$ de l'icosaèdre, au centième de degré près. On pourra utiliser le milieu $I$ de $[AB]$.

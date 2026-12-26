Un dé à jouer est un cube : ses faces sont des carrés superposables, et trois faces se rejoignent à chaque sommet. Quels autres solides sont aussi réguliers ? Il existe une infinité de polygones réguliers, mais on va démontrer que ces solides ne sont que cinq.

**Définitions.** Un **polygone régulier** est un polygone convexe dont tous les côtés ont la même longueur et tous les angles la même mesure. Un **polyèdre** est un solide limité par des polygones, ses faces. Il est **convexe** quand il est tout entier du même côté du plan de chacune de ses faces.

Un **polyèdre régulier** est un polyèdre convexe dont toutes les faces sont des polygones réguliers superposables à $p$ côtés, avec le même nombre $q$ de faces autour de chaque sommet. On a $p\geqslant3$ et $q\geqslant3$. Pour le cube, $p=4$ et $q=3$.

1. **L'angle d'une face.**
   a. En découpant un polygone convexe à $p$ côtés en triangles à partir d'un sommet, démontrer que la somme de ses angles est $180^\circ\times(p-2)$. En déduire l'angle d'un polygone régulier à $p$ côtés.
   b. Calculer cet angle pour $p$ égal à $3$, $4$, $5$, puis $6$.
2. **Autour d'un sommet.** On admet que, autour d'un sommet d'un polyèdre convexe, la somme des angles des faces est strictement inférieure à $360^\circ$. (Avec une somme de $360^\circ$, les faces posées autour du sommet seraient à plat.)
   a. Démontrer que $\dfrac{q(p-2)}{p}<2$.
   b. En déduire que $(p-2)(q-2)<4$.
   c. Déterminer tous les couples $(p\,;q)$ possibles.
3. **Compter les sommets, les arêtes et les faces.** On note $S$ le nombre de sommets, $E$ le nombre d'arêtes et $F$ le nombre de faces d'un polyèdre régulier. On admet la **formule d'Euler**, vraie pour tout polyèdre convexe :

   $$S-E+F=2$$

   a. Vérifier la formule d'Euler sur le cube.
   b. Démontrer que $pF=2E$ et que $qS=2E$.
   c. En déduire que $E=\dfrac{2pq}{4-(p-2)(q-2)}$.
   d. Calculer $E$, $S$ et $F$ pour chaque couple trouvé à la question 2) c). Présenter les résultats dans un tableau. Nommer les solides : le tétraèdre a $4$ faces, le cube $6$, l'octaèdre $8$, le dodécaèdre $12$ et l'icosaèdre $20$.
   e. Qu'obtient-on quand on échange $p$ et $q$ ?
4. **L'icosaèdre existe.** On a montré qu'il y a au plus cinq possibilités ; il reste à construire les solides. On étudie ici l'icosaèdre, dont les faces sont des triangles équilatéraux. L'espace est muni d'un repère orthonormé d'origine $O$. Soit $\phi=\dfrac{1+\sqrt{5}}{2}$ : c'est le **nombre d'or**. Les sommets sont les douze points de coordonnées $(0\,;\pm1\,;\pm\phi)$, $(\pm1\,;\pm\phi\,;0)$ et $(\pm\phi\,;0\,;\pm1)$. On note :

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

   a. Vérifier que $\phi^2=\phi+1$, puis que les douze points sont tous à la distance $\sqrt{\phi+2}$ de $O$.
   b. Démontrer que $AB=AC=AD=2$ et que $BC=CD=DG=2$. Comparer les coordonnées de $C$ et $H$, puis celles de $D$ et $G$. En déduire que $AG=AH=2$ et $GH=HB=2$.
   c. Calculer $\overrightarrow{OM}\cdot\overrightarrow{OA}$ quand $M$ est l'un des points $B$, $C$, $D$, $G$ et $H$. En déduire que ces cinq points sont dans un même plan, de vecteur normal $\overrightarrow{OA}$.
   d. Décrire les faces autour du sommet $A$. On admet que les douze points sont les sommets d'un polyèdre convexe et que les faces sont disposées de la même façon autour de chaque sommet. Conclure.
5. **L'angle entre deux faces.** Deux faces ont une arête commune. D'un point de cette arête, on trace dans chaque face la demi-droite perpendiculaire à l'arête : l'angle de ces deux demi-droites est l'**angle entre les deux faces**. On s'intéresse aux faces $ABC$ et $ABH$ de l'icosaèdre. Soit $I$ le milieu de $[AB]$.
   a. Justifier que l'angle entre ces deux faces est l'angle $CIH$.
   b. Démontrer que $\overrightarrow{IC}\cdot\overrightarrow{IH}=-\sqrt{5}$ puis que $IC^2=3$ et $IH^2=3$.
   c. En déduire l'angle entre les deux faces, au centième de degré près.
6. **Une condition à ne pas oublier.** On colle deux tétraèdres réguliers de même arête par une face. On admet que le solide obtenu est convexe. Combien a-t-il de faces, et de quelle forme ? Est-ce un polyèdre régulier ? Que montre cet exemple sur la définition ?

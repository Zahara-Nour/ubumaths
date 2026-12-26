Dans une molécule de méthane, un atome de carbone est entouré de quatre atomes d'hydrogène, placés aux sommets d'un **tétraèdre régulier** : une pyramide dont les quatre faces sont des triangles équilatéraux de même taille. L'atome de carbone est à la même distance des quatre sommets. Quel angle font deux liaisons entre le carbone et l'hydrogène ?

**Un outil nouveau : le produit scalaire dans l'espace.** Pour repérer un point de l'espace, on ajoute aux axes des ~x~ et des ~y~ un troisième axe, celui des ~z~, perpendiculaire aux deux autres : la troisième coordonnée est une hauteur. On prend la même unité sur les trois axes. Les coordonnées d'un vecteur se calculent comme dans le plan : $\overrightarrow{AB}$ a pour coordonnées $(x_B-x_A\,;y_B-y_A\,;z_B-z_A)$, et on ajoute deux vecteurs coordonnée par coordonnée.

Deux vecteurs $\vec{u}$ et $\vec{v}$ tracés à partir d'un même point sont toujours dans un même plan. Dans ce plan, on sait mesurer leur angle $\theta$, et l'égalité $\vec{u}\cdot\vec{v}=\|\vec{u}\|\times\|\vec{v}\|\times\cos\theta$ garde son sens. On admet que les règles de calcul du plan restent vraies (ordre des facteurs, développement) et que, pour $\vec{u}(x\,;y\,;z)$ et $\vec{v}(x'\,;y'\,;z')$ :

$$\begin{align*} \vec{u}\cdot\vec{v} &= xx'+yy'+zz' \\ \|\vec{u}\| &= \sqrt{x^2+y^2+z^2} \end{align*}$$

1. Pour s'entraîner : soit $\vec{u}(1\,;2\,;2)$ et $\vec{v}(2\,;1\,;-2)$.
   a. Calculer $\|\vec{u}\|$ et $\|\vec{v}\|$.
   b. Calculer $\vec{u}\cdot\vec{v}$. Que peut-on dire des deux vecteurs ?
2. Un échauffement dans le plan. Soit $\vec{e}$, $\vec{f}$ et $\vec{g}$ trois vecteurs du plan, de norme ~1~, tels que $\vec{e}+\vec{f}+\vec{g}=\vec{0}$ et qui font deux à deux le même angle $\alpha$, compris entre $0^\circ$ et $180^\circ$.
   a. Exprimer $\vec{e}\cdot\vec{e}$, $\vec{e}\cdot\vec{f}$ et $\vec{e}\cdot\vec{g}$ en fonction de $\alpha$ ou par un nombre.
   b. Développer $\vec{e}\cdot(\vec{e}+\vec{f}+\vec{g})$. En déduire $\cos\alpha$, puis $\alpha$.
3. La molécule dans un cube. On place l'atome de carbone à l'origine $O$ du repère et les quatre atomes d'hydrogène en quatre sommets d'un cube de centre $O$ et d'arête ~2~ : $A(1\,;1\,;1)$, $B(1\,;-1\,;-1)$, $C(-1\,;1\,;-1)$ et $D(-1\,;-1\,;1)$.

   ```figure
   fenetre: -2.2 ; 2.2 ; -1.7 ; 1.7
   taille: moyenne
   description: Un cube en perspective, en gris. Quatre de ses sommets, A, B, C et D, sont reliés deux à deux par des segments bleus et forment un tétraèdre. Le point O, au centre du cube, est relié à A, B, C et D par quatre segments orange.
   ---
   O = point(0, 0, couleur="noir", etiquette="bas")
   A = point(0.4, 0.75, couleur="noir", etiquette="droite")
   B = point(-1.6, -1.25, couleur="noir", etiquette="bas-gauche")
   C = point(1.6, -0.75, couleur="noir", etiquette="droite")
   D = point(-0.4, 1.25, couleur="noir", etiquette="haut")
   P = point(0.4, -1.25, visible=faux)
   Q = point(-1.6, 0.75, visible=faux)
   R = point(1.6, 1.25, visible=faux)
   S = point(-0.4, -0.75, visible=faux)
   segment(S, B, couleur="gris", trait="tirets")
   segment(S, C, couleur="gris", trait="tirets")
   segment(S, D, couleur="gris", trait="tirets")
   segment(A, P, couleur="gris")
   segment(A, Q, couleur="gris")
   segment(A, R, couleur="gris")
   segment(B, P, couleur="gris")
   segment(B, Q, couleur="gris")
   segment(C, P, couleur="gris")
   segment(C, R, couleur="gris")
   segment(D, Q, couleur="gris")
   segment(D, R, couleur="gris")
   segment(A, B, couleur="bleu")
   segment(A, C, couleur="bleu")
   segment(A, D, couleur="bleu")
   segment(B, C, couleur="bleu")
   segment(B, D, couleur="bleu")
   segment(C, D, couleur="bleu")
   segment(O, A, couleur="orange", epaisseur=3)
   segment(O, B, couleur="orange", epaisseur=3)
   segment(O, C, couleur="orange", epaisseur=3)
   segment(O, D, couleur="orange", epaisseur=3)
   ```

   a. Calculer les coordonnées de $\overrightarrow{AB}$, puis la distance $AB$. Chaque arête du tétraèdre $ABCD$ est la diagonale d'une face du cube : en déduire que ce tétraèdre est régulier.
   b. Calculer $OA$, $OB$, $OC$ et $OD$.
   c. Calculer $\overrightarrow{OA}\cdot\overrightarrow{OB}$. En déduire $\cos\widehat{AOB}$, puis l'angle $\widehat{AOB}$ au dixième de degré près.
   d. Vérifier que les cinq autres angles entre deux liaisons ont la même mesure.
4. Le même angle, presque sans coordonnées.
   a. Vérifier que $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD}=\vec{0}$.
   b. On note $\theta$ l'angle entre deux liaisons quelconques et ~r~ la longueur commune des quatre liaisons. En calculant $\overrightarrow{OA}\cdot(\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD})$ de deux façons, démontrer que $1+3\cos\theta=0$. Comparer avec la question 2) b).
5. Deux conséquences.
   a. Dans le méthane, une liaison mesure environ ~109~ pm (un picomètre, noté pm, vaut $10^{-12}$ m). Avec la formule d'Al-Kashi dans le triangle $AOB$, calculer la distance entre deux atomes d'hydrogène, au picomètre près.

      Source : NIST, Computational Chemistry Comparison and Benchmark Database ; valeur arrondie.

   b. Les arêtes $[AB]$ et $[CD]$ du tétraèdre n'ont aucun point commun. Démontrer que les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{CD}$ sont pourtant orthogonaux.

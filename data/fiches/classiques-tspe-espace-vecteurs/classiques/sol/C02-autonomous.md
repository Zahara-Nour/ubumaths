Chaque milieu donne une égalité de vecteurs. On compare ensuite ces vecteurs aux deux diagonales $\overrightarrow{AC}$ et $\overrightarrow{BD}$.

1. Dans les triangles $ABC$ et $ACD$, on utilise les milieux :

   $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ}=\dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC}=\dfrac{1}{2}\overrightarrow{AC} \\ \overrightarrow{LK} &= \overrightarrow{LD}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

   Donc $\overrightarrow{IJ}=\overrightarrow{LK}$ : $IJKL$ est un parallélogramme. De même, dans le triangle $ABD$, $\overrightarrow{IL}=\dfrac{1}{2}\overrightarrow{BD}$.

   Si $\overrightarrow{IJ}$ et $\overrightarrow{IL}$ étaient colinéaires, $\overrightarrow{AC}$ et $\overrightarrow{BD}$ le seraient aussi. Les droites $(AC)$ et $(BD)$ seraient parallèles, donc $A$, $B$, $C$ et $D$ seraient coplanaires : c'est faux. **$IJKL$ est un parallélogramme non aplati.** Ses sommets sont dans un même plan, alors que $A$, $B$, $C$ et $D$ n'y sont pas.

   ```figure
   fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
   taille: moyenne
   description: La même figure, où le parallélogramme IJKL est tracé en orange : [IJ] et [LK] sont parallèles à [AC], [JK] et [IL] sont parallèles à [BD].
   ---
   polygone(point(2.2, 1.95, visible=faux), point(0.85, -0.55, visible=faux), point(3.85, -0.7, visible=faux), point(5.2, 1.8, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.18)
   segment(point(4.4, 3.9, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0, 0, visible=faux), point(1.7, -1.1, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(1.7, -1.1, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(4.4, 3.9, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(4.4, 3.9, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(6, -0.3, visible=faux), couleur="gris", trait="tirets")
   segment(point(2.2, 1.95, visible=faux), point(0.85, -0.55, visible=faux), couleur="orange", epaisseur=3)
   segment(point(0.85, -0.55, visible=faux), point(3.85, -0.7, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
   segment(point(3.85, -0.7, visible=faux), point(5.2, 1.8, visible=faux), couleur="orange", epaisseur=3)
   segment(point(5.2, 1.8, visible=faux), point(2.2, 1.95, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
   A = point(4.4, 3.9, couleur="noir", etiquette="haut-droite")
   B = point(0, 0, couleur="noir", etiquette="haut-gauche")
   C = point(1.7, -1.1, couleur="noir", etiquette="bas-gauche")
   D = point(6, -0.3, couleur="noir", etiquette="bas-droite")
   I = point(2.2, 1.95, couleur="noir", etiquette="haut-gauche")
   J = point(0.85, -0.55, couleur="noir", etiquette="bas-gauche")
   K = point(3.85, -0.7, couleur="noir", etiquette="bas-droite")
   L = point(5.2, 1.8, couleur="noir", etiquette="haut-droite")
   ```

2. Les vecteurs $\overrightarrow{AC}=2\overrightarrow{IJ}$ et $\overrightarrow{BD}=2\overrightarrow{IL}$ sont dans la direction du plan $(IJK)$, qui contient aussi $L$. **Ce plan est donc parallèle aux droites $(AC)$ et $(BD)$.**

   Supposons que l'un des points $A$, $B$, $C$ et $D$ soit dans ce plan, par exemple $A$. La droite $(AI)$ est alors dans le plan, donc $B$ aussi. De même, $C$ est sur $(BJ)$, puis $D$ est sur $(CK)$ : les quatre points seraient dans le plan. C'est faux, car ils ne sont pas coplanaires. En partant de $B$, $C$ ou $D$, on fait le tour de la même façon. **Le plan $(IJK)$ ne contient aucun des quatre points** : il est strictement parallèle aux deux droites.

3. Dans les triangles $ABC$ et $BCD$ :

   $$\begin{align*} \overrightarrow{IM} &= \overrightarrow{IA}+\overrightarrow{AM}=\dfrac{1}{2}\overrightarrow{BA}+\dfrac{1}{2}\overrightarrow{AC}=\dfrac{1}{2}\overrightarrow{BC} \\ \overrightarrow{NK} &= \overrightarrow{ND}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{BD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{BC} \end{align*}$$

   Donc $\overrightarrow{IM}=\overrightarrow{NK}$ : $IMKN$ est un parallélogramme, et ses diagonales $[IK]$ et $[MN]$ ont le même milieu. Or $[IK]$ et $[JL]$ sont les diagonales du parallélogramme $IJKL$ : elles ont aussi le même milieu. **Les trois segments ont le même milieu $O$.**

   ```figure
   fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
   taille: moyenne
   description: Le tétraèdre ABCD, en gris, avec les milieux de ses six arêtes. Les segments [IK], [JL] et [MN], en tirets orange, se coupent au même point O, à l'intérieur du solide.
   ---
   segment(point(4.4, 3.9, visible=faux), point(0, 0, visible=faux), couleur="gris")
   segment(point(4.4, 3.9, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
   segment(point(4.4, 3.9, visible=faux), point(6, -0.3, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(6, -0.3, visible=faux), couleur="gris", trait="tirets")
   segment(point(1.7, -1.1, visible=faux), point(6, -0.3, visible=faux), couleur="gris")
   segment(point(2.2, 1.95, visible=faux), point(3.85, -0.7, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(0.85, -0.55, visible=faux), point(5.2, 1.8, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(3.05, 1.4, visible=faux), point(3, -0.15, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   A = point(4.4, 3.9, couleur="noir", etiquette="haut-droite")
   B = point(0, 0, couleur="noir", etiquette="haut-gauche")
   C = point(1.7, -1.1, couleur="noir", etiquette="bas-gauche")
   D = point(6, -0.3, couleur="noir", etiquette="bas-droite")
   I = point(2.2, 1.95, couleur="noir", etiquette="haut-gauche")
   J = point(0.85, -0.55, couleur="noir", etiquette="bas-gauche")
   K = point(3.85, -0.7, couleur="noir", etiquette="bas-droite")
   L = point(5.2, 1.8, couleur="noir", etiquette="haut-droite")
   M = point(3.05, 1.4, couleur="noir", etiquette="haut-gauche")
   N = point(3, -0.15, couleur="noir", etiquette="bas")
   O = point(3.025, 0.625, couleur="noir", etiquette="droite")
   ```

4.
   a. Les triangles $ACD$ et $BCD$ sont équilatéraux, de côté $a$. Leurs médianes $[AK]$ et $[BK]$ sont aussi des hauteurs. D'après le théorème de Pythagore, $AK^2=BK^2=a^2-\dfrac{a^2}{4}=\dfrac{3a^2}{4}$.

      Le triangle $ABK$ est isocèle en $K$ et $I$ est le milieu de $[AB]$ : le triangle $AIK$ est rectangle en $I$. Donc :

      $$IK^2=AK^2-AI^2=\dfrac{3a^2}{4}-\dfrac{a^2}{4}=\dfrac{a^2}{2}$$

      Le même raisonnement dans le triangle $BCL$, isocèle en $L$, donne $JL^2=\dfrac{a^2}{2}$. **$IK=JL=\dfrac{a\sqrt{2}}{2}$.**
   b. Les côtés de $IJKL$ mesurent $\dfrac{1}{2}AC$ ou $\dfrac{1}{2}BD$, donc $\dfrac{a}{2}$ : c'est un losange. Ses diagonales $[IK]$ et $[JL]$ ont la même longueur : c'est un rectangle. **La section est un carré de côté $\dfrac{a}{2}$.**

      Son aire est $\dfrac{a^2}{4}$. **Pour $a=6$ cm, elle vaut $9$ cm².** La tranche est carrée, alors que toutes les faces du tétraèdre sont des triangles.

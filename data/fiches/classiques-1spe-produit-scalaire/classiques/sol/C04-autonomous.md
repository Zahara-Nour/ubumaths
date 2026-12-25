On part toujours du point ~O~ : comme ~OA=OB=OC=R~, les produits scalaires se simplifient.

1. **Le point ~G~.** On note $G(x\,;y)$. L'égalité $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$ donne ~3-3x=0~ pour les abscisses et ~6-3y=0~ pour les ordonnées. Donc **$G(1\,;2)$**.

   **Le point ~H~.** La droite $(BC)$ est l'axe des abscisses, donc la hauteur issue de $A(0\,;6)$ est l'axe des ordonnées : $H(0\,;t)$. Alors $\overrightarrow{BH}\begin{pmatrix}3\\t\end{pmatrix}$ et $\overrightarrow{AC}\begin{pmatrix}6\\-6\end{pmatrix}$ sont orthogonaux : ~18-6t=0~, donc ~t=3~ et **$H(0\,;3)$**.

   **Le point ~O~.** Il est sur la médiatrice de $[BC]$, donc son abscisse est $\dfrac{-3+6}{2}=\dfrac{3}{2}$. On note ~z~ son ordonnée. L'égalité ~OA^2=OB^2~ s'écrit :

   $$\begin{align*} \dfrac{9}{4}+(6-z)^2 &= \dfrac{81}{4}+z^2 \\ 36-12z &= 18 \end{align*}$$

   Donc $z=\dfrac{3}{2}$ et **$O\left(\dfrac{3}{2}\,;\dfrac{3}{2}\right)$**.

   Enfin $\overrightarrow{OG}\begin{pmatrix}-1/2\\1/2\end{pmatrix}$ et $\overrightarrow{OH}\begin{pmatrix}-3/2\\3/2\end{pmatrix}$, donc **$\overrightarrow{OH}=3\overrightarrow{OG}$**.

   ```figure
   fenetre: -4.2 ; 7.2 ; -4 ; 7.2
   taille: grande
   description: Le triangle ABC, son cercle circonscrit de centre O et ses trois hauteurs, qui se coupent en H. Une droite passe par O, G et H.
   ---
   A = point(0, 6, etiquette="haut-gauche")
   B = point(-3, 0, etiquette="gauche")
   C = point(6, 0, etiquette="droite")
   O = point(1.5, 1.5, etiquette="bas-gauche")
   G = point(1, 2, etiquette="bas-gauche")
   H = point(0, 3, etiquette="aucune")
   texte(0.75, 3.12, "H")
   cercle(O, passant=A, couleur="gris")
   polygone(A, B, C, couleur="bleu", epaisseur=2)
   segment(A, point(0, 0, visible=faux), couleur="gris", trait="tirets")
   segment(B, point(1.5, 4.5, visible=faux), couleur="gris", trait="tirets")
   segment(C, point(-1.2, 3.6, visible=faux), couleur="gris", trait="tirets")
   droite(O, H, couleur="orange", epaisseur=2)
   ```

2. D'après la relation de Chasles, $\overrightarrow{AH}=\overrightarrow{OH}-\overrightarrow{OA}=\overrightarrow{OB}+\overrightarrow{OC}$ et $\overrightarrow{BC}=\overrightarrow{OC}-\overrightarrow{OB}$. Donc :

   $$\begin{align*} \overrightarrow{AH}\cdot\overrightarrow{BC} &= \left(\overrightarrow{OC}+\overrightarrow{OB}\right)\cdot\left(\overrightarrow{OC}-\overrightarrow{OB}\right) \\ &= OC^2-OB^2 \\ &= R^2-R^2=0 \end{align*}$$

   Si $H\neq A$, la droite $(AH)$ est perpendiculaire à $(BC)$ : c'est la hauteur issue de ~A~. Si ~H=A~, le point ~H~ est aussi sur cette hauteur. Les points ~A~, ~B~ et ~C~ jouent le même rôle dans la définition de ~H~, donc ~H~ est aussi sur les hauteurs issues de ~B~ et de ~C~. **Les trois hauteurs se coupent en ~H~, qui est donc l'orthocentre.**

3. On écrit $\overrightarrow{OA}=\overrightarrow{OG}+\overrightarrow{GA}$, et de même pour ~B~ et ~C~. En ajoutant :

   $$\begin{align*} \overrightarrow{OH} &= 3\overrightarrow{OG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{OG} \end{align*}$$

   Les vecteurs $\overrightarrow{OH}$ et $\overrightarrow{OG}$ sont colinéaires : **les points ~O~, ~G~ et ~H~ sont alignés**.

   Si les trois points sont confondus, alors $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}=\vec{0}$, donc $\overrightarrow{OA}+\overrightarrow{OB}=-\overrightarrow{OC}$. Le carré de la norme de chaque membre donne $2R^2+2\,\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2$, soit $\overrightarrow{OA}\cdot\overrightarrow{OB}=-\dfrac{R^2}{2}$. Alors :

   $$\begin{align*} AB^2 &= OB^2+OA^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB} \\ &= 2R^2+R^2 \\ &= 3R^2 \end{align*}$$

   Le même calcul donne ~BC^2=CA^2=3R^2~ : le triangle est équilatéral. Réciproquement, dans un triangle équilatéral, les médiatrices sont aussi les médianes, donc ~O=G~, et $\overrightarrow{OH}=3\overrightarrow{OG}=\vec{0}$ donne ~H=O~. **Les trois points sont confondus pour les triangles équilatéraux, et seulement pour eux.**

4. Comme $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$, on a $c^2=2R^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB}$, donc $2\,\overrightarrow{OA}\cdot\overrightarrow{OB}=2R^2-c^2$. De même, $2\,\overrightarrow{OB}\cdot\overrightarrow{OC}=2R^2-a^2$ et $2\,\overrightarrow{OC}\cdot\overrightarrow{OA}=2R^2-b^2$. On développe le carré de la norme de $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$ :

   $$\begin{align*} OH^2 &= OA^2+OB^2+OC^2 \\ &\ \ \ +2\,\overrightarrow{OA}\cdot\overrightarrow{OB}+2\,\overrightarrow{OB}\cdot\overrightarrow{OC} \\ &\ \ \ +2\,\overrightarrow{OC}\cdot\overrightarrow{OA} \\ &= 3R^2+6R^2-c^2-a^2-b^2 \end{align*}$$

   Donc **~OH^2=9R^2-(a^2+b^2+c^2)~**.

   Dans l'exemple, ~a^2=81~, ~b^2=72~, ~c^2=45~ et $R^2=OA^2=\dfrac{9}{4}+\dfrac{81}{4}=\dfrac{45}{2}$ :

   $$9R^2-(a^2+b^2+c^2)=202.5-198=4.5$$

   D'autre part, $OH^2=\left(-\dfrac{3}{2}\right)^2+\left(\dfrac{3}{2}\right)^2=\dfrac{9}{2}=4.5$. **La formule est vérifiée.**

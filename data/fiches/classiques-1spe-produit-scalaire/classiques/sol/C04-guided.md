On part toujours du point ~O~ : comme ~OA=OB=OC=R~, les produits scalaires se simplifient.

1.
   a. On note $G(x\,;y)$. L'égalité $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$ donne, pour les abscisses, ~(0-x)+(-3-x)+(6-x)=0~, soit ~3x=3~ ; pour les ordonnées, ~(6-y)+(0-y)+(0-y)=0~, soit ~3y=6~. Donc **$G(1\,;2)$**.
   b. On a $\overrightarrow{BH}\begin{pmatrix}3\\3\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}6\\-6\end{pmatrix}$, $\overrightarrow{CH}\begin{pmatrix}-6\\3\end{pmatrix}$ et $\overrightarrow{AB}\begin{pmatrix}-3\\-6\end{pmatrix}$. Donc :

      $$\begin{align*} \overrightarrow{BH}\cdot\overrightarrow{AC} &= 3\times6+3\times(-6)=0 \\ \overrightarrow{CH}\cdot\overrightarrow{AB} &= (-6)\times(-3)+3\times(-6)=0 \end{align*}$$

      Les droites $(BH)$ et $(AC)$ sont perpendiculaires, ainsi que $(CH)$ et $(AB)$ : ~H~ est sur la hauteur issue de ~B~ et sur la hauteur issue de ~C~. **~H~ est l'orthocentre du triangle.**

   c. On calcule les carrés des distances :

      $$\begin{align*} OA^2 &= \left(-\dfrac{3}{2}\right)^2+\left(\dfrac{9}{2}\right)^2=\dfrac{45}{2} \\ OB^2 &= \left(-\dfrac{9}{2}\right)^2+\left(-\dfrac{3}{2}\right)^2=\dfrac{45}{2} \\ OC^2 &= \left(\dfrac{9}{2}\right)^2+\left(-\dfrac{3}{2}\right)^2=\dfrac{45}{2} \end{align*}$$

      Donc ~OA=OB=OC~ : **~O~ est le centre du cercle circonscrit au triangle.**

   d. $\overrightarrow{OG}\begin{pmatrix}-1/2\\1/2\end{pmatrix}$ et $\overrightarrow{OH}\begin{pmatrix}-3/2\\3/2\end{pmatrix}$, donc **$\overrightarrow{OH}=3\overrightarrow{OG}$**. Les trois points sont sur une même droite, en orange sur la figure.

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

2.
   a. D'après la relation de Chasles, $\overrightarrow{AH}=\overrightarrow{OH}-\overrightarrow{OA}$, donc **$\overrightarrow{AH}=\overrightarrow{OB}+\overrightarrow{OC}$**.
   b. $\overrightarrow{BC}=\overrightarrow{OC}-\overrightarrow{OB}$. On développe :

      $$\begin{align*} \overrightarrow{AH}\cdot\overrightarrow{BC} &= \left(\overrightarrow{OC}+\overrightarrow{OB}\right)\cdot\left(\overrightarrow{OC}-\overrightarrow{OB}\right) \\ &= OC^2-OB^2 \\ &= R^2-R^2=0 \end{align*}$$

   c. Si $H\neq A$, la droite $(AH)$ passe par ~A~ et elle est perpendiculaire à $(BC)$ : c'est la hauteur issue de ~A~. Si ~H=A~, le point ~H~ est aussi sur cette hauteur, puisqu'elle passe par ~A~. Dans tous les cas, **~H~ est sur la hauteur issue de ~A~**.
   d. Les points ~A~, ~B~ et ~C~ jouent le même rôle dans la définition de ~H~. Le même calcul donne $\overrightarrow{BH}\cdot\overrightarrow{CA}=0$ et $\overrightarrow{CH}\cdot\overrightarrow{AB}=0$ : ~H~ est aussi sur les hauteurs issues de ~B~ et de ~C~. **Les trois hauteurs se coupent en ~H~, qui est donc l'orthocentre.**

3.
   a. On écrit $\overrightarrow{OA}=\overrightarrow{OG}+\overrightarrow{GA}$, et de même pour ~B~ et ~C~. En ajoutant :

      $$\begin{align*} &\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC} \\ &= 3\overrightarrow{OG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{OG} \end{align*}$$

   b. Donc $\overrightarrow{OH}=3\overrightarrow{OG}$ : les vecteurs $\overrightarrow{OH}$ et $\overrightarrow{OG}$ sont colinéaires et **les points ~O~, ~G~ et ~H~ sont alignés**. De plus $\overrightarrow{OG}=\dfrac{1}{3}\overrightarrow{OH}$ : **~G~ est au tiers du segment $[OH]$ à partir de ~O~**.

4.
   a. Comme $A'$ est le milieu de $[BC]$, $\overrightarrow{OB}+\overrightarrow{OC}=2\overrightarrow{OA'}$. D'après la question 2) a), **$\overrightarrow{AH}=2\overrightarrow{OA'}$**. Si le triangle est rectangle en ~A~, son cercle circonscrit a pour diamètre l'hypoténuse $[BC]$, donc $O=A'$. Alors $\overrightarrow{AH}=\vec{0}$, donc ~H=A~ : **~O~ est le milieu de l'hypoténuse et ~H~ est le sommet de l'angle droit**.
   b. Si ~O=G~, alors $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}=\vec{0}$, donc $\overrightarrow{OA}+\overrightarrow{OB}=-\overrightarrow{OC}$. On calcule le carré de la norme de chaque membre :

      $$\begin{align*} OA^2+2\,\overrightarrow{OA}\cdot\overrightarrow{OB}+OB^2 &= OC^2 \\ 2R^2+2\,\overrightarrow{OA}\cdot\overrightarrow{OB} &= R^2 \end{align*}$$

      Donc **$\overrightarrow{OA}\cdot\overrightarrow{OB}=-\dfrac{R^2}{2}$**.

   c. Comme $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$ :

      $$\begin{align*} AB^2 &= OB^2+OA^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB} \\ &= 2R^2+R^2 \\ &= 3R^2 \end{align*}$$

      Le même calcul donne ~BC^2=3R^2~ et ~CA^2=3R^2~. Les trois côtés sont égaux : **le triangle est équilatéral**.

   d. Si le triangle est équilatéral, chaque médiatrice est aussi une médiane. Les médiatrices se coupent en ~O~ et les médianes en ~G~, donc ~O=G~. Alors $\overrightarrow{OH}=3\overrightarrow{OG}=\vec{0}$ : **les trois points sont confondus**, et il n'y a pas de droite d'Euler.

5.
   a. $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$, donc $c^2=R^2+R^2-2\,\overrightarrow{OA}\cdot\overrightarrow{OB}$. On en tire **$\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2-\dfrac{c^2}{2}$**.
   b. De même, $\overrightarrow{OB}\cdot\overrightarrow{OC}=R^2-\dfrac{a^2}{2}$ et $\overrightarrow{OC}\cdot\overrightarrow{OA}=R^2-\dfrac{b^2}{2}$. On développe le carré de la norme de $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$ :

      $$\begin{align*} OH^2 &= OA^2+OB^2+OC^2 \\ &\ \ \ +2\,\overrightarrow{OA}\cdot\overrightarrow{OB}+2\,\overrightarrow{OB}\cdot\overrightarrow{OC} \\ &\ \ \ +2\,\overrightarrow{OC}\cdot\overrightarrow{OA} \\ &= 3R^2+6R^2-c^2-a^2-b^2 \end{align*}$$

      Donc **~OH^2=9R^2-(a^2+b^2+c^2)~**.

   c. ~a^2=9^2=81~, ~b^2=6^2+6^2=72~ et ~c^2=3^2+6^2=45~. Leur somme est ~198~. De plus $R^2=\dfrac{45}{2}$, donc :

      $$9R^2-(a^2+b^2+c^2)=202.5-198=4.5$$

      D'autre part, $OH^2=\left(-\dfrac{3}{2}\right)^2+\left(\dfrac{3}{2}\right)^2=\dfrac{9}{2}=4.5$. **La formule est vérifiée.**

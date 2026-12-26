Trois villes veulent se relier par des routes droites qui partent toutes d'un même carrefour. Où placer ce carrefour pour construire le moins de route possible ? Au XVIIe siècle, Pierre de Fermat propose ce problème à Evangelista Torricelli : trouver le point dont la somme des distances aux trois sommets d'un triangle est la plus petite.

Source : V. Viviani, De maximis et minimis, 1659, qui publie la solution de Torricelli.

**Un outil nouveau.** Un vecteur **unitaire** est un vecteur de norme ~1~. Si $\vec{d}$ est un vecteur non nul, on obtient le vecteur unitaire $\vec{e}$ de même direction et de même sens en divisant $\vec{d}$ par sa norme : $\vec{e}=\dfrac{1}{\|\vec{d}\|}\,\vec{d}$. Un vecteur unitaire sert à minorer une longueur : pour tout vecteur $\vec{d}$ et tout vecteur unitaire $\vec{e}$,

$$\vec{d}\cdot\vec{e}\leq\|\vec{d}\|$$

1. Les outils.
   a. Pour s'entraîner : calculer les coordonnées du vecteur unitaire $\vec{e}$ de même direction et de même sens que le vecteur de coordonnées $(3\,;4)$. Vérifier l'inégalité pour ce vecteur $\vec{e}$ et le vecteur $\vec{d}(2\,;1)$.
   b. Démontrer l'inégalité dans le cas général, avec la formule du cosinus. Ne pas oublier le cas où $\vec{d}$ est le vecteur nul.
   c. Soit $\vec{u}$, $\vec{v}$ et $\vec{w}$ trois vecteurs unitaires qui font deux à deux un angle de $120^\circ$. Calculer $\vec{u}\cdot\vec{v}$, puis $\|\vec{u}+\vec{v}+\vec{w}\|^2$. Que vaut $\vec{u}+\vec{v}+\vec{w}$ ?
2. Le point de Fermat. On admet que, si les trois angles d'un triangle $ABC$ sont inférieurs à $120^\circ$, il existe un point $F$ à l'intérieur du triangle tel que les angles $\widehat{AFB}$, $\widehat{BFC}$ et $\widehat{CFA}$ mesurent $120^\circ$.

   ```figure
   fenetre: -4.2 ; 4.9 ; -3.2 ; 3.4
   taille: moyenne
   description: Un triangle ABC et un point F à l'intérieur, relié aux trois sommets. Les trois angles de sommet F sont marqués et mesurent 120°.
   ---
   F = point(0, 0, visible=faux)
   A = point(0, 2.6, couleur="noir", etiquette="haut")
   B = point(-3.118, -1.8, couleur="noir", etiquette="bas-gauche")
   C = point(3.811, -2.2, couleur="noir", etiquette="bas-droite")
   segment(A, B, couleur="noir")
   segment(B, C, couleur="noir")
   segment(C, A, couleur="noir")
   segment(F, A, couleur="bleu")
   segment(F, B, couleur="bleu")
   segment(F, C, couleur="bleu")
   angle(A, F, B, arcRadiusPx=12)
   angle(B, F, C, arcRadiusPx=12)
   angle(C, F, A, arcRadiusPx=12)
   texte(0.32, 0.55, "F", couleur="noir")
   texte(-1, 0.25, "120°", couleur="noir")
   texte(0, -0.75, "120°", couleur="noir")
   texte(1.1, 0.1, "120°", couleur="noir")
   ```

   On note $\vec{u}$, $\vec{v}$ et $\vec{w}$ les vecteurs unitaires de même direction et de même sens que $\overrightarrow{FA}$, $\overrightarrow{FB}$ et $\overrightarrow{FC}$. Soit $M$ un point quelconque du plan.
   a. Démontrer que $\overrightarrow{FA}\cdot\vec{u}=FA$.
   b. En écrivant $\overrightarrow{MA}=\overrightarrow{MF}+\overrightarrow{FA}$, démontrer que $MA\geq\overrightarrow{MF}\cdot\vec{u}+FA$.
   c. Écrire les inégalités semblables pour $MB$ et $MC$, puis démontrer que $MA+MB+MC\geq FA+FB+FC$. Conclure.
3. Un exemple. Dans un repère orthonormé d'unité ~1~ km, les trois villes sont $A(0\,;4)$, $B(-3\,;0)$ et $C(3\,;0)$. On considère le point $F(0\,;\sqrt{3})$.
   a. Calculer $\overrightarrow{FB}\cdot\overrightarrow{FC}$, $FB$ et $FC$. En déduire que $\widehat{BFC}=120^\circ$.
   b. Démontrer que $\widehat{AFB}=120^\circ$. On admet, par symétrie, que $\widehat{CFA}=120^\circ$.
   c. Calculer $FA+FB+FC$ : la valeur exacte, puis une valeur approchée au centième près.
   d. Comparer avec la longueur du réseau si le carrefour est dans la ville $A$, puis s'il est au centre de gravité $G\left(0\,;\dfrac{4}{3}\right)$ du triangle.
4. Quand un angle est trop grand. Soit $ABC$ un triangle dont l'angle $\widehat{BAC}$ mesure au moins $120^\circ$. On note $\vec{p}$ et $\vec{q}$ les vecteurs unitaires de même direction et de même sens que $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Soit $M$ un point quelconque du plan.
   a. Démontrer que $\|\vec{p}+\vec{q}\|^2=2+2\cos\widehat{BAC}$. En déduire que $\|\vec{p}+\vec{q}\|\leq1$.
   b. En écrivant $\overrightarrow{MB}=\overrightarrow{MA}+\overrightarrow{AB}$, démontrer que $MB\geq\overrightarrow{MA}\cdot\vec{p}+AB$. Écrire l'inégalité semblable pour $MC$.
   c. Un cosinus est toujours supérieur ou égal à ~-1~. En déduire que $\overrightarrow{MA}\cdot(\vec{p}+\vec{q})\geq-MA\times\|\vec{p}+\vec{q}\|$, puis que $\overrightarrow{MA}\cdot(\vec{p}+\vec{q})\geq-MA$.
   d. Démontrer que $MA+MB+MC\geq AB+AC$. Où faut-il placer le carrefour ?
   e. On remplace la ville $A$ de la question 3) par une ville $D(0\,;1)$. Calculer $\cos\widehat{BDC}$ et vérifier que l'angle $\widehat{BDC}$ dépasse $120^\circ$. Quelle est la longueur du réseau le plus court, au centième près ?

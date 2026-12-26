Au XVIIIe siècle, Leonhard Euler découvre que trois points remarquables d'un triangle sont toujours alignés : le centre ~O~ du cercle circonscrit, le centre de gravité ~G~ et l'orthocentre ~H~, point d'intersection des hauteurs.

Source : L. Euler, « Solutio facilis problematum quorundam geometricorum difficillimorum », 1767.

**Rappel** : le centre de gravité ~G~ d'un triangle ~ABC~, point d'intersection de ses médianes, vérifie $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$.

1. Un exemple. Dans un repère orthonormé, on donne $A(0\,;6)$, $B(-3\,;0)$ et $C(6\,;0)$.

   ```figure
   fenetre: -4.5 ; 7.5 ; -1.5 ; 7
   axes: non
   grille: oui
   taille: moyenne
   description: Dans un repère, le triangle de sommets A(0 ; 6), B(-3 ; 0) et C(6 ; 0).
   ---
   droite(point(0, 0, visible=faux), point(1, 0, visible=faux), couleur="noir", epaisseur=1)
   droite(point(0, 0, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=1)
   texte(1, -0.45, "1")
   texte(-0.35, 1, "1")
   A = point(0, 6, etiquette="haut-droite")
   B = point(-3, 0, etiquette="haut-gauche")
   C = point(6, 0, etiquette="haut-droite")
   polygone(A, B, C, couleur="bleu", epaisseur=2)
   ```

   a. À l'aide du rappel, calculer les coordonnées de ~G~.
   b. Soit $H(0\,;3)$. Montrer que $\overrightarrow{BH}\cdot\overrightarrow{AC}=0$ et $\overrightarrow{CH}\cdot\overrightarrow{AB}=0$. Que peut-on en déduire ?
   c. Soit $O\left(\dfrac{3}{2}\,;\dfrac{3}{2}\right)$. Calculer ~OA^2~, ~OB^2~ et ~OC^2~. Que peut-on en déduire ?
   d. Montrer que $\overrightarrow{OH}=3\overrightarrow{OG}$.
2. Le cas général. Soit ~ABC~ un triangle quelconque, ~O~ le centre de son cercle circonscrit et ~R~ le rayon de ce cercle. On définit le point ~H~ par $\overrightarrow{OH}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$.
   a. Montrer que $\overrightarrow{AH}=\overrightarrow{OB}+\overrightarrow{OC}$.
   b. Exprimer $\overrightarrow{BC}$ en fonction de $\overrightarrow{OB}$ et $\overrightarrow{OC}$, puis montrer que $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$.
   c. En déduire que ~H~ est sur la hauteur issue de ~A~.
   d. Montrer que les trois hauteurs du triangle se coupent en ~H~.
3. La droite d'Euler.
   a. À l'aide du rappel, montrer que $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}=3\overrightarrow{OG}$.
   b. En déduire que ~O~, ~G~ et ~H~ sont alignés. Où se trouve ~G~ sur le segment $[OH]$ ?
4. Des triangles particuliers. Soit $A'$ le milieu de $[BC]$.
   a. Montrer que $\overrightarrow{AH}=2\overrightarrow{OA'}$. Où sont les points ~O~ et ~H~ si le triangle est rectangle en ~A~ ?
   b. On suppose que ~O=G~. Montrer que $\overrightarrow{OA}+\overrightarrow{OB}=-\overrightarrow{OC}$, puis que $\overrightarrow{OA}\cdot\overrightarrow{OB}=-\dfrac{R^2}{2}$.
   c. En déduire que ~AB^2=3R^2~, puis que le triangle est équilatéral.
   d. Réciproquement, que peut-on dire de ~O~, ~G~ et ~H~ si le triangle est équilatéral ?
5. La distance ~OH~. On note ~a=BC~, ~b=CA~ et ~c=AB~.
   a. Montrer que $\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2-\dfrac{c^2}{2}$.
   b. En déduire la formule d'Euler : ~OH^2=9R^2-(a^2+b^2+c^2)~.
   c. Vérifier cette formule avec le triangle de la question 1).

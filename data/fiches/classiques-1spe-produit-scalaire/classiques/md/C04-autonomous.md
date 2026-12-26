Au XVIIIe siècle, Leonhard Euler découvre que trois points remarquables d'un triangle sont toujours alignés : le centre ~O~ du cercle circonscrit, le centre de gravité ~G~ et l'orthocentre ~H~, point d'intersection des hauteurs.

Source : L. Euler, « Solutio facilis problematum quorundam geometricorum difficillimorum », 1767.

**Rappel** : le centre de gravité ~G~ d'un triangle ~ABC~, point d'intersection de ses médianes, vérifie $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$.

1. Dans un repère orthonormé, on donne $A(0\,;6)$, $B(-3\,;0)$ et $C(6\,;0)$. Déterminer les coordonnées de ~G~, de ~H~ et de ~O~, puis montrer que $\overrightarrow{OH}=3\overrightarrow{OG}$.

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

2. Soit maintenant ~ABC~ un triangle quelconque et ~O~ le centre de son cercle circonscrit, de rayon ~R~. On définit le point ~H~ par $\overrightarrow{OH}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$. Exprimer $\overrightarrow{AH}$ et $\overrightarrow{BC}$ en fonction de $\overrightarrow{OB}$ et $\overrightarrow{OC}$, puis démontrer que les trois hauteurs du triangle se coupent en ~H~.
3. Démontrer que ~O~, ~G~ et ~H~ sont alignés. Pour quels triangles ces trois points sont-ils confondus ?
4. On note ~a=BC~, ~b=CA~ et ~c=AB~. Démontrer la formule d'Euler, ~OH^2=9R^2-(a^2+b^2+c^2)~, puis la vérifier avec le triangle de la question 1).

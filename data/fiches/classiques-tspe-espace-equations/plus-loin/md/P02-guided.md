Une balle posée sur une table ne touche la table qu'en un point. Comment trouver l'équation d'un plan qui touche ainsi une sphère ? Et jusqu'où voit-on la Terre depuis l'espace ? L'espace est muni d'un repère orthonormé.

**La sphère.** Soit $\Omega$ un point et $R$ un nombre strictement positif. La **sphère** de centre $\Omega$ et de rayon $R$ est l'ensemble des points $M$ tels que $\Omega M=R$. Une distance est positive, donc cette égalité équivaut à $\Omega M^2=R^2$. Si $\Omega$ a pour coordonnées $(a\,;b\,;c)$, le point $M(x\,;y\,;z)$ est donc sur la sphère si et seulement si :

$$(x-a)^2+(y-b)^2+(z-c)^2=R^2$$

**Le plan tangent.** Un plan est **tangent** à une sphère quand il a un seul point commun avec elle.

Dans les questions 1) à 5), $S$ est la sphère de centre $\Omega(1\,;2\,;2)$ et de rayon $3$.

1. **Une équation.**
   a. Démontrer que $S$ a pour équation $x^2+y^2+z^2-2x-4y-4z=0$.
   b. Vérifier que l'origine $O$ et le point $A(3\,;3\,;4)$ sont sur $S$.
2. **Une sphère et un plan.** Dans cette question, $\Omega$ est un point quelconque et $R$ un rayon quelconque. Soit $P$ un plan, $H$ le projeté orthogonal de $\Omega$ sur $P$ et $h=\Omega H$.
   a. Soit $M$ un point de $P$. Démontrer que $\Omega M^2=h^2+HM^2$.
   b. Décrire les points communs à la sphère et au plan $P$ quand $h>R$, quand $h<R$, puis quand $h=R$.
   c. Soit $A$ un point de la sphère. Démontrer qu'un seul plan est tangent à la sphère en $A$ : le plan passant par $A$ et de vecteur normal $\overrightarrow{\Omega A}$.
3. **Le plan tangent en un point donné.**
   a. Déterminer une équation cartésienne du plan tangent à $S$ en $A(3\,;3\,;4)$.
   b. Soit $N(x_0\,;y_0\,;z_0)$ un point de la sphère de centre $O$ et de rayon $R$. Démontrer que le plan tangent à cette sphère en $N$ a pour équation $x_0x+y_0y+z_0z=R^2$.
4. **Des plans tangents parallèles.** On cherche les plans tangents à $S$ et parallèles au plan $Q$ d'équation $x+2y-2z=0$.
   a. Soit $K$ le point de contact d'un tel plan. Justifier que $\overrightarrow{\Omega K}$ est colinéaire au vecteur $\vec{n}\begin{pmatrix}1\\2\\-2\end{pmatrix}$. En déduire les deux points de contact possibles.
   b. Déterminer une équation cartésienne de chacun des deux plans.
5. **Vu de l'extérieur.** Une droite est **tangente** à la sphère $S$ en un point $B$ de $S$ quand elle passe par $B$ et qu'elle est perpendiculaire à la droite $(\Omega B)$. On donne $T(1\,;2\,;7)$. Soit $B$ un point de $S$ tel que la droite $(TB)$ est tangente à $S$ en $B$. La figure montre la coupe de $S$ par un plan contenant $\Omega$ et $T$.

   ```figure
   fenetre: -1.85 ; 3.75 ; -1.95 ; 1.95
   taille: moyenne
   description: Coupe d'une sphère de centre Ω par un plan contenant Ω et un point extérieur T : un cercle. Deux droites passant par T touchent le cercle en B et en C ; elles sont perpendiculaires aux rayons tracés jusqu'à ces points.
   ---
   cercle(point(0, 0, visible=faux), rayon=1.5, couleur="bleu", epaisseur=2)
   segment(point(0, 0, visible=faux), point(3.2, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(0, 0, visible=faux), point(0.703, 1.325, visible=faux), couleur="noir", epaisseur=2)
   segment(point(3.2, 0, visible=faux), point(0.173, 1.606, visible=faux), couleur="orange", epaisseur=2)
   segment(point(0.623, 1.175, visible=faux), point(0.774, 1.095, visible=faux), couleur="noir")
   segment(point(0.774, 1.095, visible=faux), point(0.853, 1.245, visible=faux), couleur="noir")
   segment(point(0, 0, visible=faux), point(0.703, -1.325, visible=faux), couleur="noir", epaisseur=2)
   segment(point(3.2, 0, visible=faux), point(0.173, -1.606, visible=faux), couleur="orange", epaisseur=2)
   segment(point(0.623, -1.175, visible=faux), point(0.774, -1.095, visible=faux), couleur="noir")
   segment(point(0.774, -1.095, visible=faux), point(0.853, -1.245, visible=faux), couleur="noir")
   Oc = point(0, 0, couleur="noir", etiquette="aucune")
   texte(-0.272, 0.127, "Ω")
   T = point(3.2, 0, couleur="noir", etiquette="aucune")
   texte(3.393, 0.23, "T")
   B = point(0.703, 1.325, couleur="noir", etiquette="aucune")
   texte(0.853, 1.585, "B")
   C = point(0.703, -1.325, couleur="noir", etiquette="aucune")
   texte(0.853, -1.585, "C")
   ```

   a. Calculer $\Omega T$, puis $TB$.
   b. Démontrer que $\overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T}=9$. En déduire la cote de $B$.
   c. Démontrer que l'ensemble des points de contact des droites tangentes à $S$ issues de $T$ est un cercle. Préciser son centre et son rayon.
6. **L'horizon des astronautes.** La Station spatiale internationale tourne autour de la Terre à $400$ km d'altitude environ. On assimile la Terre à une boule de rayon $6371$ km. On note maintenant $\Omega$ le centre de la Terre, $T$ la position de la station et $B$ un point de l'horizon : la droite $(TB)$ est tangente à la surface de la Terre en $B$.
   a. Calculer la distance $TB$, au kilomètre près.
   b. Calculer l'angle $B\Omega T$, au dixième de degré près. En déduire, à la surface de la Terre, la longueur de l'arc de cercle qui va du point situé juste sous la station jusqu'au point $B$, au kilomètre près.

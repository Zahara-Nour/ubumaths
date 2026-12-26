Une balle posée sur une table ne touche la table qu'en un point. Comment trouver l'équation d'un plan qui touche ainsi une sphère ? Et jusqu'où voit-on la Terre depuis l'espace ? L'espace est muni d'un repère orthonormé.

**La sphère.** Soit $\Omega$ un point et $R$ un nombre strictement positif. La **sphère** de centre $\Omega$ et de rayon $R$ est l'ensemble des points $M$ tels que $\Omega M=R$. Une distance est positive, donc cette égalité équivaut à $\Omega M^2=R^2$. Si $\Omega$ a pour coordonnées $(a\,;b\,;c)$, le point $M(x\,;y\,;z)$ est donc sur la sphère si et seulement si :

$$(x-a)^2+(y-b)^2+(z-c)^2=R^2$$

**Le plan tangent.** Un plan est **tangent** à une sphère quand il a un seul point commun avec elle.

1. **Une sphère et un plan.** Soit $P$ un plan, $H$ le projeté orthogonal de $\Omega$ sur $P$ et $h=\Omega H$. En calculant $\Omega M^2$ pour un point $M$ de $P$, décrire les points communs à la sphère et au plan $P$ selon les valeurs de $h$ et de $R$. Soit $A$ un point de la sphère. En déduire qu'un seul plan est tangent à la sphère en $A$ : le plan passant par $A$ et de vecteur normal $\overrightarrow{\Omega A}$.
2. **Un plan tangent.** Soit $S$ la sphère d'équation $x^2+y^2+z^2-2x-4y-4z=0$. Déterminer son centre et son rayon. Vérifier que $A(3\,;3\,;4)$ est sur $S$, puis déterminer une équation cartésienne du plan tangent à $S$ en $A$.
3. **Des plans tangents parallèles.** Déterminer tous les plans tangents à la sphère $S$ de la question 2) et parallèles au plan d'équation $x+2y-2z=0$. Préciser les points de contact.
4. **L'horizon des astronautes.** Une droite est **tangente** à une sphère de centre $\Omega$ en un point $B$ de cette sphère quand elle passe par $B$ et qu'elle est perpendiculaire à la droite $(\Omega B)$. La figure montre la coupe d'une sphère de centre $\Omega$ par un plan contenant $\Omega$ et un point extérieur $T$ : deux droites passant par $T$ sont tangentes à la sphère, en $B$ et en $C$.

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

   La Station spatiale internationale tourne autour de la Terre à $400$ km d'altitude environ. On assimile la Terre à une boule de rayon $6371$ km. Ici, $\Omega$ est le centre de la Terre, $T$ la position de la station et $B$ un point de l'horizon. Calculer la distance $TB$ entre la station et l'horizon. Calculer aussi, à la surface de la Terre, la longueur de l'arc de cercle qui va du point situé juste sous la station jusqu'au point $B$. Arrondir au kilomètre.

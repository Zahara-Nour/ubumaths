Une tige porte une masse de ~2~ kg à une extrémité $A$ et une masse de ~3~ kg à l'autre extrémité $B$. On néglige le poids de la tige, qui mesure ~10~ dm. En quel point $G$ faut-il la suspendre pour qu'elle reste horizontale ? Le point d'équilibre est plus près de la masse la plus lourde. Les mathématiciens l'appellent un **barycentre**.

**Un outil nouveau.** On attribue un nombre à chaque point : un **coefficient**. Soit ~a~ et ~b~ deux nombres tels que $a+b\neq0$. Le barycentre de $(A\,;a)$ et $(B\,;b)$ est le point $G$ tel que :

$$a\,\overrightarrow{GA}+b\,\overrightarrow{GB}=\vec{0}$$

De même, si $a+b+c\neq0$, le barycentre de $(A\,;a)$, $(B\,;b)$ et $(C\,;c)$ est le point $G$ tel que :

$$a\,\overrightarrow{GA}+b\,\overrightarrow{GB}+c\,\overrightarrow{GC}=\vec{0}$$

On démontre aux questions 1) a) et 2) a) que ce point existe et qu'il est unique. Par exemple, le barycentre de $(A\,;1)$ et $(B\,;1)$ vérifie $\overrightarrow{GA}+\overrightarrow{GB}=\vec{0}$ : c'est le milieu de $[AB]$.

1. Deux points.
   a. En écrivant $\overrightarrow{GB}=\overrightarrow{GA}+\overrightarrow{AB}$, démontrer que $G$ est le barycentre de $(A\,;a)$ et $(B\,;b)$ si et seulement si $\overrightarrow{AG}=\dfrac{b}{a+b}\,\overrightarrow{AB}$.
   b. Pour s'entraîner : placer le barycentre $G$ de $(A\,;2)$ et $(B\,;3)$, avec $AB=10$. D'après la loi du levier d'Archimède, la tige est en équilibre si, de chaque côté, le produit de la masse par la distance au point de suspension est le même. Vérifier que $G$ convient.
   c. Soit $M$ un point quelconque. En écrivant $\overrightarrow{MA}=\overrightarrow{MG}+\overrightarrow{GA}$, démontrer la formule de **réduction** : $a\,\overrightarrow{MA}+b\,\overrightarrow{MB}=(a+b)\,\overrightarrow{MG}$.
2. Trois points, avec $a+b+c\neq0$.
   a. Démontrer de même que $\overrightarrow{AG}=\dfrac{b\,\overrightarrow{AB}+c\,\overrightarrow{AC}}{a+b+c}$.
   b. Démontrer que, pour tout point $M$, $a\,\overrightarrow{MA}+b\,\overrightarrow{MB}+c\,\overrightarrow{MC}=(a+b+c)\,\overrightarrow{MG}$.
3. Regrouper des points. Soit $ABC$ un triangle et $G$ le barycentre de $(A\,;1)$, $(B\,;1)$ et $(C\,;2)$. On note $I$ le milieu de $[AB]$, $K$ le barycentre de $(A\,;1)$ et $(C\,;2)$, et $J$ le barycentre de $(B\,;1)$ et $(C\,;2)$.

   ```figure
   fenetre: -1.2 ; 9.2 ; -1.2 ; 7.2
   taille: moyenne
   description: Un triangle ABC. I est le milieu de [AB], K est un point de [AC] et J un point de [BC]. Les segments [CI], [BK] et [AJ] sont tracés.
   ---
   A = point(0, 0, couleur="noir", etiquette="bas-gauche")
   B = point(8, 0, couleur="noir", etiquette="bas-droite")
   C = point(2, 6, couleur="noir", etiquette="haut")
   segment(A, B, couleur="noir")
   segment(B, C, couleur="noir")
   segment(C, A, couleur="noir")
   I = point(4, 0, couleur="noir", etiquette="bas")
   K = point(1.333, 4, couleur="noir", etiquette="gauche")
   J = point(4, 4, couleur="noir", etiquette="haut-droite")
   segment(C, I, couleur="bleu")
   segment(B, K, couleur="orange")
   segment(A, J, couleur="vert", trait="tirets")
   ```

   a. Avec la formule de réduction, démontrer que $2\,\overrightarrow{GI}+2\,\overrightarrow{GC}=\vec{0}$. Où est le point $G$ ?
   b. Exprimer $\overrightarrow{AK}$ en fonction de $\overrightarrow{AC}$. Démontrer que $\overrightarrow{GB}+3\,\overrightarrow{GK}=\vec{0}$, puis que $\overrightarrow{BG}=\dfrac{3}{4}\,\overrightarrow{BK}$.
   c. Démontrer de même que $\overrightarrow{AG}=\dfrac{3}{4}\,\overrightarrow{AJ}$. Que peut-on dire des droites $(CI)$, $(BK)$ et $(AJ)$ ?
4. Des **lignes de niveau**. Quand un point $M$ se déplace dans le plan, une expression comme $MA^2+MB^2+2MC^2$ change de valeur. La ligne de niveau ~k~ de cette expression est l'ensemble des points $M$ où elle vaut ~k~, comme une courbe de niveau, sur une carte, relie les points de même altitude. On garde le point $G$ de la question 3), avec, dans un repère orthonormé, $A(0\,;0)$, $B(8\,;0)$ et $C(2\,;6)$.
   a. Calculer les coordonnées de $G$, puis vérifier que $GA^2+GB^2+2GC^2=72$.
   b. En développant $\left(\overrightarrow{MG}+\overrightarrow{GA}\right)\cdot\left(\overrightarrow{MG}+\overrightarrow{GA}\right)$ et les deux expressions semblables, démontrer que $MA^2+MB^2+2MC^2=4MG^2+72$ pour tout point $M$.
   c. Déterminer les lignes de niveau ~108~, ~72~ et ~60~.
5. Quand la somme des coefficients est nulle. On étudie $MA^2+MB^2-2MC^2$, avec les mêmes points. Ici ~1+1-2=0~ : il n'y a pas de barycentre, mais on peut tout exprimer à partir de $C$.
   a. En écrivant $\overrightarrow{MA}=\overrightarrow{MC}+\overrightarrow{CA}$ et $\overrightarrow{MB}=\overrightarrow{MC}+\overrightarrow{CB}$, démontrer que :

      $$MA^2+MB^2-2MC^2=4\,\overrightarrow{MC}\cdot\overrightarrow{CI}+112$$

   b. Déterminer la ligne de niveau ~112~.
   c. Démontrer que $M$ est sur la ligne de niveau ~32~ si et seulement si $\overrightarrow{CM}\cdot\overrightarrow{CI}=20$. Calculer $\overrightarrow{CG}\cdot\overrightarrow{CI}$, puis déterminer cette ligne de niveau.

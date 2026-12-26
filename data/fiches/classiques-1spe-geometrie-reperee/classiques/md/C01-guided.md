Un bateau rapide part du point $A(0\,;0)$ et un bateau lent part du point $B(6\,;0)$, au même instant. Ils vont tous les deux en ligne droite jusqu'à un point ~M~ de la mer. Le premier va deux fois plus vite que le second. Le repère est orthonormé, l'unité est le mille marin. Lequel des deux arrive le premier ?

```figure
fenetre: -1 ; 7.5 ; -1 ; 4
axes: oui
graduations: non
taille: moyenne
description: Les points A et B sur l'axe des abscisses, un point M au-dessus de l'axe, les segments MA et MB.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas")
M = point(5, 3, etiquette="haut")
segment(A, M, couleur="orange", epaisseur=2)
segment(B, M, couleur="bleu", epaisseur=2)
```

1. La condition. On note ~v~ la vitesse du bateau lent, en milles par heure.
   a. Exprimer la durée du trajet de chaque bateau en fonction de ~v~ et des distances ~MA~ et ~MB~. En déduire que les deux bateaux arrivent en même temps en ~M~ si et seulement si ~MA=2MB~.
   b. Quel bateau arrive le premier lorsque ~MA>2MB~ ?
2. Quelques points atteints en même temps par les deux bateaux.
   a. Soit $M(x\,;0)$ un point de l'axe des abscisses. Montrer que ~MA=2MB~ équivaut à $|x|=2|x-6|$. En déduire les deux points de l'axe qui conviennent.
   b. Vérifier que le point $K(8\,;4)$ convient aussi.
3. Tous les points atteints en même temps. Soit $M(x\,;y)$ un point du plan.
   a. Pourquoi l'égalité ~MA=2MB~ équivaut-elle à ~MA^2=4MB^2~ ?
   b. Montrer que ~MA=2MB~ équivaut à ~x^2+y^2-16x+48=0~.
   c. En déduire que l'ensemble des points ~M~ tels que ~MA=2MB~ est un cercle $\mathcal{C}$. Préciser son centre $\Omega$ et son rayon.
4. Deux ports.
   a. Montrer que $MA^2-4MB^2=-3(x^2+y^2-16x+48)$. En déduire que le bateau lent arrive le premier en ~M~ si et seulement si ~M~ est strictement à l'intérieur de $\mathcal{C}$.
   b. Le bateau lent peut se réfugier dans le port $P(9\,;3)$ ou dans le port $Q(6\,;4)$. Dans lequel arrive-t-il avant le bateau rapide ?
5. Un rapport quelconque. Soit ~k~ un nombre strictement positif. On cherche les points $M(x\,;y)$ tels que ~MA=kMB~.
   a. Quel est cet ensemble lorsque ~k=1~ ? En donner une équation.
   b. On suppose $k\neq1$. Montrer que ~MA=kMB~ équivaut à :

      $$x^2+y^2-\dfrac{12k^2}{k^2-1}x+\dfrac{36k^2}{k^2-1}=0$$

   c. En déduire que l'ensemble cherché est le cercle de centre $\left(\dfrac{6k^2}{k^2-1}\,;0\right)$ et de rayon $\dfrac{6k}{|k^2-1|}$.
   d. Retrouver le résultat de la question 3) c).

Ces cercles sont appelés **cercles d'Apollonius**, du nom d'un mathématicien grec de l'Antiquité.

Source : Pappus d'Alexandrie, Collection mathématique, livre VII, qui décrit un traité perdu d'Apollonius, les Lieux plans.

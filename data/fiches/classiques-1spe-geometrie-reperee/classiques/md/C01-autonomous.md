Un bateau rapide part du point $A(0\,;0)$ et un bateau lent part du point $B(6\,;0)$, au même instant. Ils vont tous les deux en ligne droite jusqu'à un point ~M~ de la mer. Le premier va deux fois plus vite que le second. Le repère est orthonormé, l'unité est le mille marin.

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

1. Justifier que les deux bateaux arrivent en même temps en ~M~ si et seulement si ~MA=2MB~. Déterminer l'ensemble $\mathcal{C}$ de ces points, puis le tracer.
2. Déterminer l'ensemble des points où le bateau lent arrive avant le bateau rapide. Est-ce le cas au port $P(9\,;3)$ ? au port $Q(6\,;4)$ ?
3. Soit ~k~ un nombre strictement positif. Déterminer, selon les valeurs de ~k~, l'ensemble des points ~M~ tels que ~MA=kMB~. Contrôler le résultat avec ~k=2~.

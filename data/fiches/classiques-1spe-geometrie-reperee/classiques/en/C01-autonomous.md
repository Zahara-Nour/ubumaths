A fast boat leaves the point $A(0\,;0)$ and a slow boat leaves the point $B(6\,;0)$, at the same moment. They both travel in a straight line to a point ~M~ of the sea. The first one goes twice as fast as the second one. The coordinate system is orthonormal and the unit is the nautical mile.

```figure
fenetre: -1 ; 7.5 ; -1 ; 4
axes: oui
graduations: non
taille: moyenne
description: The points A and B on the x-axis, a point M above the axis, the segments MA and MB.
---
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas")
M = point(5, 3, etiquette="haut")
segment(A, M, couleur="orange", epaisseur=2)
segment(B, M, couleur="bleu", epaisseur=2)
```

1. Justify that the two boats arrive at ~M~ at the same time if and only if ~MA=2MB~. Find the set $\mathcal{C}$ of these points, then draw it.
2. Find the set of points where the slow boat arrives before the fast boat. Is this the case at the port $P(9\,;3)$? At the port $Q(6\,;4)$?
3. Let ~k~ be a strictly positive number. Find, depending on the value of ~k~, the set of points ~M~ such that ~MA=kMB~. Check the result with ~k=2~.

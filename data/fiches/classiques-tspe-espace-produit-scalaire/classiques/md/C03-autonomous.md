Dans un triangle, les trois hauteurs se coupent toujours en un même point. Dans un tétraèdre ~ABCD~, la **hauteur** issue de ~A~ est la droite qui passe par ~A~ et qui est orthogonale au plan $(BCD)$. Deux arêtes sont **opposées** si elles n'ont aucun sommet commun, comme $[AB]$ et $[CD]$.

```figure
fenetre: -3.7 ; 4.1 ; -2.2 ; 4.5
taille: moyenne
description: Un tétraèdre ABCD et sa hauteur issue de A, en orange. Elle coupe le plan BCD à angle droit au point A'.
---
A = point(0.4, 3.734, etiquette="haut")
B = point(-3, -0.254, etiquette="gauche")
C = point(1.8, -1.479, etiquette="bas")
D = point(3.4, 0.592, etiquette="droite")
A' = point(0.4, -0.254, etiquette="bas")
segment(A, B, couleur="bleu", epaisseur=2)
segment(A, C, couleur="bleu", epaisseur=2)
segment(A, D, couleur="bleu", epaisseur=2)
segment(B, C, couleur="bleu", epaisseur=2)
segment(C, D, couleur="bleu", epaisseur=2)
segment(B, D, couleur="bleu", trait="tirets")
segment(B, A', couleur="gris", trait="tirets")
segment(A, A', couleur="orange", epaisseur=2, trait="tirets")
segment(point(0.1, -0.254, visible=faux), point(0.1, 0.018, visible=faux), couleur="orange")
segment(point(0.1, 0.018, visible=faux), point(0.4, 0.018, visible=faux), couleur="orange")
```

1. Démontrer que les hauteurs issues de ~A~ et de ~B~ se coupent si et seulement si les droites $(AB)$ et $(CD)$ sont orthogonales. On pourra utiliser le plan passant par ~A~ et de vecteur normal $\overrightarrow{CD}$.
2. Démontrer que $\overrightarrow{AB}\cdot\overrightarrow{CD}+\overrightarrow{AC}\cdot\overrightarrow{DB}+\overrightarrow{AD}\cdot\overrightarrow{BC}=0$. En déduire que, si deux couples d'arêtes opposées sont orthogonales, le troisième l'est aussi. Montrer alors que les quatre hauteurs ont un point commun.
3. Dans un repère orthonormé, on donne $A(-2\,;0\,;0)$, $B(3\,;0\,;0)$, $C(0\,;3\,;0)$ et $D(0\,;2\,;2)$. Montrer que les quatre hauteurs du tétraèdre ~ABCD~ ont un point commun ~H~, et déterminer ses coordonnées.
4. Trouver quatre sommets d'un cube qui forment un tétraèdre dont les quatre hauteurs n'ont pas de point commun.

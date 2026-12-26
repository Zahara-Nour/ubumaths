Un cube a pour centre ~O~ et pour arête ~2~. Dans un repère orthonormé d'origine ~O~, dont les axes sont parallèles aux arêtes, ses sommets sont les huit points $(\pm1\,;\pm1\,;\pm1)$. Les centres de ses six faces sont $A(1\,;0\,;0)$, $A'(-1\,;0\,;0)$, $B(0\,;1\,;0)$, $B'(0\,;-1\,;0)$, $C(0\,;0\,;1)$ et $C'(0\,;0\,;-1)$. Ils sont les sommets d'un **octaèdre**, un solide à huit faces.

```figure
fenetre: -3.6 ; 3.6 ; -3.3 ; 3.3
taille: grande
description: Un cube en perspective cavalière, en gris. Les centres A, A', B, B', C et C' de ses six faces sont les sommets d'un octaèdre, en bleu. Les arêtes cachées sont en tirets.
---
A = point(-1.008, -0.72, etiquette="aucune")
texte(-0.5, -0.95, "A")
A' = point(1.008, 0.72, etiquette="aucune")
texte(0.5, 0.95, "A'")
B = point(2.4, 0, etiquette="aucune")
texte(2.72, 0, "B")
B' = point(-2.4, 0, etiquette="aucune")
texte(-2.72, 0, "B'")
C = point(0, 2.4, etiquette="aucune")
texte(0, 2.72, "C")
C' = point(0, -2.4, etiquette="aucune")
texte(0, -2.72, "C'")
segment(point(-1.392, -1.68, visible=faux), point(-1.392, 3.12, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.392, -1.68, visible=faux), point(3.408, -1.68, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.392, -1.68, visible=faux), point(-3.408, -3.12, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.392, 3.12, visible=faux), point(3.408, 3.12, visible=faux), couleur="gris")
segment(point(-1.392, 3.12, visible=faux), point(-3.408, 1.68, visible=faux), couleur="gris")
segment(point(3.408, -1.68, visible=faux), point(3.408, 3.12, visible=faux), couleur="gris")
segment(point(3.408, -1.68, visible=faux), point(1.392, -3.12, visible=faux), couleur="gris")
segment(point(3.408, 3.12, visible=faux), point(1.392, 1.68, visible=faux), couleur="gris")
segment(point(-3.408, -3.12, visible=faux), point(-3.408, 1.68, visible=faux), couleur="gris")
segment(point(-3.408, -3.12, visible=faux), point(1.392, -3.12, visible=faux), couleur="gris")
segment(point(-3.408, 1.68, visible=faux), point(1.392, 1.68, visible=faux), couleur="gris")
segment(point(1.392, -3.12, visible=faux), point(1.392, 1.68, visible=faux), couleur="gris")
segment(A, B, couleur="bleu", epaisseur=2)
segment(A, B', couleur="bleu", epaisseur=2)
segment(A, C, couleur="bleu", epaisseur=2)
segment(A, C', couleur="bleu", epaisseur=2)
segment(A', B, couleur="bleu", trait="tirets")
segment(A', B', couleur="bleu", trait="tirets")
segment(A', C, couleur="bleu", trait="tirets")
segment(A', C', couleur="bleu", trait="tirets")
segment(B, C, couleur="bleu", epaisseur=2)
segment(B, C', couleur="bleu", epaisseur=2)
segment(B', C, couleur="bleu", epaisseur=2)
segment(B', C', couleur="bleu", epaisseur=2)
```

1. Montrer que les huit faces de l'octaèdre sont des triangles équilatéraux superposables. Calculer son aire totale et son volume. Quelle fraction du cube occupe-t-il ?
2. On appelle angle entre les faces ~ABC~ et $ABC'$ l'angle $\widehat{CIC'}$, où ~I~ est le milieu de $[AB]$. Justifier que les droites $(IC)$ et $(IC')$ sont perpendiculaires à $(AB)$, puis calculer cet angle au centième de degré.
3. On relie les centres des huit faces de l'octaèdre.
   a. Montrer que la droite passant par ~O~ et par le centre du triangle ~ABC~ est orthogonale au plan $(ABC)$. Calculer la distance de ~O~ à ce plan.
   b. Montrer que les huit centres sont les sommets d'un cube. Quelle fraction du cube de départ occupe-t-il ?
   c. On recommence dans ce petit cube, et ainsi de suite. À partir de combien d'étapes le volume du cube est-il inférieur à un milliardième de celui du cube de départ ?

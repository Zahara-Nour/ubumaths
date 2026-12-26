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

1. Un solide régulier.
   a. Calculer les longueurs ~AB~, ~AC~ et ~BC~. Montrer que les douze arêtes ont la même longueur.
   b. En déduire la nature des huit faces, puis l'aire totale de l'octaèdre.
2. Montrer que $ABA'B'$ est un carré. En déduire le volume de l'octaèdre. Quelle fraction du cube occupe-t-il ?
3. On considère le sommet $S(1\,;1\,;1)$ du cube.
   a. Montrer que $\overrightarrow{OS}$ est un vecteur normal au plan $(ABC)$, puis que $T\left(\dfrac{1}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$ est le projeté orthogonal de ~O~ sur ce plan.
   b. Calculer la distance de ~O~ au plan $(ABC)$. Montrer que les plans $(ABC)$ et $(A'B'C')$ sont parallèles et calculer leur distance.
4. L'angle entre deux faces. On note ~I~ le milieu de $[AB]$. Montrer que $(IC)$ et $(IC')$ sont perpendiculaires à $(AB)$. Calculer l'angle $\widehat{CIC'}$ entre les faces ~ABC~ et $ABC'$, au centième de degré.
5. Un tétraèdre autour de l'octaèdre. On note $U(1\,;-1\,;-1)$, $V(-1\,;1\,;-1)$ et $W(-1\,;-1\,;1)$.
   a. Montrer que le tétraèdre ~SUVW~ est régulier et que les milieux de ses arêtes sont les sommets de l'octaèdre.
   b. Le tétraèdre ~SUVW~ s'obtient en retirant quatre coins au cube. Calculer son volume. On lui retire à son tour quatre coins, comme ~SABC~ : il reste l'octaèdre. Retrouver ainsi le volume de l'octaèdre.
   c. Les faces ~SUV~ et ~SUW~ ont en commun l'arête $[SU]$, de milieu ~A~. Montrer que $\widehat{VAW}$ est l'angle entre ces faces et calculer son cosinus. Comparer cet angle à celui de la question 4).
6. Un cube dans l'octaèdre. Les centres des huit faces de l'octaèdre sont les points $\left(\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\right)$.
   a. Quelle est l'arête du cube qu'ils forment ? Quelle fraction du cube de départ occupe-t-il ?
   b. On recommence dans ce petit cube, et ainsi de suite. Exprimer le volume du cube après ~n~ étapes. Quelle est sa limite ?

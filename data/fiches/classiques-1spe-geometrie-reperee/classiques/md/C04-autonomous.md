Le repère est orthonormé, d'origine ~O~. Soit ~d~ une droite, ~A~ un point et ~H~ le projeté orthogonal de ~A~ sur ~d~. On appelle **distance du point ~A~ à la droite ~d~** la longueur ~AH~.

```figure
fenetre: -2.6 ; 7.4 ; -2.4 ; 5.8
taille: moyenne
description: Une droite d, un point A hors de cette droite, son projeté orthogonal H sur d et un autre point M de d.
---
A = point(5, 5, etiquette="haut-droite")
H = point(2, 1, etiquette="bas-gauche")
M = point(5.2, -1.4, etiquette="bas-gauche")
droite(H, M, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="noir", trait="tirets")
angle(A, H, M, marque="carre", couleur="orange")
texte(-1.6, 4.4, "d")
```

1. Un exemple : ~d~ a pour équation ~3x+4y-10=0~ et ~A~ a pour coordonnées $(5\,;5)$. Déterminer les coordonnées de ~H~, puis la distance ~AH~. Démontrer que ~H~ est le point de ~d~ le plus proche de ~A~.
2. Le cas général : ~d~ a pour équation ~ax+by+c=0~, où ~a~ et ~b~ ne sont pas tous les deux nuls, et ~A~ a pour coordonnées $(x_0\,;y_0)$. En écrivant $H(x_0-ka\,;y_0-kb)$, démontrer que :

   $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

3. Démontrer qu'une droite est tangente à un cercle si et seulement si la distance du centre à la droite est égale au rayon. En déduire les équations des tangentes au cercle de centre ~O~ et de rayon ~3~ qui passent par le point $P(0\,;5)$.
4. Déterminer l'ensemble des points situés à la même distance de la droite d'équation ~3x+4y-10=0~ et de l'axe des abscisses. Montrer que cet ensemble est formé de deux droites perpendiculaires. On rappelle que $|u|=|v|$ équivaut à ~u=v~ ou ~u=-v~.

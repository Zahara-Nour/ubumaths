On établit la formule de la distance d'un point à un plan, puis on s'en sert pour loger une boule dans un tétraèdre. Le repère est orthonormé.

```figure
fenetre: -3.7 ; 3.7 ; -1.5 ; 3.2
taille: moyenne
description: Un plan P, un point A hors du plan et son projeté orthogonal H. Un autre point M du plan est relié à A et à H. L'angle AHM est droit.
---
polygone(point(-3.4, -1.127, visible=faux), point(2.2, -1.127, visible=faux), point(3.4, 1.127, visible=faux), point(-2.2, 1.127, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.18, epaisseur=1)
A = point(0.6, 2.649, etiquette="haut")
H = point(0.6, 0, etiquette="bas-droite")
M = point(-1.9, -0.282, etiquette="bas-gauche")
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="bleu", epaisseur=2)
segment(H, M, couleur="noir", trait="tirets")
segment(point(0.289, -0.035, visible=faux), point(0.289, 0.247, visible=faux), couleur="orange")
segment(point(0.289, 0.247, visible=faux), point(0.6, 0.283, visible=faux), couleur="orange")
texte(2.85, 0.807, "P")
```

1. Le plan ~P~ a pour équation $ax+by+cz+d=0$, où les réels ~a~, ~b~ et ~c~ ne sont pas tous nuls. On note ~H~ le projeté orthogonal du point $A(x_0\,;y_0\,;z_0)$ sur ~P~. Démontrer que ~AH~ est la plus courte distance de ~A~ aux points de ~P~, puis que :

   $$AH=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$

2. On donne les plans $P_1$ et $P_2$ d'équations $2x-y+2z-3=0$ et $2x+2y-z-3=0$. Déterminer l'ensemble des points situés à égale distance de $P_1$ et de $P_2$. Montrer qu'il est formé de deux plans dont les vecteurs normaux sont orthogonaux.
3. On donne $O(0\,;0\,;0)$, $U(12\,;0\,;0)$, $V(0\,;6\,;0)$ et $W(0\,;0\,;6)$. Une boule, à l'intérieur du tétraèdre ~OUVW~, touche ses quatre faces : son centre est à une distance des quatre plans égale au rayon ~r~. Déterminer une équation du plan $(UVW)$, puis le centre et le rayon de la boule.
4. Contrôler la valeur de ~r~ en calculant de deux façons le volume du tétraèdre.

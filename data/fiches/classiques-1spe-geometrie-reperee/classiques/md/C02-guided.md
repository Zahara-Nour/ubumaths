Une échelle de ~5~ m est appuyée contre un mur vertical et glisse sur le sol. Un chat est assis sur un barreau et ne bouge pas de ce barreau. Quel chemin parcourt-il ?

On choisit un repère orthonormé d'origine ~O~, au pied du mur ; l'unité est le mètre. Le pied de l'échelle est $A(a\,;0)$ et son sommet est $B(0\,;b)$, avec ~a>=0~ et ~b>=0~.

```figure
fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
taille: moyenne
description: Un mur vertical, le sol horizontal et une échelle dans trois positions. Sur la position du milieu, le pied est A, le sommet est B et le milieu est M.
---
O = point(0, 0, etiquette="bas-gauche")
segment(O, point(0, 5.3, visible=faux), couleur="noir", epaisseur=2)
segment(O, point(5.5, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.4, 0, visible=faux), point(0, 4.8, visible=faux), couleur="gris", trait="tirets")
segment(point(4.4, 0, visible=faux), point(0, 2.375, visible=faux), couleur="gris", trait="tirets")
A = point(3.2, 0, etiquette="bas")
B = point(0, 3.842, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
M = point(1.6, 1.921, etiquette="haut-droite")
texte(-0.5, 5, "mur")
texte(5.1, -0.35, "sol")
```

1. L'échelle.
   a. Justifier que ~a^2+b^2=25~.
   b. Le pied de l'échelle passe de ~3~ m à ~4~ m du mur. De combien de mètres le sommet descend-il ?
   c. Même question lorsque le pied passe de ~4~ m à ~5~ m du mur.
2. Le chat est assis au milieu ~M~ de l'échelle.
   a. Exprimer les coordonnées de ~M~ en fonction de ~a~ et ~b~.
   b. Calculer ~OM~. Sur quel cercle le point ~M~ se déplace-t-il ?
   c. Retrouver la longueur ~OM~ sans utiliser les coordonnées, en considérant le triangle ~OAB~ lorsqu'il n'est pas aplati.
   d. Réciproquement, soit $M(x\,;y)$ un point de ce cercle avec ~x>=0~ et ~y>=0~. Montrer que les points $A(2x\,;0)$ et $B(0\,;2y)$ sont les extrémités de l'échelle dans une de ses positions, et que ~M~ est alors le milieu de l'échelle.
   e. Décrire le chemin parcouru par le chat quand l'échelle glisse de la position verticale à la position horizontale.
3. Le chat est maintenant assis au point ~P~ de l'échelle situé à ~1~ m du pied ~A~.
   a. Justifier que $\overrightarrow{AP}=\dfrac{1}{5}\overrightarrow{AB}$. En déduire que $P\left(\dfrac{4a}{5}\,;\dfrac{b}{5}\right)$.
   b. Montrer que les coordonnées $(x\,;y)$ de ~P~ vérifient $\dfrac{x^2}{16}+y^2=1$.
   c. Réciproquement, soit ~x>=0~ et ~y>=0~ deux nombres tels que $\dfrac{x^2}{16}+y^2=1$. Pour quelle position de l'échelle le point ~P~ a-t-il pour coordonnées $(x\,;y)$ ?
   d. Où se trouve ~P~ lorsque l'échelle est verticale ? lorsqu'elle est posée sur le sol ? Le point ~P~ se déplace-t-il sur un cercle de centre ~O~ ?
4. La forme du chemin de ~P~. À chaque point $P(x\,;y)$ de ce chemin, on associe le point $S\left(\dfrac{x}{4}\,;y\right)$.
   a. Montrer que ~S~ est sur le cercle de centre ~O~ et de rayon ~1~.
   b. Comment peut-on obtenir le chemin de ~P~ à partir d'un quart de ce cercle ?

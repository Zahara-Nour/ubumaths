Quelle forme a l'ombre d'un cube au soleil ? L'unité est le mètre et le repère, d'origine ~A~, est orthonormé. Le sol est le plan d'équation ~z=0~. On y pose un cube ~ABCDEFGH~ d'arête ~2~, avec $B(2\,;0\,;0)$, $C(2\,;2\,;0)$ et $D(0\,;2\,;0)$. Les sommets ~E~, ~F~, ~G~ et ~H~ sont au-dessus de ~A~, ~B~, ~C~ et ~D~.

Le Soleil est si loin que ses rayons sont parallèles, de vecteur directeur $\vec{u}\begin{pmatrix}1\\2\\-2\end{pmatrix}$. L'**ombre** d'un point ~M~ est le point $M'$ où la droite passant par ~M~ et dirigée par $\vec{u}$ coupe le sol.

```figure
fenetre: -2.8 ; 4.2 ; -2.1 ; 3.6
taille: moyenne
description: Le cube ABCDEFGH posé sur le sol, arêtes cachées en tirets. Un rayon du Soleil, en orange, passe par E et touche le sol en E'.
---
polygone(point(-0.665, 0.575, visible=faux), point(-2.609, -1.121, visible=faux), point(2.104, -2.015, visible=faux), point(4.048, -0.319, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.15, epaisseur=1)
A = point(0, 0, etiquette="haut-droite")
B = point(-0.845, -0.737, etiquette="gauche")
C = point(0.967, -1.081, etiquette="bas")
D = point(1.813, -0.344, etiquette="droite")
E = point(0, 1.827, etiquette="haut-droite")
F = point(-0.845, 1.09, etiquette="gauche")
G = point(0.967, 0.746, etiquette="bas-droite")
H = point(1.813, 1.483, etiquette="droite")
E' = point(1.39, -0.712, etiquette="bas-droite")
segment(A, B, couleur="bleu", trait="tirets")
segment(B, C, couleur="bleu", epaisseur=2)
segment(C, D, couleur="bleu", epaisseur=2)
segment(D, A, couleur="bleu", trait="tirets")
segment(E, F, couleur="bleu", epaisseur=2)
segment(F, G, couleur="bleu", epaisseur=2)
segment(G, H, couleur="bleu", epaisseur=2)
segment(H, E, couleur="bleu", epaisseur=2)
segment(A, E, couleur="bleu", trait="tirets")
segment(B, F, couleur="bleu", epaisseur=2)
segment(C, G, couleur="bleu", epaisseur=2)
segment(D, H, couleur="bleu", epaisseur=2)
segment(point(-1.042, 3.732, visible=faux), point(0, 1.827, visible=faux), couleur="orange", epaisseur=2)
vecteur(point(-1.042, 3.732, visible=faux), point(-0.486, 2.716, visible=faux), couleur="orange", epaisseur=2)
segment(E, E', couleur="orange", epaisseur=2, trait="tirets")
texte(-0.484, 3.344, "u⃗")
```

1. L'ombre d'un point.
   a. Donner une représentation paramétrique de la droite passant par $M(a\,;b\,;c)$ et dirigée par $\vec{u}$. Montrer que $M'\left(a+\dfrac{c}{2}\,;b+c\,;0\right)$.
   b. Calculer les coordonnées des ombres $E'$, $F'$, $G'$ et $H'$. Quelles sont les ombres de ~A~, ~B~, ~C~ et ~D~ ?
2. Un poteau. On remplace le cube par un poteau vertical $[AE]$, de hauteur ~2~ m.
   a. Calculer la longueur de son ombre $[AE']$ et l'angle, arrondi au dixième de degré, que les rayons font avec le sol.
   b. Quelle est la longueur de l'ombre d'un poteau vertical de hauteur ~h~ ?
3. L'ombre d'une face. Soit deux points ~M~ et ~N~, avec $\overrightarrow{MN}\begin{pmatrix}p\\q\\r\end{pmatrix}$.
   a. Montrer que $\overrightarrow{M'N'}\begin{pmatrix}p+\dfrac{r}{2}\\q+r\\0\end{pmatrix}$. Que dire des ombres de deux segments parallèles et de même longueur ?
   b. Montrer que l'ombre de la face ~EFGH~ est un carré superposable à cette face.
4. L'ombre du cube. On admet que l'ombre du cube, face posée au sol comprise, est la surface limitée par l'hexagone $ABF'G'H'D$.
   a. Dessiner cet hexagone vu de dessus, sur un quadrillage. Comparer ses côtés opposés.
   b. Calculer l'aire de l'ombre, puis celle de la partie qui n'est pas sous le cube.
5. Un mur. On dresse un long mur dans le plan d'équation ~y=3~. L'ombre du cube tombe en partie sur ce mur.
   a. Calculer les coordonnées des points $G_1$ et $H_1$ où les rayons passant par ~G~ et par ~H~ touchent le mur. Le rayon passant par ~F~ touche-t-il d'abord le mur ou le sol ?
   b. On note ~I~ le milieu de $[FG]$ et ~J~ celui de $[DH]$. Montrer que leurs ombres $I'$ et $J'$ sont au pied du mur.
   c. On admet que l'ombre sur le mur est le quadrilatère $I'G_1H_1J'$. Quelle est sa nature ? Calculer son aire, puis l'aire de l'ombre qui reste au sol.
6. L'hexagone régulier. Le Soleil a tourné : ses rayons ont pour vecteur directeur $\vec{v}\begin{pmatrix}1\\1\\-1\end{pmatrix}$. On reçoit l'ombre du cube sur un écran perpendiculaire aux rayons. Sa position ne change pas la forme de l'ombre. Pour calculer, on choisit donc le plan ~R~ d'équation $x+y-z=0$ : l'image d'un point ~M~ est le point où la droite passant par ~M~ et dirigée par $\vec{v}$ coupe ~R~.
   a. Vérifier que $\vec{v}$ est normal à ~R~ et dirige la droite $(EC)$. Montrer que $M(a\,;b\,;c)$ a pour image $(a+t\,;b+t\,;c-t)$, avec $t=\dfrac{c-a-b}{3}$.
   b. Montrer que ~E~ et ~C~ ont la même image ~K~. Calculer ses coordonnées et celles des images $B_2$, $D_2$ et $G_2$ de ~B~, ~D~ et ~G~. Quelles sont les images de ~A~, ~F~ et ~H~ ?
   c. On admet que l'ombre est limitée par l'hexagone $AB_2FG_2HD_2$. Montrer que cet hexagone est régulier, de centre ~K~. Calculer son aire.

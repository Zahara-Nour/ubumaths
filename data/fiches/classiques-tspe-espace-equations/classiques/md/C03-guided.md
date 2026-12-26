En 1525, le peintre Albrecht Dürer publie un traité de géométrie pour les artistes. Une gravure y montre un cadre et un fil tendu, qui servent à dessiner un objet en perspective.

L'unité est le décimètre et le repère est orthonormé. L'œil est à l'origine $O(0\,;0\,;0)$. La fenêtre est le plan ~P~ d'équation ~y=2~. L'**image** d'un point $M(x\,;y\,;z)$, avec ~y>2~, est le point $M'$ où la droite $(OM)$ traverse la fenêtre.

```figure
fenetre: -0.6 ; 7.1 ; -3 ; 1.5
taille: grande
description: À gauche, l'œil O. Au milieu, la fenêtre P, un carré vertical. À droite, derrière la fenêtre, un cube. La droite qui joint O à un sommet M du cube traverse la fenêtre en M'.
---
segment(point(3.922, -2.46, visible=faux), point(4.982, -2.984, visible=faux), couleur="bleu", epaisseur=2)
segment(point(5.618, -2.133, visible=faux), point(6.678, -2.657, visible=faux), couleur="bleu", trait="tirets")
segment(point(4.982, -2.984, visible=faux), point(4.982, -1.082, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6.678, -2.657, visible=faux), point(6.678, -0.755, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.982, -1.082, visible=faux), point(3.922, -0.558, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6.678, -0.755, visible=faux), point(5.618, -0.231, visible=faux), couleur="bleu", epaisseur=2)
segment(point(3.922, -0.558, visible=faux), point(3.922, -2.46, visible=faux), couleur="bleu", epaisseur=2)
segment(point(5.618, -0.231, visible=faux), point(5.618, -2.133, visible=faux), couleur="bleu", trait="tirets")
segment(point(3.922, -2.46, visible=faux), point(5.618, -2.133, visible=faux), couleur="bleu", trait="tirets")
segment(point(4.982, -2.984, visible=faux), point(6.678, -2.657, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.982, -1.082, visible=faux), point(6.678, -0.755, visible=faux), couleur="bleu", epaisseur=2)
segment(point(3.922, -0.558, visible=faux), point(5.618, -0.231, visible=faux), couleur="bleu", epaisseur=2)
polygone(point(1.325, -1.486, visible=faux), point(2.809, -2.22, visible=faux), point(2.809, 0.443, visible=faux), point(1.325, 1.177, visible=faux), couleur="noir", remplissage="jaune", opacite_fond=0.25, epaisseur=2)
O = point(0, 0, etiquette="haut-gauche")
M' = point(1.961, -0.279, etiquette="haut-droite")
M = point(3.922, -0.558, etiquette="haut")
segment(O, M', couleur="orange", epaisseur=2)
segment(M', M, couleur="orange", epaisseur=2)
texte(1.575, 0.777, "P")
```

Sur la fenêtre, on repère $M'$ par ses coordonnées $(X\,;Z)$ : son abscisse et sa cote.

1. L'image d'un point.
   a. Montrer que $X=\dfrac{2x}{y}$ et $Z=\dfrac{2z}{y}$.
   b. À quelle condition deux points ont-ils la même image ?
2. Dessiner un cube. Sa face avant a pour sommets $A(1\,;4\,;-3)$, $B(3\,;4\,;-3)$, $C(3\,;4\,;-1)$ et $D(1\,;4\,;-1)$. Les sommets de la face arrière sont $A_1$, $B_1$, $C_1$ et $D_1$ : mêmes abscisses et mêmes cotes, mais ~y=6~.
   a. Calculer les coordonnées $(X\,;Z)$ des huit images. Quelle est la nature des images de la face avant et de la face arrière ?
   b. Quelles faces du cube l'œil voit-il ? Quel sommet lui est caché ? Dessiner le cube tel qu'il apparaît sur la fenêtre, avec ~4~ cm pour une unité.
3. Le point de fuite.
   a. Une droite passe par $M(x\,;y\,;z)$ et a pour vecteur directeur $\vec{w}\begin{pmatrix}a\\b\\c\end{pmatrix}$, avec ~b>0~. Vers quel point de la fenêtre tend l'image du point de paramètre ~t~ de cette droite, quand ~t~ tend vers $+\infty$ ? Ce point est le **point de fuite** de la direction $\vec{w}$.
   b. Quel est le point de fuite ~F~ des arêtes $[AA_1]$, $[BB_1]$, $[CC_1]$ et $[DD_1]$ ? Où sont les points de fuite des droites horizontales ?
   c. Que se passe-t-il si ~b=0~ ?
4. Où placer son œil ?
   a. Déterminer les points de fuite $V_1$ et $V_2$ des diagonales $(DC_1)$ et $(CD_1)$ de la face de dessus. Vérifier que $V_1$ est aligné avec les images de ~D~ et de $C_1$.
   b. Comparer la distance de ~F~ à $V_1$ et la distance de l'œil à la fenêtre. Un tableau est peint selon ces règles. Où faut-il placer son œil pour le regarder ?
5. Soit ~S~ le centre de la face de dessus. Montrer que son image $S'$ est l'intersection des segments $[D'C_1']$ et $[C'D_1']$. Est-elle le milieu de $[D'C_1']$ ?
6. Retrouver la profondeur. Un point du sol, d'équation ~z=-3~, a pour image le point $(X\,;Z)$, avec ~Z<0~. Exprimer ~y~, puis ~x~, en fonction de ~X~ et ~Z~. Quel point du sol a pour image $(1\,;-1)$ ? Pourrait-on le retrouver sans savoir qu'il est au sol ?

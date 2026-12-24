Dans un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$, on considère :

- le point $A$ de coordonnées $(1\,;\,3\,;\,2)$ ;
- le vecteur $\vec{u}$ de coordonnées $(1\,;\,1\,;\,0)$ ;
- la droite $d$ passant par l'origine $O$ du repère et admettant pour vecteur directeur $\vec{u}$.

Le but de cet exercice est de déterminer le point de $d$ le plus proche du point $A$ et d'étudier quelques propriétés de ce point.

On pourra s'appuyer sur la figure ci-dessous pour raisonner au fur et à mesure des questions.

```figure
fenetre: -1.7 ; 4.2 ; -3 ; 2.9
taille: grande
description: Repère de l'espace en perspective, axe des abscisses vers l'avant à gauche, axe des ordonnées vers la droite, axe des cotes vers le haut. La droite d passe par O, avec le vecteur u, et par le point M0. Le point A est en haut à droite, A' est sous A, à la verticale. Les segments [OA], [AM0], [AA'] et [M0A'] sont en trait plein ; [OA'] et la partie de l'axe des ordonnées située derrière la pyramide sont en tirets.
---
O = point(0, 0, etiquette="aucune")
A = point(2.35, 1.34, etiquette="aucune")
B = point(2.35, -0.66, etiquette="aucune")
M = point(0.7, -1.32, etiquette="aucune")
ax = segment(O, point(-1.6, -1.6246, visible=faux), couleur="noir", epaisseur=1)
ay1 = segment(point(-1.6, 0, visible=faux), O, couleur="noir", epaisseur=1)
ay2 = segment(O, point(2.35, 0, visible=faux), couleur="noir", epaisseur=1, trait="tirets")
ay3 = segment(point(2.35, 0, visible=faux), point(4.1, 0, visible=faux), couleur="noir", epaisseur=1)
az = segment(point(0, -2.95, visible=faux), point(0, 2.85, visible=faux), couleur="noir", epaisseur=1)
g1 = segment(point(2, -0.05, visible=faux), point(2, 0.05, visible=faux), couleur="noir", epaisseur=1)
g2 = segment(point(3, -0.05, visible=faux), point(3, 0.05, visible=faux), couleur="noir", epaisseur=1)
g3 = segment(point(4, -0.05, visible=faux), point(4, 0.05, visible=faux), couleur="noir", epaisseur=1)
g4 = segment(point(-0.05, 2, visible=faux), point(0.05, 2, visible=faux), couleur="noir", epaisseur=1)
d = segment(point(-1.5, 2.8286, visible=faux), point(1.55, -2.9229, visible=faux), couleur="bleu")
s1 = segment(O, A, couleur="noir")
s2 = segment(A, M, couleur="noir")
s3 = segment(A, B, couleur="noir")
s4 = segment(M, B, couleur="noir")
s5 = segment(O, B, couleur="noir", trait="tirets")
i = vecteur(O, point(-0.65, -0.66, visible=faux), couleur="noir")
j = vecteur(O, point(1, 0, visible=faux), couleur="noir")
k = vecteur(O, point(0, 1, visible=faux), couleur="noir")
u = vecteur(O, point(0.35, -0.66, visible=faux), couleur="bleu")
texte(-0.33, -0.15, "O")
texte(2.3, 1.6, "A")
texte(-0.85, -0.55, "i⃗")
texte(1, 0.3, "j⃗")
texte(-0.22, 0.75, "k⃗")
texte(0.55, -0.5, "u⃗", couleur="bleu")
texte(2.5, -0.9, "A′")
texte(0.35, -1.45, "M₀")
texte(1.75, -2.75, "d", couleur="bleu")
```

1. Déterminer une représentation paramétrique de la droite $d$.
2. Soit $t$ un nombre réel quelconque, et $M$ un point de la droite $d$, le point $M$ ayant pour coordonnées $(t\,;\,t\,;\,0)$.
   1. On note $AM$ la distance entre les points $A$ et $M$. Démontrer que :

      $$AM^2=2t^2-8t+14.$$
   2. Démontrer que le point $M_0$ de coordonnées $(2\,;\,2\,;\,0)$ est le point de la droite $d$ pour lequel la distance $AM$ est minimale. On admettra que la distance $AM$ est minimale lorsque son carré $AM^2$ est minimal.
3. Démontrer que les droites $(AM_0)$ et $d$ sont orthogonales.
4. On appelle $A'$ le projeté orthogonal du point $A$ sur le plan d'équation cartésienne $z=0$. Le point $A'$ admet donc pour coordonnées $(1\,;\,3\,;\,0)$.

   Démontrer que le point $M_0$ est le point du plan $(AA'M_0)$ le plus proche du point $O$, origine du repère.
5. Calculer le volume de la pyramide $OM_0A'A$.

   On rappelle que le volume d'une pyramide est donné par : $V=\dfrac{1}{3}\mathcal{B}h$, où $\mathcal{B}$ est l'aire d'une base et $h$ est la hauteur de la pyramide correspondant à cette base.

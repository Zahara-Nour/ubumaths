Un **triplet pythagoricien** est formé de trois entiers strictement positifs $(a\,;b\,;c)$ tels que ~a^2+b^2=c^2~. Par exemple, $(3\,;4\,;5)$ en est un. On cherche tous les autres à l'aide d'un cercle et de droites.

Dans un repère orthonormé d'origine ~O~, on note $\mathcal{C}$ le cercle de centre ~O~ et de rayon ~1~, et ~A~ le point $(-1\,;0)$. Pour tout nombre réel ~t~, la droite ~d_t~ passant par ~A~ et de pente ~t~ coupe $\mathcal{C}$ en un second point ~M_t~.

```figure
fenetre: -1.7 ; 1.7 ; -1.3 ; 1.3
axes: oui
graduations: non
taille: moyenne
description: Le cercle de centre O et de rayon 1, le point A à gauche sur l'axe des abscisses, une droite passant par A qui recoupe le cercle.
---
O = point(0, 0, etiquette="bas-droite")
cercle(O, 1, couleur="bleu", epaisseur=2)
A = point(-1, 0, etiquette="haut-gauche")
S = point(0.7817, 0.6236, etiquette="aucune")
droite(A, S, couleur="orange", epaisseur=2)
texte(0.86, 0.82, "Mₜ")
texte(1.45, 0.7, "dₜ")
```

1. Montrer que ~M_t~ a pour coordonnées $\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$.
2. On prend $t=\dfrac{p}{q}$, où ~p~ et ~q~ sont deux entiers tels que ~0<p<q~. Quel triplet pythagoricien peut-on lire sur les coordonnées de ~M_t~ ? En déduire qu'il existe une infinité de triplets pythagoriciens dont aucun n'est proportionnel à un autre.
3. Écrire une fonction Python `triplets(n)` qui renvoie la liste des triplets de la question 2) pour tous les entiers ~p~ et ~q~ tels que $1\leqslant p<q\leqslant n$. Quelle liste `triplets(4)` renvoie-t-elle ?
4. Réciproquement, soit $(a\,;b\,;c)$ un triplet pythagoricien. On lui associe le point $M\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$.
   a. Montrer que ~M~ est un point ~M_t~ pour un nombre rationnel ~t~ compris entre ~0~ et ~1~. En déduire que tout triplet pythagoricien est proportionnel à un triplet de la question 2).
   b. Trouver ~p~ et ~q~ pour le triplet $(21\,;20\,;29)$, puis pour le triplet $(119\,;120\,;169)$. Ce dernier correspond à la première ligne de la tablette babylonienne Plimpton 322, gravée vers 1800 avant notre ère.

      Source : E. Robson, « Neither Sherlock Holmes nor Babylon: A Reassessment of Plimpton 322 », Historia Mathematica, 2001.

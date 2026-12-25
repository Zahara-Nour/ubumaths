À quelle distance est l'horizon quand on regarde la mer ? On assimile la Terre à une boule de centre ~O~ et de rayon $R=6\,371$ km. L'œil est au point ~M~, à la hauteur ~h~ au-dessus de la mer. Le regard touche la mer en ~H~ : la distance à l'horizon est la longueur $MH$. On admet que la droite $(MH)$ est perpendiculaire au rayon $[OH]$, et on néglige l'effet de l'atmosphère. La figure n'est pas à l'échelle : la hauteur est très exagérée.

```figure
fenetre: -5.4 ; 6 ; -0.8 ; 7.2
taille: moyenne
description: Le haut d'un cercle de centre O et de rayon R, qui représente la Terre. Le point M est au-dessus du cercle, à la hauteur h. La droite (MH) touche le cercle en H. L'angle en H, entre (MH) et le rayon [OH], est droit.
---
O = point(0, 0, etiquette="bas")
M = point(0, 6.5, etiquette="haut")
H = point(3.195, 3.846, etiquette="droite")
arc(O, rayon=5, debut=0, fin=180, couleur="bleu", epaisseur=2)
segment(O, M, couleur="gris", epaisseur=2)
segment(O, H, couleur="gris", epaisseur=2)
segment(H, M, couleur="orange", epaisseur=2)
angle(O, H, M, marque="carre")
texte(-0.45, 2.5, "R")
texte(2.1, 1.7, "R")
texte(-0.45, 5.75, "h")
```

1. Exprimer $MH^2$ en fonction de ~h~, en kilomètres. Calculer $MH$ au centième pour un œil situé à ~2~ m de hauteur. Quel terme peut-on négliger ? On note ~x~ la hauteur de l'œil en **mètres**. En déduire que la distance à l'horizon, en km, est proche de $D(x)=3.57\sqrt{x}$.
2. Tracer la courbe de ~D~ sur $[0\,;100]$. À quelle hauteur faut-il monter pour que l'horizon soit à ~50~ km ? À au moins ~20~ km ? Et pour voir deux fois plus loin ?
3. La lampe d'un phare est à ~64~ m au-dessus de la mer. L'œil d'un marin est à ~4~ m. À la limite de la visibilité, le segment qui joint la lampe à l'œil touche la mer en un seul point. Calculer la distance entre la lampe et l'œil à cette limite. Une personne propose ~D(64+4)~ : a-t-elle raison ?
4. Un avion vole à ~10~ km d'altitude. Une station spatiale est à ~400~ km d'altitude. Pour chacun, comparer ~D(x)~ à la valeur exacte de $MH$, au kilomètre près. Dans quel cas le modèle est-il bon ?

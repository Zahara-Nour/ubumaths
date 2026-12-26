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

1. Un calcul exact. Ici, ~h~ est en kilomètres.
   a. Exprimer $OM$ en fonction de ~h~. Montrer que $MH^2=12\,742h+h^2$.
   b. Sur la plage, l'œil d'une personne est à ~2~ m de hauteur. Convertir cette hauteur en kilomètres. Calculer $MH$ au centième.
   c. Dans ce calcul, comparer $12\,742h$ et ~h^2~. Quel terme peut-on négliger ?
2. Une formule simple. On garde $MH^2\approx12\,742h$. On note ~x~ la hauteur de l'œil en **mètres**.
   a. Exprimer ~h~ en fonction de ~x~. Montrer que $MH\approx\sqrt{12.742}\times\sqrt{x}$.
   b. On pose désormais $D(x)=3.57\sqrt{x}$ pour ~x>=0~ : c'est la distance à l'horizon, en km. D'où vient le nombre ~3.57~ ? Recopier et compléter le tableau.

      | $x$ | $1$ | $4$ | $9$ | $25$ | $100$ |
      | --- | --- | --- | --- | --- | --- |
      | $D(x)$ | | | | | |

   c. Tracer la courbe de ~D~ sur $[0\,;100]$.
   d. Exprimer ~D(4x)~ en fonction de ~D(x)~. Que faut-il faire pour voir deux fois plus loin ?
3. Choisir la hauteur.
   a. À quelle hauteur faut-il monter pour que l'horizon soit à ~50~ km ? Arrondir au mètre.
   b. Résoudre l'inéquation ~D(x)>=20~. Interpréter.
4. Le phare. La lampe d'un phare est à ~64~ m au-dessus de la mer. L'œil d'un marin est à ~4~ m. À la limite de la visibilité, le segment qui joint la lampe à l'œil touche la mer en un seul point.
   a. Faire un schéma. Calculer la distance entre la lampe et l'œil à cette limite.
   b. Une personne propose de calculer ~D(64+4)~. Trouve-t-elle le même résultat ? Quelle égalité fausse a-t-elle utilisée ?
5. Le modèle est-il bon ? Un avion vole à ~10~ km d'altitude. Une station spatiale est à ~400~ km d'altitude.
   a. Pour chacun, calculer la distance à l'horizon avec la fonction ~D~, puis avec la formule exacte de la question 1) a). Arrondir au kilomètre.
   b. Pour la station, quel pourcentage de la valeur exacte l'écart représente-t-il ?
   c. Dans quel cas le modèle est-il bon ?

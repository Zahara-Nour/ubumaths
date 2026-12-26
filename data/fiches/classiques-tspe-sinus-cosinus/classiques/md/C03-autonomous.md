Le mathématicien Regiomontanus a posé ce problème au XVe siècle. Un tableau de ~3~ m de haut est accroché à un mur. Son bord inférieur ~A~ est ~1~ m au-dessus du niveau des yeux, son bord supérieur ~B~ est ~4~ m au-dessus. L'œil ~O~ est à une distance ~x~ du mur, en mètres, avec ~x>0~. Le point ~H~ est le pied de la perpendiculaire au mur passant par ~O~. On note ~\theta~ l'angle $\widehat{AOB}$, en radians. De très près ou de très loin, on voit mal le tableau. Où se placer pour que l'angle ~\theta~ soit le plus grand possible ?

```figure
fenetre: -1 ; 5.6 ; -0.8 ; 4.8
taille: moyenne
description: Vue de côté. Sur le mur vertical, de bas en haut : H au niveau des yeux, A 1 m plus haut, B 3 m au-dessus de A. Le tableau est le segment [AB]. L'œil O est à la distance x du mur, au niveau de H. L'angle θ est l'angle AOB.
---
segment(point(0, -0.6, visible=faux), point(0, 4.7, visible=faux), couleur="noir", epaisseur=2)
H = point(0, 0, etiquette="bas-gauche")
A = point(0, 1, etiquette="gauche")
B = point(0, 4, etiquette="gauche")
O = point(5, 0, etiquette="droite")
segment(A, B, couleur="bleu", epaisseur=5)
segment(H, O, couleur="noir", trait="tirets")
segment(O, A, couleur="orange", epaisseur=2)
segment(O, B, couleur="orange", epaisseur=2)
angle(O, H, A, marque="carre", couleur="noir", arcRadiusPx=10)
angle(B, O, A, couleur="rouge", arcRadiusPx=34)
texte(3.776, 0.57, "θ", couleur="rouge")
texte(-0.5, 2.5, "3 m", couleur="bleu")
texte(-0.5, 0.5, "1 m")
texte(2.5, -0.32, "x")
```

1. On rappelle que l'aire du triangle ~OAB~ est égale à $\dfrac{1}{2}\times OA\times OB\times\sin\theta$. Exprimer $\sin\theta$ en fonction de ~x~.
2. À quelle distance du mur faut-il se placer ? Donner la valeur exacte de $\sin\theta$ à cette distance, puis ~\theta~ en degrés, au dixième près.
3. Les bords du tableau sont maintenant à ~a~ et ~b~ mètres au-dessus du niveau des yeux, avec ~0<a<b~. Exprimer en fonction de ~a~ et ~b~ la meilleure distance, puis la valeur de $\sin\theta$ à cette distance.
4. Au rugby, un essai est marqué à l'extérieur des poteaux, à ~10~ m du plus proche. Les poteaux sont écartés de ~5.6~ m. Le tireur recule à partir du point où l'essai est marqué, perpendiculairement à la ligne des poteaux. De quelle distance doit-il reculer pour voir l'écart entre les poteaux sous le plus grand angle ? Donner cet angle en degrés, au dixième près.

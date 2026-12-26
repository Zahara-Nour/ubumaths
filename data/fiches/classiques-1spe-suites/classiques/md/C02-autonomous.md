Des disques de tailles différentes sont empilés sur la tige ~A~, du plus grand (en bas) au plus petit. On veut déplacer toute la pile sur la tige ~C~ en respectant deux règles : on déplace un seul disque à la fois, et on ne pose jamais un disque sur un disque plus petit.

```figure
fenetre: -2 ; 10 ; -1 ; 2.8
taille: moyenne
description: Trois tiges A, B et C ; trois disques sont empilés sur la tige A, du plus grand en bas au plus petit en haut.
---
P0 = point(0, 0, visible=faux)
P1 = point(0, 2.6, visible=faux)
segment(P0, P1, couleur="gris", epaisseur=3)
texte(0, -0.5, "A")
P2 = point(4, 0, visible=faux)
P3 = point(4, 2.6, visible=faux)
segment(P2, P3, couleur="gris", epaisseur=3)
texte(4, -0.5, "B")
P4 = point(8, 0, visible=faux)
P5 = point(8, 2.6, visible=faux)
segment(P4, P5, couleur="gris", epaisseur=3)
texte(8, -0.5, "C")
P6 = point(-1.8, 0, visible=faux)
P7 = point(9.8, 0, visible=faux)
segment(P6, P7, couleur="gris", epaisseur=3)
P8 = point(-1.5, 0, visible=faux)
P9 = point(1.5, 0, visible=faux)
P10 = point(1.5, 0.5, visible=faux)
P11 = point(-1.5, 0.5, visible=faux)
polygone(P8, P9, P10, P11, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P12 = point(-1.1, 0.6, visible=faux)
P13 = point(1.1, 0.6, visible=faux)
P14 = point(1.1, 1.1, visible=faux)
P15 = point(-1.1, 1.1, visible=faux)
polygone(P12, P13, P14, P15, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P16 = point(-0.7, 1.2, visible=faux)
P17 = point(0.7, 1.2, visible=faux)
P18 = point(0.7, 1.7, visible=faux)
P19 = point(-0.7, 1.7, visible=faux)
polygone(P16, P17, P18, P19, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
```

Pour tout entier ~n>=1~, on note ~h_n~ le nombre **minimal** de déplacements nécessaires pour déplacer une pile de ~n~ disques d'une tige à une autre.

1. Déterminer ~h_1~, ~h_2~ et ~h_3~.
2. Justifier que, pour tout entier ~n>=1~, ~h_{n+1}=2h_n+1~. On expliquera pourquoi on ne peut pas faire mieux.
3. À l'aide de la suite de terme général ~h_n+1~, exprimer ~h_n~ en fonction de ~n~.
4. On déplace un disque par seconde. Combien d'années faut-il pour une pile de ~64~ disques ? Quelle est la plus grande pile qu'on peut déplacer en une heure au plus ?

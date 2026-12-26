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

1. Les petites piles.
   a. Donner ~h_1~. Décrire les déplacements pour ~2~ disques et vérifier que ~h_2=3~.
   b. Trouver une suite de ~7~ déplacements pour ~3~ disques.
2. On dispose de ~n+1~ disques sur la tige ~A~.
   a. On déplace d'abord les ~n~ plus petits disques sur la tige ~B~. Décrire la fin de la manœuvre et montrer qu'elle demande en tout ~2h_n+1~ déplacements.
   b. Au moment où l'on déplace le plus grand disque, où se trouvent les ~n~ autres ? En déduire qu'on ne peut pas faire moins de ~2h_n+1~ déplacements.
   c. En déduire une relation entre ~h_{n+1}~ et ~h_n~, puis calculer ~h_3~, ~h_4~ et ~h_5~.
3. Pour tout entier ~n>=1~, on pose ~v_n=h_n+1~.
   a. Montrer que la suite ~(v_n)~ est géométrique. Préciser sa raison et ~v_1~.
   b. Exprimer ~v_n~ en fonction de ~n~, puis montrer que ~h_n=2^n-1~.
4. Une légende accompagne ce jeu : des moines déplacent une pile de ~64~ disques, un disque par seconde, et le monde disparaîtra quand ils auront fini. Combien d'années leur faut-il ? On prendra ~365~ jours par an.

   Source : Journal des Débats, 27 décembre 1883, à la sortie du jeu inventé par Édouard Lucas.

5. On déplace un disque par seconde pendant une heure au plus. Quel est le plus grand nombre de disques de la pile qu'on peut déplacer en entier ?

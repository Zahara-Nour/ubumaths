Une boîte fermée est un pavé droit $ABCDEFGH$, avec ~AB=6~ dm, ~BC=4~ dm et ~AE=3~ dm. Une fourmi est au sommet $A$. Elle veut aller au sommet opposé $G$ en marchant sur les faces, même celle du dessous. Quel est le plus court chemin ?

```figure
fenetre: -1.4 ; 8.4 ; -0.9 ; 5.1
taille: moyenne
description: Un pavé droit ABCDEFGH en perspective. La face avant est ABFE, la face du dessous ABCD, la face du dessus EFGH. AB = 6 dm, BC = 4 dm, AE = 3 dm. Les arêtes DA, DC et DH sont cachées. Un trajet orange va de A à un point M de l'arête EF, puis de M à G. La longueur EM est marquée x.
---
segment(point(1.2, 1.4, visible=faux), point(0, 0, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, 1.4, visible=faux), point(7.2, 1.4, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, 1.4, visible=faux), point(1.2, 4.4, visible=faux), couleur="bleu", trait="tirets")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 0, visible=faux), point(6, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 3, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6, 0, visible=faux), point(7.2, 1.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 1.4, visible=faux), point(7.2, 4.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 4.4, visible=faux), point(6, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(7.2, 4.4, visible=faux), point(1.2, 4.4, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.2, 4.4, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 0, visible=faux), point(4.4, 3, visible=faux), couleur="orange", epaisseur=2)
segment(point(4.4, 3, visible=faux), point(7.2, 4.4, visible=faux), couleur="orange", epaisseur=2)
B = point(6, 0, etiquette="bas-droite")
C = point(7.2, 1.4, etiquette="droite")
D = point(1.2, 1.4, etiquette="haut-gauche")
E = point(0, 3, etiquette="gauche")
F = point(6, 3, etiquette="bas-droite")
H = point(1.2, 4.4, etiquette="haut-gauche")
M = point(4.4, 3, etiquette="haut-gauche")
A = point(0, 0, etiquette="bas-gauche", couleur="rouge")
G = point(7.2, 4.4, etiquette="haut-droite", couleur="rouge")
texte(3, -0.45, "6 dm")
texte(6.85, 0.55, "4 dm", ancre="gauche")
texte(-0.2, 1.5, "3 dm", ancre="droite")
texte(2.1, 2.68, "x")
```

1. La fourmi passe par la face avant, puis par la face du dessus. Elle va en ligne droite de $A$ à un point $M$ de l'arête $[EF]$, puis en ligne droite de $M$ à $G$. On note ~x=EM~, en dm, et ~f(x)~ la longueur du trajet, en dm. Exprimer ~f(x)~ en fonction de ~x~. Avec la calculatrice ou un programme Python, conjecturer le minimum de ~f~ et la valeur de ~x~ où il est atteint, au centième.
2. Démontrer cette conjecture : dessiner les faces $ABFE$ et $EFGH$ à plat, attachées par l'arête $[EF]$, et chercher sur ce dessin le plus court trajet de $A$ à $G$. Donner les valeurs exactes du minimum et de ~x~.
3. On admet que le plus court chemin entre deux sommets opposés ne traverse que deux faces. Quels sont les autres passages possibles par deux faces ? Calculer la longueur du plus court trajet pour chacun, puis conclure.
4. Les arêtes d'une boîte quelconque ont pour longueurs ~a~, ~b~ et ~c~. Donner une règle qui permet de trouver tout de suite le plus court chemin entre deux sommets opposés, et la démontrer. L'appliquer à un cube d'arête ~10~ cm.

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

1. Deux premières longueurs.
   a. Calculer la longueur du trajet $A$, $B$, $C$, $G$, qui suit les arêtes.
   b. Calculer $AC^2$, puis la longueur $AG$ en ligne droite, à travers la boîte. La fourmi peut-elle suivre ce trajet ? Peut-elle trouver un trajet plus court que cette longueur ?
2. Par la face avant et la face du dessus. La fourmi va en ligne droite de $A$ à un point $M$ de l'arête $[EF]$, puis en ligne droite de $M$ à $G$. On note ~x=EM~, en dm, et ~f(x)~ la longueur du trajet, en dm.
   a. Quelles valeurs ~x~ peut-il prendre ? Montrer que $f(x)=\sqrt{x^2+9}+\sqrt{(6-x)^2+16}$.
   b. Recopier et compléter les deux tableaux, en arrondissant au centième.

      | $x$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | |

      | $x$ | $4$ | $5$ | $6$ |
      | --- | --- | --- | --- |
      | $f(x)$ | | | |

   c. Afficher la courbe de ~f~ à la calculatrice, avec des ordonnées entre ~9~ et ~11~. Quelles semblent être les variations de ~f~ ? Entre quels entiers consécutifs le minimum semble-t-il atteint ?
3. En Python. Les outils de Seconde ne permettent pas de démontrer les variations de ~f~ par le calcul. Ce programme calcule ~f(x)~ pour des valeurs de ~x~ espacées de ~0.01~ et garde la plus petite. On dit qu'il balaie l'intervalle $[0\,;6]$.

   ```python
   from math import sqrt

   def f(x):
       am = sqrt(x**2 + 9)
       mg = ......
       return am + mg

   x_min = 0
   m = f(0)
   for k in range(601):
       x = k * 0.01
       if f(x) < ......:
           m = ......
           x_min = ......
   print(x_min, m)
   ```

   a. Compléter les pointillés. Pourquoi a-t-on écrit `range(601)` ?
   b. Exécuter le programme. Quelles valeurs approchées donne-t-il ? Ce résultat est-il une preuve ?
4. La preuve : déplier la boîte. On met à plat les faces $ABFE$ et $EFGH$, en les laissant attachées par l'arête $[EF]$.
   a. Dessiner ces deux faces à plat, avec ~1~ cm pour ~1~ dm. Placer un point $M$ sur $[EF]$ et tracer le trajet de la fourmi.
   b. Sur ce dessin à plat, on note ~d~ la longueur du segment qui joint $A$ à $G$, en dm. Expliquer pourquoi ~f(x)>=d~. Calculer la valeur exacte de ~d~.
   c. Où faut-il placer $M$ pour que ~f(x)=d~ ? Calculer la valeur exacte de ~x~ à l'aide du théorème de Thalès. Comparer avec la question 3).
5. Les autres passages. On admet que le plus court chemin entre deux sommets opposés ne traverse que deux faces.
   a. La fourmi peut passer par la face avant, puis par la face de droite $BCGF$. Dessiner ces deux faces à plat et calculer la longueur du plus court trajet.
   b. Faire de même avec la face de gauche $ADHE$, puis la face du dessus.
   c. Il reste trois passages : dessous puis arrière, dessous puis droite, gauche puis arrière. Expliquer pourquoi ils donnent les mêmes longueurs. Quelle est la longueur du plus court chemin de $A$ à $G$ ?
6. Une boîte quelconque. Ses arêtes ont pour longueurs ~a~, ~b~ et ~c~.
   a. On déplie deux faces autour d'une arête de longueur ~a~. Montrer que le carré de la longueur du plus court trajet est ~a^2+b^2+c^2+2bc~.
   b. En déduire quelles arêtes il faut ajouter pour avoir le plus court chemin. Vérifier cette règle avec les trois longueurs de la boîte ~6~, ~4~, ~3~.
   c. La fourmi marche sur un cube d'arête ~10~ cm. Calculer la longueur du plus court chemin entre deux sommets opposés. Par quel point de l'arête passe-t-il ? Comparer avec le trajet le long des arêtes.

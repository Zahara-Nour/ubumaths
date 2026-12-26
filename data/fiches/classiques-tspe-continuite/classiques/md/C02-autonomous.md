L'équateur est un cercle. On repère chacun de ses points par un angle ~x~ en radians, avec $x\in[0\,;2\pi]$. À un instant fixé, on note ~T(x)~ la température, en degrés Celsius, au point repéré par ~x~. Les angles ~0~ et $2\pi$ repèrent le même point, donc $T(0)=T(2\pi)$. On suppose que la fonction ~T~ est continue sur $[0\,;2\pi]$. Existe-t-il deux points diamétralement opposés où il fait exactement la même température ?

```figure
fenetre: -1.6 ; 1.6 ; -1.25 ; 1.25
taille: moyenne
description: L'équateur, vu comme un cercle de centre O. Le point repéré par 0 est à droite. Le point repéré par l'angle x et le point diamétralement opposé, repéré par x + π, sont aux deux bouts d'un diamètre.
---
O = point(0, 0, etiquette="bas-droite")
cercle(O, 1, couleur="bleu", epaisseur=2)
Z = point(1, 0, etiquette="aucune")
X = point(0.7660, 0.6428, etiquette="aucune", couleur="orange")
Y = point(-0.7660, -0.6428, etiquette="aucune", couleur="orange")
segment(O, Z, couleur="noir", trait="tirets")
segment(X, Y, couleur="orange")
arc(O, rayon=0.3, debut=0, fin=40, couleur="noir")
texte(0.42, 0.15, "x")
texte(1.13, 0, "0")
texte(0.90, 0.75, "x")
texte(-1.05, -0.75, "x + π")
```

1. Démontrer qu'il existe toujours deux points opposés de l'équateur à la même température. On pourra comparer les températures aux points repérés par ~x~ et par $x+\pi$.
2. Un exemple. On suppose dans cette question que, pour tout ~x~ de $[0\,;2\pi]$ :

   $$T(x)=26+3\cos(x)+2\sin(2x)$$

   On admet que les fonctions cosinus et sinus sont continues sur $\mathbb{R}$, donc que ~T~ est continue. Déterminer toutes les paires de points opposés à la même température. Pour une autre fonction ~T~, peut-il y avoir plusieurs paires ?

3. Montrer par un exemple que le résultat de la question 1) peut être faux si ~T~ n'est pas continue.
4. ~T~ est de nouveau une fonction continue quelconque, avec $T(0)=T(2\pi)$. On prolonge ~T~ à tous les réels en posant $T(x+2\pi)=T(x)$ pour tout réel ~x~, et on admet que la fonction obtenue est continue sur $\mathbb{R}$. Démontrer qu'il existe deux points de l'équateur, séparés d'un quart de tour, où il fait la même température. On pourra calculer la somme des quatre écarts de température rencontrés en faisant le tour de l'équateur par quarts de tour.

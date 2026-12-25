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

1. Mettre en équation. Pour tout ~x~ de $[0\,;\pi]$, on pose $g(x)=T(x+\pi)-T(x)$.
   a. Que signifie l'égalité ~g(x)=0~ ? Justifier que ~g~ est continue sur $[0\,;\pi]$.
   b. Exprimer ~g(0)~ et $g(\pi)$ à l'aide de ~T(0)~ et de $T(\pi)$. En déduire que $g(\pi)=-g(0)$.
   c. Démontrer qu'il existe toujours deux points opposés de l'équateur à la même température.
2. Un exemple. On suppose dans cette question que, pour tout ~x~ de $[0\,;2\pi]$ :

   $$T(x)=26+3\cos(x)+2\sin(2x)$$

   On admet que les fonctions cosinus et sinus sont continues sur $\mathbb{R}$, donc que ~T~ est continue.
   a. Montrer que, pour tout ~x~ de $[0\,;\pi]$, $g(x)=-6\cos(x)$.
   b. Déterminer toutes les paires de points opposés à la même température, et donner cette température.
   c. Pour une autre fonction ~T~, peut-il y avoir plusieurs paires ? Donner un exemple.
3. Le rôle de la continuité. On suppose dans cette question que ~T(x)=20~ si $0\leqslant x<\pi$, que ~T(x)=30~ si $\pi\leqslant x<2\pi$, et que $T(2\pi)=20$.
   a. En quel réel de $]0\,;2\pi[$ la fonction ~T~ n'est-elle pas continue ? Justifier.
   b. Calculer ~g(x)~ pour $0\leqslant x<\pi$, puis $g(\pi)$. Existe-t-il deux points opposés à la même température ? Pourquoi n'est-ce pas en contradiction avec la question 1) c) ?
4. Un quart de tour. ~T~ est de nouveau une fonction continue quelconque, avec $T(0)=T(2\pi)$. On prolonge ~T~ à tous les réels en posant $T(x+2\pi)=T(x)$ pour tout réel ~x~, et on admet que la fonction obtenue est continue sur $\mathbb{R}$. Pour tout réel ~x~, on pose $q(x)=T\left(x+\dfrac{\pi}{2}\right)-T(x)$.
   a. Pourquoi est-il naturel de poser $T(x+2\pi)=T(x)$ ?
   b. Montrer que $q(0)+q\left(\dfrac{\pi}{2}\right)+q(\pi)+q\left(\dfrac{3\pi}{2}\right)=0$.
   c. Ces quatre nombres peuvent-ils être tous strictement positifs ? tous strictement négatifs ?
   d. Démontrer qu'il existe deux points de l'équateur, séparés d'un quart de tour, où il fait la même température.

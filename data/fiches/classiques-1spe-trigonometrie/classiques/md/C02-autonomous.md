Les diagonales d'un pentagone régulier forment une étoile à cinq branches, que la tradition associe aux pythagoriciens. Elles donnent aussi la valeur exacte de $\cos 36^\circ$. On considère un pentagone régulier ~ABCDE~ de côté ~1~. Ses diagonales ont toutes la même longueur : on pose ~x=AC=AD~.

Source : Lucien de Samosate, Sur une faute commise en saluant.

```figure
fenetre: -4 ; 4 ; -3.5 ; 4.1
taille: moyenne
description: Un pentagone régulier ABCDE et ses deux diagonales issues de A, [AC] et [AD].
---
A = point(0, 3.403, etiquette="haut")
B = point(-3.236, 1.051, etiquette="gauche")
C = point(-2, -2.753, etiquette="bas-gauche")
D = point(2, -2.753, etiquette="bas-droite")
E = point(3.236, 1.051, etiquette="droite")
polygone(A, B, C, D, E, couleur="bleu", epaisseur=2)
segment(A, C, couleur="orange", epaisseur=2)
segment(A, D, couleur="orange", epaisseur=2)
```

1. Montrer que chaque angle du pentagone mesure $108^\circ$, puis calculer les angles du triangle ~ACD~.
2. La bissectrice de l'angle $\widehat{ACD}$ coupe $[AD]$ en ~F~. À l'aide de triangles isocèles et de triangles semblables, montrer que ~x^2-x-1=0~, puis calculer ~x~.
3. Déterminer les valeurs exactes de $\cos\dfrac{\pi}{5}$, $\cos\dfrac{2\pi}{5}$ et $\cos\dfrac{4\pi}{5}$. On pourra tracer une hauteur dans les triangles isocèles ~ACF~ et ~ACD~.
4. Dans le repère orthonormé $(O\,;I,J)$, on place $K\left(-\dfrac{1}{2}\,;0\right)$. Le cercle de centre ~K~ passant par ~J~ coupe la demi-droite $[OI)$ en ~P~. Montrer que la médiatrice de $[OP]$ coupe le cercle trigonométrique en deux sommets du pentagone régulier dont ~I~ est un sommet et ~O~ le centre. En déduire une construction de ce pentagone à la règle et au compas.

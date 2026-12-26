Les diagonales d'un pentagone régulier forment une étoile à cinq branches, que la tradition associe aux pythagoriciens. Elles donnent aussi la valeur exacte de $\cos 36^\circ$. On considère un pentagone régulier ~ABCDE~ de côté ~1~, inscrit dans un cercle de centre ~O~. Ses diagonales ont toutes la même longueur : on pose ~x=AC=AD~. La bissectrice de l'angle $\widehat{ACD}$ coupe $[AD]$ en ~F~.

Source : Lucien de Samosate, Sur une faute commise en saluant.

```figure
fenetre: -4 ; 4 ; -3.5 ; 4.1
taille: moyenne
description: Un pentagone régulier ABCDE et ses deux diagonales issues de A, [AC] et [AD]. La bissectrice de l'angle en C du triangle ACD, en tirets, coupe [AD] en F.
---
A = point(0, 3.403, etiquette="haut")
B = point(-3.236, 1.051, etiquette="gauche")
C = point(-2, -2.753, etiquette="bas-gauche")
D = point(2, -2.753, etiquette="bas-droite")
E = point(3.236, 1.051, etiquette="droite")
polygone(A, B, C, D, E, couleur="bleu", epaisseur=2)
segment(A, C, couleur="orange", epaisseur=2)
segment(A, D, couleur="orange", epaisseur=2)
F = point(1.236, -0.402, etiquette="droite")
segment(C, F, couleur="rouge", trait="tirets", epaisseur=2)
angle(D, C, F, couleur="rouge", arcRadiusPx=22)
angle(F, C, A, couleur="rouge", arcRadiusPx=28)
```

1. Les angles, en degrés.
   a. Calculer l'angle $\widehat{AOB}$. En déduire que chaque angle du pentagone, par exemple $\widehat{BAE}$, mesure $108^\circ$.
   b. Calculer les angles à la base du triangle ~ABC~, isocèle en ~B~. En déduire que $\widehat{CAD}=36^\circ$.
   c. Calculer les deux autres angles du triangle ~ACD~.
2. La longueur de la diagonale.
   a. Montrer que les triangles ~ACF~ et ~CDF~ sont isocèles. En déduire que ~CF=FA=1~ et ~FD=x-1~.
   b. Montrer que les triangles ~ACD~ et ~CDF~ sont semblables. En déduire que ~x^2-x-1=0~.
   c. Calculer la valeur exacte de ~x~.
3. Les valeurs exactes.
   a. Dans le triangle ~ACF~, on trace la hauteur issue de ~F~. Montrer que $\cos\dfrac{\pi}{5}=\dfrac{1+\sqrt{5}}{4}$.
   b. Dans le triangle ~ACD~, on trace la hauteur issue de ~A~. Montrer que $\cos\dfrac{2\pi}{5}=\dfrac{\sqrt{5}-1}{4}$.
   c. Montrer que $\sin\dfrac{\pi}{5}=\dfrac{\sqrt{10-2\sqrt{5}}}{4}$.
4. Les points images de ~0~, $\dfrac{2\pi}{5}$, $\dfrac{4\pi}{5}$, $\dfrac{6\pi}{5}$ et $\dfrac{8\pi}{5}$ sur le cercle trigonométrique sont les sommets d'un pentagone régulier.
   a. Déterminer les abscisses exactes de ces cinq points, puis leur somme.
   b. Calculer le côté de ce pentagone : valeur exacte, puis arrondi au millième.
5. Construire ce pentagone à la règle et au compas. Dans le repère orthonormé $(O\,;I,J)$, on place $K\left(-\dfrac{1}{2}\,;0\right)$. Le cercle de centre ~K~ passant par ~J~ coupe la demi-droite $[OI)$ en ~P~.
   a. Calculer ~KJ~, puis l'abscisse de ~P~.
   b. Montrer que la médiatrice de $[OP]$ coupe le cercle trigonométrique aux points images de $\dfrac{2\pi}{5}$ et de $-\dfrac{2\pi}{5}$. Comment terminer la construction ?

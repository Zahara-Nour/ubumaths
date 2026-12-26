En 1615, dans un livre sur les tonneaux de vin, Kepler cherche le plus grand cylindre que l'on peut placer dans une sphère. On étudie d'abord une sphère de centre ~O~ et de rayon ~6~ cm. Les deux bases du cylindre ont leur bord sur la sphère. On note ~x~ sa hauteur et ~r~ le rayon de ses bases, en centimètres. La figure est une coupe par un plan contenant l'axe du cylindre.

Source : J. Kepler, Nova stereometria doliorum vinariorum, 1615.

```figure
fenetre: -8.8 ; 6.6 ; -6.4 ; 6.4
taille: moyenne
description: Coupe de la sphère et du cylindre par un plan contenant l'axe du cylindre : un cercle de centre O et un rectangle dont les quatre sommets sont sur le cercle. H est le centre d'une base, A un sommet du rectangle ; le triangle OHA est colorié.
---
O = point(0, 0, etiquette="bas")
H = point(0, 4.5, etiquette="haut")
A = point(3.968, 4.5, etiquette="haut-droite")
B = point(-3.968, 4.5, visible=faux)
C = point(-3.968, -4.5, visible=faux)
D = point(3.968, -4.5, visible=faux)
cercle(O, 6, couleur="noir")
polygone(O, H, A, couleur="orange", remplissage="orange", opacite_fond=0.3)
polygone(A, B, C, D, couleur="bleu", epaisseur=2)
angle(O, H, A, marque="carre", couleur="orange")
B1 = point(-7.2, 4.5, visible=faux)
C1 = point(-7.2, -4.5, visible=faux)
segment(B, B1, couleur="gris", trait="pointilles")
segment(C, C1, couleur="gris", trait="pointilles")
segment(B1, C1, couleur="noir")
segment(B1, point(-7.45, 3.9, visible=faux), couleur="noir")
segment(B1, point(-6.95, 3.9, visible=faux), couleur="noir")
segment(C1, point(-7.45, -3.9, visible=faux), couleur="noir")
segment(C1, point(-6.95, -3.9, visible=faux), couleur="noir")
texte(-7.9, 0, "x")
texte(1.9, 3.8, "r")
texte(2.6, 1.8, "6")
```

1. Le rayon des bases.
   a. Entre quelles valeurs la hauteur ~x~ peut-elle varier ?
   b. Exprimer ~OH~ en fonction de ~x~, puis montrer que $r^2=36-\dfrac{x^2}{4}$.
2. En déduire que le volume du cylindre, en centimètres cubes, est :

   $$V(x)=\pi\left(36x-\dfrac{x^3}{4}\right)$$

3. Le volume maximal.
   a. Calculer $V'(x)$.
   b. Montrer que $V'(x)=\dfrac{3\pi}{4}(48-x^2)$ et étudier son signe sur $]0\,;12[$.
   c. Dresser le tableau de variations de ~V~. Pour quelle hauteur le volume est-il maximal ?
4. Les dimensions du plus grand cylindre.
   a. Calculer la valeur exacte de son rayon et de son volume. Donner l'arrondi au centième de ses dimensions et l'arrondi au dixième de son volume.
   b. Quelle part du volume de la sphère occupe-t-il ? Donner la valeur exacte, puis l'arrondi à ~0.1~ % près.
   c. Montrer que son diamètre est égal à $\sqrt{2}$ fois sa hauteur.
5. Soit ~R~ un nombre strictement positif. La sphère a maintenant pour rayon ~R~.
   a. Montrer que le volume du cylindre de hauteur ~x~ est $V(x)=\pi\left(R^2x-\dfrac{x^3}{4}\right)$, avec ~0<x<2R~.
   b. Pour quelle hauteur ce volume est-il maximal ?
   c. Les résultats des questions 4) b) et 4) c) changent-ils ?

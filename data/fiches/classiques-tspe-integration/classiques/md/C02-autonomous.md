Pour calculer le volume d'un solide, coupons-le en tranches minces, perpendiculaires à un axe vertical. À la hauteur ~z~, une tranche d'épaisseur très petite $\Delta z$ a pour volume à peu près $S(z)\times\Delta z$, où $S(z)$ est l'aire de la section du solide. Comme pour les rectangles sous une courbe, on admet que le volume du solide entre les hauteurs ~a~ et ~b~ est :

$$\displaystyle\int_a^b S(z)\,\mathrm{d}z$$

La figure montre une boule de centre ~O~ et de rayon ~R~, avec ~R>0~, coupée par un plan vertical passant par ~O~. La hauteur ~z~ se mesure à partir de ~O~ : elle va de $-R$ à ~R~.

```figure
fenetre: -3.6 ; 3.6 ; -2.6 ; 2.6
taille: moyenne
description: La boule coupée par un plan vertical passant par son centre O : un cercle de rayon R. À la hauteur z, la section est vue de profil, comme une corde horizontale. Un triangle rectangle a pour côtés la hauteur z, la moitié de cette corde et, pour hypoténuse, un rayon R.
---
O = point(0, 0, etiquette="bas-gauche")
K = point(0, 1.2, visible=faux)
M = point(1.6, 1.2, visible=faux)
N = point(-1.6, 1.2, visible=faux)
cercle(O, rayon=2, couleur="bleu", epaisseur=2)
segment(point(0, -2.5, visible=faux), point(0, 2.5, visible=faux), couleur="gris", trait="tirets")
segment(point(-2, 0, visible=faux), point(2, 0, visible=faux), couleur="gris", trait="tirets")
segment(N, M, couleur="orange", epaisseur=3)
segment(O, K, couleur="noir", epaisseur=2)
segment(O, M, couleur="noir", epaisseur=2)
angle(O, K, M, marque="carre", couleur="noir", arcRadiusPx=10)
texte(-0.2, 0.6, "z")
texte(1, 0.48, "R")
texte(-1.85, 1.55, "section", couleur="orange", ancre="droite")
```

1. Exprimer l'aire de la section de la boule à la hauteur ~z~. Retrouver le volume de la boule.
2. Un bol a la forme d'une demi-boule de rayon ~15~ cm. On y verse de l'eau jusqu'à la hauteur ~h~, en cm, mesurée depuis le fond, avec $0\leqslant h\leqslant15$.
   a. Montrer que le volume d'eau, en cm³, est $\dfrac{\pi h^2(45-h)}{3}$.
   b. Démontrer qu'une seule hauteur remplit le bol à la moitié de sa contenance. En donner l'arrondi au centième.
3. On perce la boule de rayon ~R~ de part en part, le long de l'axe vertical passant par ~O~, d'un trou cylindrique. Il reste un anneau, compris entre les hauteurs $-\dfrac{H}{2}$ et $\dfrac{H}{2}$, avec $0<H<2R$. Calculer son volume. On perce une orange et la Terre, supposée sphérique, de sorte que les deux anneaux aient la même hauteur : lequel a le plus grand volume ?

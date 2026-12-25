Pour calculer le volume d'un solide, coupons-le en tranches minces, perpendiculaires à un axe vertical. À la hauteur ~z~, une tranche d'épaisseur très petite $\Delta z$ a pour volume à peu près $S(z)\times\Delta z$, où $S(z)$ est l'aire de la section du solide. Comme pour les rectangles sous une courbe, on admet que le volume du solide entre les hauteurs ~a~ et ~b~ est :

$$\displaystyle\int_a^b S(z)\,\mathrm{d}z$$

On étudie une boule de centre ~O~ et de rayon ~R~, avec ~R>0~. La hauteur ~z~ se mesure à partir de ~O~ : elle va de $-R$ à ~R~. La figure montre la boule coupée par un plan vertical passant par ~O~.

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

1. Le volume de la boule.
   a. À la hauteur ~z~, la section est un disque. Exprimer son rayon, puis montrer que $S(z)=\pi(R^2-z^2)$.
   b. En déduire que le volume de la boule est $\dfrac{4}{3}\pi R^3$.
2. Le cylindre d'Archimède. Un cylindre de rayon ~R~ et de hauteur ~R~ est posé sur le plan de hauteur ~0~ ; sa base a pour centre ~O~. On lui retire le cône de sommet ~O~ dont la base est la face supérieure du cylindre.
   a. Soit ~z~ un réel de $[0\,;R]$. Montrer que la section du cône à la hauteur ~z~ est un disque de rayon ~z~. En déduire que le solide restant et la demi-boule supérieure ont des sections de même aire.
   b. En déduire, sans calculer d'autre intégrale, le volume du solide restant, puis celui du cône.
   c. La boule tient exactement dans un cylindre de rayon ~R~ et de hauteur $2R$. Quelle fraction de ce cylindre occupe-t-elle ?
3. Une calotte. On garde la partie de la boule située entre les hauteurs $R-h$ et ~R~, avec $0\leqslant h\leqslant2R$ : c'est une calotte de hauteur ~h~.
   a. Montrer que son volume est $V(h)=\dfrac{\pi h^2(3R-h)}{3}$.
   b. Contrôler cette formule pour ~h=R~ et pour $h=2R$.
4. Un bol a la forme d'une demi-boule de rayon ~15~ cm. L'eau qu'il contient forme une calotte.
   a. Calculer la contenance du bol en cm³ (valeur exacte), puis en litres, au centième près.
   b. On remplit le bol à la moitié de sa contenance. Montrer que la hauteur ~h~ de l'eau, en cm, vérifie $45h^2-h^3=3\,375$. Démontrer que cette équation a une seule solution dans $[0\,;15]$. En donner l'arrondi au centième.
   c. Si l'eau monte à mi-hauteur, à ~7.5~ cm, quelle fraction de la contenance a-t-on versée ?
5. La boule percée. On perce la boule de part en part, le long de l'axe vertical passant par ~O~, d'un trou cylindrique. Il reste un anneau, compris entre les hauteurs $-\dfrac{H}{2}$ et $\dfrac{H}{2}$, avec $0<H<2R$ : sa hauteur est ~H~.
   a. Montrer que le rayon du trou est $\sqrt{R^2-\dfrac{H^2}{4}}$, puis que l'aire de la section de l'anneau à la hauteur ~z~ est $\pi\left(\dfrac{H^2}{4}-z^2\right)$.
   b. Calculer le volume de l'anneau. On perce une orange et la Terre, supposée sphérique, de sorte que les deux anneaux aient ~6~ cm de haut. Lequel a le plus grand volume ?

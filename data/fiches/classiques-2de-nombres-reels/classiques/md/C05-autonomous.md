Avec une règle non graduée et un compas, on peut construire la racine carrée de n'importe quelle longueur. Soit ~a~ un nombre strictement positif.

On trace un segment $[BC]$ de longueur ~1+a~ et on place sur ce segment le point ~H~ tel que ~BH=1~ et ~HC=a~. On trace un demi-cercle de diamètre $[BC]$, dont le centre ~I~ est le milieu de $[BC]$. La perpendiculaire à la droite $(BC)$ passant par ~H~ coupe ce demi-cercle en ~A~.

```figure
fenetre: -0.5 ; 3.9 ; -0.8 ; 2.1
taille: moyenne
description: Un demi-cercle de diamètre BC et de centre I. Le point H de BC est à la distance 1 de B et à la distance a de C. La perpendiculaire à BC en H coupe le demi-cercle en A.
---
B = point(0, 0, etiquette="bas-gauche")
C = point(3.4, 0, etiquette="bas-droite")
H = point(1, 0, etiquette="bas")
I = point(1.7, 0, etiquette="bas")
A = point(1, 1.549, etiquette="haut")
segment(B, C, couleur="noir", epaisseur=2)
arc(I, rayon=1.7, debut=0, fin=180, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
angle(C, H, A, marque="carre", couleur="orange")

segment(point(0, -0.45, visible=faux), point(1, -0.45, visible=faux), couleur="gris")
segment(point(1, -0.45, visible=faux), point(3.4, -0.45, visible=faux), couleur="gris")
segment(point(0, -0.51, visible=faux), point(0, -0.39, visible=faux), couleur="gris")
segment(point(1, -0.51, visible=faux), point(1, -0.39, visible=faux), couleur="gris")
segment(point(3.4, -0.51, visible=faux), point(3.4, -0.39, visible=faux), couleur="gris")
texte(0.5, -0.63, "1")
texte(2.2, -0.63, "a")
```

**Rappels.** Pour placer le milieu d'un segment, on trace sa médiatrice : deux arcs de même rayon, centrés aux extrémités, se coupent en deux points de cette droite. Pour tracer la perpendiculaire en ~H~, on place au compas deux points de la droite à égale distance de ~H~, puis on trace la médiatrice du segment qu'ils forment.

1. Faire la construction pour ~a=3~, en prenant ~2~ cm pour unité. Démontrer ensuite que, pour tout nombre ~a~ strictement positif, $AH=\sqrt{a}$.
2. Construire un carré qui a la même aire qu'un rectangle de ~2~ cm sur ~6~ cm. Justifier la construction et donner la valeur exacte du côté de ce carré.
3. À partir d'un segment de longueur ~1~, expliquer comment construire un segment de longueur $\dfrac{1+\sqrt{5}}{2}$, puis un segment de longueur $\sqrt{\sqrt{2}}$.
4. À partir d'un segment de longueur ~1~, lesquelles des longueurs $\sqrt{2}$, $\dfrac{1}{3}$ et $\sqrt{1+\sqrt{3}}$ sait-on construire à la règle non graduée et au compas ? Expliquer.

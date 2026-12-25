Avec une règle non graduée et un compas, on peut construire la racine carrée de n'importe quelle longueur. Soit ~a~ un nombre strictement positif.

On trace un segment $[BC]$ de longueur ~1+a~ et on place sur ce segment le point ~H~ tel que ~BH=1~ et ~HC=a~. On note ~I~ le milieu de $[BC]$. On trace un demi-cercle de diamètre $[BC]$. La perpendiculaire à la droite $(BC)$ passant par ~H~ coupe ce demi-cercle en ~A~.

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

**Rappels.** Pour placer le milieu de $[BC]$, on trace deux arcs de même rayon, l'un de centre ~B~, l'autre de centre ~C~, qui se coupent de part et d'autre du segment. La droite qui joint ces deux points est la médiatrice de $[BC]$. Pour tracer la perpendiculaire en ~H~, on place au compas deux points de la droite à égale distance de ~H~, puis on trace la médiatrice du segment qu'ils forment.

1. Faire la construction pour ~a=3~, en prenant ~2~ cm pour unité. Mesurer $[AH]$ et donner sa longueur dans l'unité choisie. Quelle valeur exacte peut-on conjecturer ?
2. Une preuve. On note ~h=AH~.
   a. Pourquoi le triangle ~ABC~ est-il rectangle en ~A~ ?
   b. Exprimer ~AB^2~ et ~AC^2~ en fonction de ~a~ et ~h~.
   c. En déduire que ~h^2=a~, puis que $AH=\sqrt{a}$.
3. Une autre preuve, sans utiliser l'angle droit en ~A~.
   a. Exprimer ~IA~ en fonction de ~a~. Montrer que $IH=\dfrac{|a-1|}{2}$.
   b. On suppose que $a\neq1$. Retrouver l'égalité ~h^2=a~ dans le triangle ~IAH~. Que se passe-t-il lorsque ~a=1~ ?
4. Les nombres entre ~0~ et ~1~.
   a. Quelle longueur ~AH~ obtient-on pour $a=\dfrac{1}{4}$ ? La comparer à ~a~.
   b. Démontrer que si ~0<a<1~, alors $\sqrt{a}>a$.
5. Du rectangle au carré. On fait la même construction avec ~BH=p~ et ~HC=q~, où ~p~ et ~q~ sont strictement positifs.
   a. Montrer que ~AH^2=pq~. Que peut-on dire du carré de côté $[AH]$ et du rectangle de côtés ~p~ et ~q~ ?
   b. Donner le côté du carré qui a la même aire qu'un rectangle de ~2~ sur ~8~, puis de ~3~ sur ~5~.
6. Enchaîner les constructions, à partir d'un segment de longueur ~1~.
   a. Expliquer comment construire un segment dont la longueur ~x~ vérifie ~x^4=2~. Donner une valeur approchée de ~x~ au centième.
   b. Expliquer comment construire un segment de longueur $\dfrac{1+\sqrt{5}}{2}$.

Une boule de rayon ~1~ dm flotte sur l'eau. Quelle hauteur de la boule est sous l'eau ?

Un décimètre cube de la matière de la boule a une masse de ~d~ kg, avec ~d>0~ ; un décimètre cube d'eau a une masse de ~1~ kg. D'après le **principe d'Archimède**, un objet qui flotte déplace une masse d'eau égale à sa propre masse. L'eau déplacée occupe le volume de la partie de l'objet qui est sous l'eau. Un objet trop lourd pour déplacer assez d'eau coule.

```figure
fenetre: -2.1 ; 2.1 ; -1.95 ; 0.8
taille: petite
description: Vue de côté d'une boule qui flotte. Le niveau de l'eau est un trait horizontal. La hauteur h va du point le plus bas de la boule au niveau de l'eau.
---
E = polygone(point(-2, 0, visible=faux), point(2, 0, visible=faux), point(2, -1.85, visible=faux), point(-2, -1.85, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.12)
segment(point(-2, 0, visible=faux), point(2, 0, visible=faux), couleur="bleu", epaisseur=2)
cercle(point(0, -0.5, visible=faux), 1, couleur="orange", epaisseur=2)
segment(point(0, -1.5, visible=faux), point(1.35, -1.5, visible=faux), couleur="noir", trait="tirets")
segment(point(1.25, 0, visible=faux), point(1.25, -1.5, visible=faux), couleur="noir", epaisseur=2)
texte(1.45, -0.8, "h", couleur="noir")
```

On note ~h~ la hauteur, en décimètres, de la partie sous l'eau, avec $h\in[0\,;2]$. La figure montre la boule de côté ; la position dessinée n'est pas la vraie. On admet que, pour une boule de rayon ~R~ dm, le volume de la partie sous l'eau est $\dfrac{\pi h^2(3R-h)}{3}$ dm³. On rappelle que la boule entière a pour volume $\dfrac{4}{3}\pi R^3$ dm³.

1. La boule a un rayon de ~1~ dm. Montrer que, si elle flotte, alors ~h^2(3-h)=4d~. Déterminer, selon ~d~, le nombre de solutions de cette équation dans $[0\,;2]$, et interpréter.
2. La boule est en pin : ~d=0.6~. Déterminer la hauteur sous l'eau, au millimètre près.
3. On pose ~f(h)=h^2(3-h)~. Comparer ~f(2-h)~ et ~f(h)~. Que peut-on en déduire pour deux boules de rayon ~1~ dm, l'une de masse ~d~ kg par décimètre cube et l'autre de masse ~1-d~ kg par décimètre cube, avec ~0<d<1~ ? Donner la hauteur sous l'eau d'une boule pour laquelle ~d=0.4~.
4. La boule a maintenant un rayon de ~R~ dm. Montrer que la proportion de la hauteur qui est sous l'eau ne dépend pas de ~R~. On pourra poser ~h=xR~. Quelle hauteur d'une boule de pin de ~50~ cm de rayon est sous l'eau, au centimètre près ?

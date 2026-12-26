Dans un pont suspendu, la route s'appelle le **tablier**. Des câbles verticaux, les **suspentes**, l'accrochent à un grand câble porteur, tendu entre deux pylônes. Le tablier est bien plus lourd que les câbles et son poids est réparti régulièrement : les physiciens montrent que le câble porteur a alors la forme d'une parabole.

On étudie un pont **imaginaire**. Ses pylônes sont distants de ~400~ m. En haut des pylônes, le câble est à ~45~ m au-dessus du tablier. Au milieu du pont, à son point le plus bas, il est à ~5~ m au-dessus du tablier. Sur la figure, les hauteurs sont agrandies.

```figure
fenetre: -23 ; 27 ; -6.2 ; 26
taille: grande
description: Un pont suspendu vu de face. Le tablier est horizontal. Les deux pylônes sont distants de 400 m. Le câble porteur part du haut d'un pylône, à 45 m au-dessus du tablier, descend jusqu'à 5 m au-dessus du tablier au milieu du pont, puis remonte jusqu'en haut de l'autre pylône. Sept suspentes verticales relient le câble au tablier. L'origine O du repère est sur le tablier, sous le point le plus bas du câble.
---
segment(point(-15, 0, visible=faux), point(-15, 13.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(-10, 0, visible=faux), point(-10, 7.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(-5, 0, visible=faux), point(-5, 3.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(0, 2.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(5, 0, visible=faux), point(5, 3.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(10, 0, visible=faux), point(10, 7.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(15, 0, visible=faux), point(15, 13.75, visible=faux), couleur="orange", epaisseur=1.5)
pour i de -20 a 19:
    segment(point(i, 0.05*i*i+2.5, visible=faux), point(i+1, 0.05*(i+1)*(i+1)+2.5, visible=faux), couleur="bleu", epaisseur=2.5)
segment(point(-20, -2, visible=faux), point(-20, 22.5, visible=faux), couleur="noir", epaisseur=3)
segment(point(20, -2, visible=faux), point(20, 22.5, visible=faux), couleur="noir", epaisseur=3)
segment(point(-22.5, 0, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(25.2, 0.45, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(25.2, -0.45, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(0, 2.5, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(-0.45, 24.2, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(0.45, 24.2, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(-20, -3.6, visible=faux), point(20, -3.6, visible=faux), couleur="gris", epaisseur=1)
segment(point(-20, -3.95, visible=faux), point(-20, -3.25, visible=faux), couleur="gris", epaisseur=1)
segment(point(20, -3.95, visible=faux), point(20, -3.25, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.4, 0, visible=faux), point(21.4, 22.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.049999999999997, 0, visible=faux), point(21.75, 0, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.049999999999997, 22.5, visible=faux), point(21.75, 22.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.9, 0, visible=faux), point(0.9, 2.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.55, 0, visible=faux), point(1.25, 0, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.55, 2.5, visible=faux), point(1.25, 2.5, visible=faux), couleur="gris", epaisseur=1)
texte(0, -5, "400 m")
texte(24.4, 11, "45 m")
texte(3, 1.1, "5 m")
texte(-1.1, -1.4, "O")
texte(26, -1.6, "x")
texte(-1.4, 24.5, "y")
```

On se place dans le repère de la figure. Son origine $O$ est sur le tablier, sous le point le plus bas du câble. L'axe des abscisses suit le tablier. On note ~f(x)~ la hauteur du câble au-dessus du tablier, en mètres, à l'abscisse ~x~, avec ~x~ dans $[-200\,;200]$.

1. Trouver la fonction.
   a. Voici trois formes possibles : $ax^2$, $ax^2+c$ et $a(x-x_1)(x-x_2)$. Laquelle convient pour ~f(x)~ ? Justifier avec l'axe de symétrie et le sommet de la parabole, puis donner la valeur de ~c~.
   b. Que vaut ~f(200)~ ? En déduire que ~f(x)=0.001x^2+5~.
   c. Dresser le tableau de variation de ~f~ sur $[-200\,;200]$.
2. Les suspentes. On pose une suspente tous les ~50~ m, de ~x=-150~ à ~x=150~. Il y en a donc ~7~.
   a. Calculer ~f(0)~, ~f(50)~, ~f(100)~ et ~f(150)~.
   b. Sans autre calcul d'image, donner les longueurs des suspentes d'abscisses ~-50~, ~-100~ et ~-150~. Calculer la longueur totale des ~7~ suspentes.
   c. Entre le milieu du pont et un pylône, le câble monte de ~40~ m. À mi-chemin, est-il monté de la moitié ? Expliquer.
3. Des projecteurs. On les fixe sur le câble, à ~30~ m au-dessus du tablier.
   a. Résoudre l'équation ~f(x)=30~. Arrondir les solutions à l'unité.
   b. À quelle distance horizontale du pylône le plus proche chaque projecteur se trouve-t-il ? Arrondir à ~1~ m.
4. Un autre repère. Une ingénieure préfère mesurer les distances depuis le pylône de gauche. Pour elle, ~x~ est la distance à ce pylône, en mètres, avec ~x~ dans $[0\,;400]$. La hauteur du câble est alors ~g(x)=0.001x^2-0.4x+45~.
   a. Résoudre l'équation ~g(x)=45~ en mettant ~x~ en facteur. À quels points du câble correspondent les solutions ?
   b. En déduire l'axe de symétrie de la parabole, puis son sommet. Dresser le tableau de variation de ~g~ sur $[0\,;400]$.
   c. Le point situé à ~x~ mètres du pylône de gauche a pour abscisse ~x-200~ dans le premier repère. Développer ~f(x-200)~. Les deux fonctions décrivent-elles le même câble ?
